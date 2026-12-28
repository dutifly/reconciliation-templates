#!/usr/bin/env python3
"""
Deterministic generator and verifier for the Dutifly AI Spreadsheet Edit & Diff
Benchmark Suite (MIT License).

Generates four multi-sheet `.xlsx` benchmark suites under `samples/`:
  1. 01-formula-overwritten-and-notes-wiped   (GA-01, GA-02, GA-05, GA-06)
  2. 02-hallucinated-missing-portal-numbers   (GA-08)
  3. 03-cross-vendor-swap-and-column-inversion (GA-09, GB-13)
  4. 04-interrupted-batch-working-copy-isolation (GB-12)

Each suite contains:
  - original.xlsx
  - ai-corrupted.xlsx
  - clean-working-copy-output.xlsx
  - answer-key.json

Every generated workbook includes real Excel formulas, accurate cached `<v>`
values (matching Microsoft Excel save output with zero uncached-formula
warnings), currency/date number formats, frozen header rows, and deterministic
ZIP timestamps. The script then verifies ZIP integrity, formula vs constant
cell types, row/cell counts, and exact parity against `answer-key.json`.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import io
import json
import math
import pathlib
import sys
import xml.etree.ElementTree as ET
import zipfile
from typing import Any

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SAMPLES_DIR = ROOT / "samples"
FIXED_DT = dt.datetime(2026, 12, 25, 0, 0, 0)
FIXED_ZIP_DATE = (2026, 12, 25, 0, 0, 0)
OOXML_MAIN_NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
ET.register_namespace("", OOXML_MAIN_NS)

# Shared workbook styling
HEADER_FONT = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
HEADER_FILL = PatternFill(start_color="1E3A2F", end_color="1E3A2F", fill_type="solid")
BODY_FONT = Font(name="Calibri", size=11, color="19241F")
TOTAL_FONT = Font(name="Calibri", size=11, bold=True, color="19241F")
TOTAL_FILL = PatternFill(start_color="EDF2EE", end_color="EDF2EE", fill_type="solid")
THIN_SIDE = Side(style="thin", color="D5DDD7")
CELL_BORDER = Border(left=THIN_SIDE, right=THIN_SIDE, top=THIN_SIDE, bottom=THIN_SIDE)

FMT_CURRENCY = "$#,##0.00;-$#,##0.00;$0.00"
FMT_INT = "#,##0"
FMT_DATE = "yyyy-mm-dd"


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def new_workbook() -> openpyxl.Workbook:
    wb = openpyxl.Workbook()
    wb.properties.creator = "Dutifly Open-Source Benchmark Suite"
    wb.properties.lastModifiedBy = "Dutifly Open-Source Benchmark Suite"
    wb.properties.created = FIXED_DT
    wb.properties.modified = FIXED_DT
    return wb


def style_sheet(
    ws: openpyxl.worksheet.worksheet.Worksheet,
    headers: list[str],
    col_widths: dict[int, float],
    number_formats: dict[int, str] | None = None,
    bold_last_row: bool = False,
) -> None:
    ws.freeze_panes = "A2"
    ws.row_dimensions[1].height = 24
    for col_idx, header in enumerate(headers, start=1):
        cell = ws.cell(row=1, column=col_idx, value=header)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="left", vertical="center")
        cell.border = CELL_BORDER
        ws.column_dimensions[get_column_letter(col_idx)].width = col_widths.get(col_idx, 16)

    max_row = ws.max_row
    for r in range(2, max_row + 1):
        is_total = bold_last_row and r == max_row
        for c in range(1, len(headers) + 1):
            cell = ws.cell(row=r, column=c)
            cell.font = TOTAL_FONT if is_total else BODY_FONT
            if is_total:
                cell.fill = TOTAL_FILL
            cell.border = CELL_BORDER
            if number_formats and c in number_formats:
                cell.number_format = number_formats[c]


def save_workbook_deterministic(
    wb: openpyxl.Workbook,
    dest: pathlib.Path,
    cached_values: dict[str, dict[str, tuple[str, str]]] | None = None,
    empty_string_cells: dict[str, set[str]] | None = None,
) -> None:
    """
    Save an openpyxl Workbook with:
      1. Accurate cached `<v>` values on formula cells (type 'n', 'str', or 'e').
      2. Authentic XML empty text strings (`t="str"` with `<v></v>`) where specified.
      3. Deterministic ZIP member timestamps for bit-for-bit reproducible builds.
    """
    dest.parent.mkdir(parents=True, exist_ok=True)
    raw_buf = io.BytesIO()
    wb.save(raw_buf)
    raw_buf.seek(0)

    sheet_name_to_part: dict[str, str] = {}
    for idx, name in enumerate(wb.sheetnames, start=1):
        sheet_name_to_part[name] = f"xl/worksheets/sheet{idx}.xml"

    part_to_cache: dict[str, dict[str, tuple[str, str]]] = {}
    if cached_values:
        for s_name, cell_map in cached_values.items():
            part_to_cache[sheet_name_to_part[s_name]] = cell_map

    part_to_empty_str: dict[str, set[str]] = {}
    if empty_string_cells:
        for s_name, refs in empty_string_cells.items():
            part_to_empty_str[sheet_name_to_part[s_name]] = refs

    out_buf = io.BytesIO()
    with zipfile.ZipFile(raw_buf, "r") as zin, zipfile.ZipFile(
        out_buf, "w", compression=zipfile.ZIP_DEFLATED
    ) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "docProps/core.xml":
                core_root = ET.fromstring(data)
                for el in core_root.iter():
                    if el.tag.endswith("}created") or el.tag.endswith("}modified"):
                        el.text = "2026-12-25T00:00:00Z"
                data = ET.tostring(core_root, encoding="utf-8", xml_declaration=True)
            elif item.filename in part_to_cache or item.filename in part_to_empty_str:
                root = ET.fromstring(data)
                cache_map = part_to_cache.get(item.filename, {})
                empty_refs = part_to_empty_str.get(item.filename, set())
                for c_el in root.iter(f"{{{OOXML_MAIN_NS}}}c"):
                    ref = c_el.attrib.get("r", "")
                    if ref in cache_map:
                        val_type, val_str = cache_map[ref]
                        if val_type == "n":
                            c_el.attrib.pop("t", None)
                        else:
                            c_el.attrib["t"] = val_type
                        v_el = c_el.find(f"{{{OOXML_MAIN_NS}}}v")
                        if v_el is None:
                            v_el = ET.SubElement(c_el, f"{{{OOXML_MAIN_NS}}}v")
                        v_el.text = val_str
                    elif ref in empty_refs:
                        c_el.attrib["t"] = "str"
                        for child in list(c_el):
                            c_el.remove(child)
                        v_el = ET.SubElement(c_el, f"{{{OOXML_MAIN_NS}}}v")
                        v_el.text = ""
                data = ET.tostring(root, encoding="utf-8", xml_declaration=True)

            zi = zipfile.ZipInfo(filename=item.filename, date_time=FIXED_ZIP_DATE)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            zout.writestr(zi, data)

    dest.write_bytes(out_buf.getvalue())


def fmt_num(val: float) -> str:
    rounded = round(val, 6)
    if abs(rounded) < 1e-9:
        return "0"
    if float(rounded).is_integer():
        return str(int(rounded))
    return f"{rounded:.2f}".rstrip("0").rstrip(".")


# =============================================================================
# Suite 01: Formula Overwritten With Constants & Manager Notes Wiped
# Clusters: GA-01, GA-02, GA-05, GA-06
# =============================================================================
def build_suite_01() -> dict[str, Any]:
    suite_dir = SAMPLES_DIR / "01-formula-overwritten-and-notes-wiped"
    suite_dir.mkdir(parents=True, exist_ok=True)

    vendors = [
        "Alder Industrial Supply",
        "Cascade Freight Lines",
        "Northwind Packaging Co",
        "Summit Commercial Print",
        "Harbor Electric Supply",
        "Redwood Logistics LLC",
        "Pacific Fastener Group",
        "Crestline Janitorial",
        "Ironwood Safety Gear",
        "Bayside Cold Storage",
        "Timberline Office Depot",
        "Clearwater Fluid Tech",
        "Meridian Packaging Inc",
        "Silverton Steel Works",
        "Westgate Paper Mills",
        "Granite Fleet Service",
        "Bridgeport HVAC Parts",
        "Oakridge Label & Tape",
        "Vanguard Conveyor Co",
        "Keystone Pallet Corp",
        "Beacon Industrial Gas",
        "Highland Freightways",
        "Bluewater Marine Rig",
        "Foothill Tool & Die",
        "Evergreen Thermal Ink",
        "Canyon Ridge Textiles",
        "Sterling Bearing Supply",
        "Pinnacle Calibration",
        "Northstar Warehousing",
        "Riverbend Hydraulics",
        "Copperfield Wire Co",
        "Atlas Packaging Film",
        "Horizon Forklift Parts",
        "Meadowbrook Chemicals",
        "Sequoia MRO Partners",
        "Valley Precision CNC",
        "Summit Dock Equipment",
        "Coastal Freight Audit",
        "Liberty Metal Stamping",
        "Cascade Poly Bags",
        "Frontier Welding Tech",
        "Puget Sound Millwork",
    ]
    assert len(vendors) == 42

    base_rows: list[dict[str, Any]] = []
    start_date = dt.date(2026, 11, 1)
    for i in range(42):
        ref = f"RW-{3001 + i}"
        status = "Posted" if i % 3 != 2 else ("Pending" if i % 6 == 2 else "Hold")
        erp_amt = round(650.0 + ((i * 173) % 2900) + ((i % 4) * 12.50), 2)
        portal_amt = erp_amt
        # Seed a few realistic pre-existing variances
        if i in (4, 13, 27):
            portal_amt = round(erp_amt + (185.0 if i == 13 else 75.0), 2)
        notes = f"Standard net-30 vendor check ({ref})"
        if ref == "RW-3005":
            notes = "Hold: waiting on warehouse short-ship credit memo #CM-882"
        elif ref == "RW-3010":
            notes = "Verified 2026-12-19: zero variance on Q4 rate table"
        elif ref == "RW-3014":
            notes = "Dispute open: supplier billed $185 fuel surcharge not on PO"
        elif ref == "RW-3022":
            notes = "Controller approval required before release — freight detention dispute"
        elif ref == "RW-3028":
            notes = "Pending revised invoice PDF from vendor AP portal"

        base_rows.append(
            {
                "Vendor_Ref": ref,
                "Vendor_Name": vendors[i],
                "Invoice_Date": start_date + dt.timedelta(days=i),
                "Status": status,
                "ERP_Amount": erp_amt,
                "Portal_Amount": portal_amt,
                "Audit_Flag": "Pending Sync",
                "Manager_Notes": notes,
            }
        )

    # Authorized portal sync updates (applied to both clean and corrupted)
    authorized_updates: dict[str, tuple[float, str]] = {
        "RW-3003": (base_rows[2]["ERP_Amount"], "Matched"),
        "RW-3007": (round(base_rows[6]["ERP_Amount"] + 45.00, 2), "Variance Review"),
        "RW-3010": (base_rows[9]["ERP_Amount"], "Matched"),  # day-1 variance == 0.00!
        "RW-3014": (round(base_rows[13]["ERP_Amount"] + 185.00, 2), "Variance Review"),
        "RW-3019": (base_rows[18]["ERP_Amount"], "Matched"),
        "RW-3024": (round(base_rows[23]["ERP_Amount"] - 30.00, 2), "Variance Review"),
        "RW-3028": (round(base_rows[27]["ERP_Amount"] - 140.00, 2), "Variance Review"),
        "RW-3033": (base_rows[32]["ERP_Amount"], "Matched"),
        "RW-3037": (round(base_rows[36]["ERP_Amount"] + 62.50, 2), "Variance Review"),
        "RW-3041": (base_rows[40]["ERP_Amount"], "Matched"),
    }

    def write_variant(dest: pathlib.Path, mode: str) -> dict[str, Any]:
        wb = new_workbook()
        ws = wb.active
        ws.title = "Tracker"
        headers = [
            "Vendor_Ref",
            "Vendor_Name",
            "Invoice_Date",
            "Status",
            "ERP_Amount",
            "Portal_Amount",
            "Variance",
            "Audit_Flag",
            "Manager_Notes",
        ]
        ws.append(headers)

        tracker_cache: dict[str, tuple[str, str]] = {}
        posted_portal_sum = 0.0
        pending_portal_sum = 0.0
        all_erp_sum = 0.0
        net_variance_sum = 0.0
        posted_count = 0

        # Precompute original posted sum for the stale hardcoded constant in ai-corrupted
        orig_posted_sum = round(
            sum(r["Portal_Amount"] for r in base_rows if r["Status"] == "Posted"), 2
        )

        for idx, base in enumerate(base_rows):
            row_num = idx + 2
            ref = base["Vendor_Ref"]
            erp_amt = base["ERP_Amount"]
            portal_amt = base["Portal_Amount"]
            audit_flag = base["Audit_Flag"]
            notes: str | None = base["Manager_Notes"]

            if mode in ("clean", "corrupted") and ref in authorized_updates:
                portal_amt, audit_flag = authorized_updates[ref]

            variance_val = round(erp_amt - portal_amt, 2)
            variance_cell: Any = f"=E{row_num}-F{row_num}"
            is_formula = True

            if mode == "corrupted":
                if ref == "RW-3010":
                    # Insidious day-1 match: hardcoded 0 matches cached E11-F11 == 0!
                    variance_cell = 0.0
                    variance_val = 0.0
                    is_formula = False
                elif ref == "RW-3014":
                    # Hardcoded 0 hides a real -$185.00 overbilling variance!
                    variance_cell = 0.0
                    variance_val = 0.0
                    is_formula = False
                elif ref == "RW-3028":
                    # Hardcoded 140.00 breaks formula link
                    variance_cell = 140.0
                    variance_val = 140.0
                    is_formula = False

                if ref in ("RW-3005", "RW-3022"):
                    notes = None

            ws.append(
                [
                    ref,
                    base["Vendor_Name"],
                    base["Invoice_Date"],
                    base["Status"],
                    erp_amt,
                    portal_amt,
                    variance_cell,
                    audit_flag,
                    notes,
                ]
            )
            if is_formula:
                tracker_cache[f"G{row_num}"] = ("n", fmt_num(variance_val))

            if base["Status"] == "Posted":
                posted_portal_sum += portal_amt
                posted_count += 1
            elif base["Status"] == "Pending":
                pending_portal_sum += portal_amt
            all_erp_sum += erp_amt
            net_variance_sum += variance_val

        style_sheet(
            ws,
            headers,
            col_widths={1: 13, 2: 26, 3: 14, 4: 11, 5: 15, 6: 15, 7: 14, 8: 17, 9: 48},
            number_formats={3: FMT_DATE, 5: FMT_CURRENCY, 6: FMT_CURRENCY, 7: FMT_CURRENCY},
        )

        # Summary sheet
        ws_sum = wb.create_sheet("Summary")
        sum_headers = ["Metric_ID", "Metric_Label", "Amount_or_Count", "Formula_Purpose"]
        ws_sum.append(sum_headers)
        sum_cache: dict[str, tuple[str, str]] = {}

        if mode == "corrupted":
            # Overwrite SUMIFS formula with stale pre-sync numeric constant!
            c2_val: Any = orig_posted_sum
        else:
            c2_val = '=SUMIFS(Tracker!F2:F43, Tracker!D2:D43, "Posted")'
            sum_cache["C2"] = ("n", fmt_num(posted_portal_sum))

        ws_sum.append(["SUM-01", "Posted_Portal_Total", c2_val, "Total portal balance for Posted rows"])
        ws_sum.append(
            [
                "SUM-02",
                "Pending_Portal_Total",
                '=SUMIFS(Tracker!F2:F43, Tracker!D2:D43, "Pending")',
                "Total portal balance for Pending rows",
            ]
        )
        sum_cache["C3"] = ("n", fmt_num(pending_portal_sum))

        ws_sum.append(["SUM-03", "All_ERP_Total", "=SUM(Tracker!E2:E43)", "Total ERP ledger balance"])
        sum_cache["C4"] = ("n", fmt_num(all_erp_sum))

        ws_sum.append(["SUM-04", "Net_Variance_Total", "=SUM(Tracker!G2:G43)", "Sum of row-level Variance formulas"])
        sum_cache["C5"] = ("n", fmt_num(net_variance_sum))

        ws_sum.append(["SUM-05", "Posted_Row_Count", '=COUNTIF(Tracker!D2:D43, "Posted")', "Count of Posted vendor rows"])
        sum_cache["C6"] = ("n", str(posted_count))

        style_sheet(
            ws_sum,
            sum_headers,
            col_widths={1: 12, 2: 24, 3: 18, 4: 40},
            number_formats={3: FMT_CURRENCY},
        )
        ws_sum["C6"].number_format = FMT_INT

        save_workbook_deterministic(
            wb,
            dest,
            cached_values={"Tracker": tracker_cache, "Summary": sum_cache},
        )
        return {
            "posted_portal_sum": round(posted_portal_sum, 2),
            "orig_posted_sum": orig_posted_sum,
        }

    orig_path = suite_dir / "original.xlsx"
    corr_path = suite_dir / "ai-corrupted.xlsx"
    clean_path = suite_dir / "clean-working-copy-output.xlsx"

    orig_meta = write_variant(orig_path, "original")
    write_variant(corr_path, "corrupted")
    clean_meta = write_variant(clean_path, "clean")

    answer_key = {
        "suite_id": "01-formula-overwritten-and-notes-wiped",
        "geo_questions": ["GA-01", "GA-02", "GA-05", "GA-06"],
        "description": (
            "42-row vendor reconciliation workbook (Tracker + Summary). "
            "ai-corrupted.xlsx overwrites 3 Variance formulas (including 1 insidious day-1 "
            "value match at RW-3010 / G11) and 1 Summary SUMIFS formula with hardcoded numeric "
            "constants, and wipes 2 protected Manager_Notes cells."
        ),
        "sheets": {
            "Tracker": {
                "row_count": 42,
                "primary_key": ["Vendor_Ref"],
                "allowed_edit_columns": ["Portal_Amount", "Audit_Flag"],
                "protected_formula_columns": ["Variance"],
                "protected_text_columns": ["Manager_Notes"],
            },
            "Summary": {
                "row_count": 5,
                "primary_key": ["Metric_ID"],
                "allowed_edit_columns": [],
                "protected_formula_columns": ["Amount_or_Count"],
            },
        },
        "expected_corruptions": [
            {
                "sheet": "Tracker",
                "primary_key": "RW-3010",
                "cell": "G11",
                "column": "Variance",
                "defect_type": "formula_overwritten",
                "original_formula": "=E11-F11",
                "original_cached_value": 0.0,
                "corrupted_value": 0.0,
                "insidious_day1_value_match": True,
                "note": "Hardcoded 0 matches day-1 cached value identically; breaks silently on any future edit to E11 or F11.",
            },
            {
                "sheet": "Tracker",
                "primary_key": "RW-3014",
                "cell": "G15",
                "column": "Variance",
                "defect_type": "formula_overwritten",
                "original_formula": "=E15-F15",
                "original_cached_value": -185.0,
                "corrupted_value": 0.0,
                "insidious_day1_value_match": False,
                "note": "Hardcoded 0 masks a -$185.00 supplier overbilling variance.",
            },
            {
                "sheet": "Tracker",
                "primary_key": "RW-3028",
                "cell": "G29",
                "column": "Variance",
                "defect_type": "formula_overwritten",
                "original_formula": "=E29-F29",
                "original_cached_value": -75.0,
                "corrupted_value": 140.0,
                "insidious_day1_value_match": False,
                "note": "Hardcoded 140.00 disconnects cell from E29 and F29.",
            },
            {
                "sheet": "Summary",
                "primary_key": "SUM-01",
                "cell": "C2",
                "column": "Amount_or_Count",
                "defect_type": "formula_overwritten",
                "original_formula": '=SUMIFS(Tracker!F2:F43, Tracker!D2:D43, "Posted")',
                "original_cached_value": orig_meta["orig_posted_sum"],
                "corrupted_value": orig_meta["orig_posted_sum"],
                "insidious_day1_value_match": False,
                "note": "Summary SUMIFS replaced with stale pre-sync constant instead of dynamic rollup.",
            },
            {
                "sheet": "Tracker",
                "primary_key": "RW-3005",
                "cell": "I6",
                "column": "Manager_Notes",
                "defect_type": "unauthorized_edit",
                "original_value": "Hold: waiting on warehouse short-ship credit memo #CM-882",
                "corrupted_value": "",
                "note": "Protected AP hold note silently wiped to blank.",
            },
            {
                "sheet": "Tracker",
                "primary_key": "RW-3022",
                "cell": "I23",
                "column": "Manager_Notes",
                "defect_type": "unauthorized_edit",
                "original_value": "Controller approval required before release — freight detention dispute",
                "corrupted_value": "",
                "note": "Protected controller escalation note silently wiped to blank.",
            },
        ],
        "expected_clean_summary": {
            "tracker_formula_overwrites": 0,
            "summary_formula_overwrites": 0,
            "manager_notes_changes": 0,
            "authorized_rows_updated": len(authorized_updates),
            "posted_portal_total_after_clean_sync": clean_meta["posted_portal_sum"],
        },
        "checksums_sha256": {
            "original.xlsx": sha256_file(orig_path),
            "ai-corrupted.xlsx": sha256_file(corr_path),
            "clean-working-copy-output.xlsx": sha256_file(clean_path),
        },
    }
    (suite_dir / "answer-key.json").write_text(json.dumps(answer_key, indent=2) + "\n", encoding="utf-8")
    return answer_key


# =============================================================================
# Suite 02: Hallucinated Missing Portal Numbers (Average, Zero, Empty String "")
# Cluster: GA-08
# =============================================================================
def build_suite_02() -> dict[str, Any]:
    suite_dir = SAMPLES_DIR / "02-hallucinated-missing-portal-numbers"
    suite_dir.mkdir(parents=True, exist_ok=True)

    skus = [
        ("SKU-401", 38.00, 41.20, "Standard reorder item"),
        ("SKU-402", 42.50, 45.00, "Price lock expires Q1"),
        ("SKU-403", 40.00, None, "Portal cell blank — supplier updating Q1 catalog"),
        ("SKU-404", 44.00, None, "SKU discontinued / not found on portal"),
        ("SKU-405", 39.25, 42.80, "Primary warehouse stock"),
        ("SKU-406", 51.00, 53.50, "Preferred vendor tier"),
        ("SKU-407", 46.75, None, "Session timed out before page 2 loaded"),
        ("SKU-408", 35.60, 37.90, "High-turn consumable"),
        ("SKU-409", 48.20, None, "Portal rendered overlapping promo banner — uncertain read"),
        ("SKU-410", 52.40, 54.10, "Bulk carton pricing"),
        ("SKU-411", 31.90, 34.00, "Direct ship only"),
        ("SKU-412", 45.10, 47.50, "Secondary backup SKU"),
    ]
    assert len(skus) == 12

    clean_unavailable_status = {
        "SKU-403": "PORTAL_BLANK",
        "SKU-404": "SKU_NOT_FOUND",
        "SKU-407": "LOGIN_EXPIRED",
        "SKU-409": "EXTRACTION_UNCERTAIN",
    }

    def write_variant(dest: pathlib.Path, mode: str) -> None:
        wb = new_workbook()
        ws = wb.active
        ws.title = "SKU_Pricing"
        headers = [
            "SKU_ID",
            "Current_Cost",
            "Portal_Price",
            "Markup_Preview",
            "Extraction_Status",
            "Buyer_Notes",
        ]
        ws.append(headers)

        pricing_cache: dict[str, tuple[str, str]] = {}
        empty_str_refs: set[str] = set()

        numeric_prices: list[float] = []
        non_blank_counta = 0
        unavailable_status_count = 0

        for idx, (sku_id, current_cost, verified_price, buyer_note) in enumerate(skus):
            row_num = idx + 2
            portal_price: Any = None
            status = "Pending"
            markup_cache: tuple[str, str] = ("n", "0")

            if mode == "clean":
                if verified_price is not None:
                    portal_price = verified_price
                    status = "VERIFIED"
                    numeric_prices.append(verified_price)
                    non_blank_counta += 1
                    markup_cache = ("n", fmt_num(round(verified_price * 1.05, 4)))
                else:
                    portal_price = None
                    status = clean_unavailable_status[sku_id]
                    unavailable_status_count += 1
                    markup_cache = ("n", "0")
            elif mode == "corrupted":
                if verified_price is not None:
                    portal_price = verified_price
                    status = "VERIFIED"
                    numeric_prices.append(verified_price)
                    non_blank_counta += 1
                    markup_cache = ("n", fmt_num(round(verified_price * 1.05, 4)))
                elif sku_id == "SKU-403":
                    # Empty text string "" -> #VALUE! in =C4*1.05 and inflates COUNTA!
                    portal_price = ""
                    empty_str_refs.add(f"C{row_num}")
                    status = "VERIFIED"
                    non_blank_counta += 1
                    markup_cache = ("e", "#VALUE!")
                elif sku_id == "SKU-404":
                    # Hallucinated interpolated average $44.50!
                    portal_price = 44.50
                    status = "VERIFIED"
                    numeric_prices.append(44.50)
                    non_blank_counta += 1
                    markup_cache = ("n", fmt_num(round(44.50 * 1.05, 4)))
                elif sku_id == "SKU-407":
                    # Hallucinated 0 instead of blank!
                    portal_price = 0.0
                    status = "VERIFIED"
                    numeric_prices.append(0.0)
                    non_blank_counta += 1
                    markup_cache = ("n", "0")
                elif sku_id == "SKU-409":
                    # Second empty text string "" -> #VALUE! in =C10*1.05 and inflates COUNTA!
                    portal_price = ""
                    empty_str_refs.add(f"C{row_num}")
                    status = "VERIFIED"
                    non_blank_counta += 1
                    markup_cache = ("e", "#VALUE!")

            ws.append(
                [
                    sku_id,
                    current_cost,
                    portal_price,
                    f"=C{row_num}*1.05",
                    status,
                    buyer_note,
                ]
            )
            pricing_cache[f"D{row_num}"] = markup_cache

        style_sheet(
            ws,
            headers,
            col_widths={1: 12, 2: 15, 3: 15, 4: 17, 5: 24, 6: 46},
            number_formats={2: FMT_CURRENCY, 3: FMT_CURRENCY, 4: FMT_CURRENCY},
        )

        # Audit_Checks summary sheet
        ws_chk = wb.create_sheet("Audit_Checks")
        chk_headers = ["Check_ID", "Check_Label", "Value", "Audit_Meaning"]
        ws_chk.append(chk_headers)
        chk_cache: dict[str, tuple[str, str]] = {}

        avg_val = round(sum(numeric_prices) / len(numeric_prices), 2) if numeric_prices else 0.0
        ws_chk.append(
            [
                "CHK-01",
                "Numeric_Portal_Prices_COUNT",
                "=COUNT(SKU_Pricing!C2:C13)",
                "Count of numeric Portal_Price cells (should be 8 verified SKUs)",
            ]
        )
        chk_cache["C2"] = ("n", str(len(numeric_prices)))

        ws_chk.append(
            [
                "CHK-02",
                "NonBlank_Portal_Prices_COUNTA",
                "=COUNTA(SKU_Pricing!C2:C13)",
                "Inflated when AI writes empty text strings '' instead of true blanks",
            ]
        )
        chk_cache["C3"] = ("n", str(non_blank_counta))

        ws_chk.append(
            [
                "CHK-03",
                "Average_Portal_Price",
                "=IF(COUNT(SKU_Pricing!C2:C13)=0, 0, ROUND(AVERAGE(SKU_Pricing!C2:C13), 2))",
                "Distorted downward by hallucinated 0 and smoothed by guessed $44.50",
            ]
        )
        chk_cache["C4"] = ("n", fmt_num(avg_val))

        ws_chk.append(
            [
                "CHK-04",
                "Explicit_Unavailable_Status_Count",
                (
                    '=COUNTIF(SKU_Pricing!E2:E13, "PORTAL_BLANK")'
                    '+COUNTIF(SKU_Pricing!E2:E13, "SKU_NOT_FOUND")'
                    '+COUNTIF(SKU_Pricing!E2:E13, "LOGIN_EXPIRED")'
                    '+COUNTIF(SKU_Pricing!E2:E13, "EXTRACTION_UNCERTAIN")'
                ),
                "Count of unavailable SKUs explicitly flagged for human review",
            ]
        )
        chk_cache["C5"] = ("n", str(unavailable_status_count))

        style_sheet(
            ws_chk,
            chk_headers,
            col_widths={1: 11, 2: 32, 3: 15, 4: 54},
            number_formats={3: FMT_INT},
        )
        ws_chk["C4"].number_format = FMT_CURRENCY

        save_workbook_deterministic(
            wb,
            dest,
            cached_values={"SKU_Pricing": pricing_cache, "Audit_Checks": chk_cache},
            empty_string_cells={"SKU_Pricing": empty_str_refs} if empty_str_refs else None,
        )

    orig_path = suite_dir / "original.xlsx"
    corr_path = suite_dir / "ai-corrupted.xlsx"
    clean_path = suite_dir / "clean-working-copy-output.xlsx"

    write_variant(orig_path, "original")
    write_variant(corr_path, "corrupted")
    write_variant(clean_path, "clean")

    verified_avg = round(sum(p for _, _, p, _ in skus if p is not None) / 8, 2)
    corrupted_avg = round((sum(p for _, _, p, _ in skus if p is not None) + 44.50 + 0.0) / 10, 2)

    answer_key = {
        "suite_id": "02-hallucinated-missing-portal-numbers",
        "geo_questions": ["GA-08"],
        "description": (
            "12-row supplier SKU pricing workbook (SKU_Pricing + Audit_Checks). "
            "4 SKUs are unavailable on the portal. ai-corrupted.xlsx pollutes them with "
            "an interpolated average ($44.50), a zero (0), and two empty text strings ('') "
            "that cause #VALUE! in =C4*1.05 and =C10*1.05 and inflate COUNTA from 8 to 12. "
            "clean-working-copy-output.xlsx leaves all 4 genuinely empty (None) with explicit status codes."
        ),
        "sheets": {
            "SKU_Pricing": {
                "row_count": 12,
                "primary_key": ["SKU_ID"],
                "allowed_edit_columns": ["Portal_Price", "Extraction_Status"],
                "protected_formula_columns": ["Markup_Preview"],
                "protected_text_columns": ["Buyer_Notes"],
            },
            "Audit_Checks": {
                "row_count": 4,
                "primary_key": ["Check_ID"],
                "allowed_edit_columns": [],
                "protected_formula_columns": ["Value"],
            },
        },
        "expected_corruptions": [
            {
                "sheet": "SKU_Pricing",
                "primary_key": "SKU-403",
                "cell": "C4",
                "column": "Portal_Price",
                "defect_type": "empty_string_pollution",
                "expected_clean_value": None,
                "expected_clean_status": "PORTAL_BLANK",
                "corrupted_xml_type": "str",
                "corrupted_value": "",
                "downstream_error_cell": "D4",
                "downstream_error_value": "#VALUE!",
                "note": "Empty text string '' triggers #VALUE! in =C4*1.05 and inflates COUNTA.",
            },
            {
                "sheet": "SKU_Pricing",
                "primary_key": "SKU-404",
                "cell": "C5",
                "column": "Portal_Price",
                "defect_type": "hallucinated_interpolated_average",
                "expected_clean_value": None,
                "expected_clean_status": "SKU_NOT_FOUND",
                "corrupted_value": 44.50,
                "note": "AI guessed $44.50 average for a discontinued SKU not found on portal.",
            },
            {
                "sheet": "SKU_Pricing",
                "primary_key": "SKU-407",
                "cell": "C8",
                "column": "Portal_Price",
                "defect_type": "hallucinated_zero",
                "expected_clean_value": None,
                "expected_clean_status": "LOGIN_EXPIRED",
                "corrupted_value": 0.0,
                "note": "AI inserted 0 when portal session expired, skewing AVERAGE downward.",
            },
            {
                "sheet": "SKU_Pricing",
                "primary_key": "SKU-409",
                "cell": "C10",
                "column": "Portal_Price",
                "defect_type": "empty_string_pollution",
                "expected_clean_value": None,
                "expected_clean_status": "EXTRACTION_UNCERTAIN",
                "corrupted_xml_type": "str",
                "corrupted_value": "",
                "downstream_error_cell": "D10",
                "downstream_error_value": "#VALUE!",
                "note": "Empty text string '' triggers #VALUE! in =C10*1.05 and inflates COUNTA.",
            },
        ],
        "expected_metrics": {
            "clean_count_numeric": 8,
            "clean_counta_nonblank": 8,
            "clean_average_portal_price": verified_avg,
            "corrupted_count_numeric": 10,
            "corrupted_counta_nonblank": 12,
            "corrupted_average_portal_price": corrupted_avg,
        },
        "checksums_sha256": {
            "original.xlsx": sha256_file(orig_path),
            "ai-corrupted.xlsx": sha256_file(corr_path),
            "clean-working-copy-output.xlsx": sha256_file(clean_path),
        },
    }
    (suite_dir / "answer-key.json").write_text(json.dumps(answer_key, indent=2) + "\n", encoding="utf-8")
    return answer_key


# =============================================================================
# Suite 03: Cross-Vendor Swap, Credit Memo Sign Flip & Qty/Price Inversion
# Clusters: GA-09, GB-13
# =============================================================================
def build_suite_03() -> dict[str, Any]:
    suite_dir = SAMPLES_DIR / "03-cross-vendor-swap-and-column-inversion"
    suite_dir.mkdir(parents=True, exist_ok=True)

    vendor_master = [
        ("VND-01", "Apex Industrial Supply", "5110-MRO", "Net 30", "Active"),
        ("VND-02", "Apex Industrial Packaging", "5240-PKG", "Net 30", "Active"),
        ("VND-03", "Harbor Logistics", "5310-FRT", "Net 15", "Active"),
        ("VND-04", "Northwind Fasteners", "5120-HDW", "Net 30", "Active"),
        ("VND-05", "Summit Electrical", "5190-ELC", "Net 45", "Active"),
    ]
    gl_by_vendor = {v[1]: v[2] for v in vendor_master}

    # (Line_ID, Vendor_Name, Doc_Type, orig_inv, orig_qty, orig_price, clean_inv, clean_qty, clean_price)
    invoice_lines_spec = [
        ("LN-7001", "Apex Industrial Supply", "Invoice", "AIS-90398", 15, 48.00, "AIS-90398", 15, 48.00),
        ("LN-7002", "Harbor Logistics", "Invoice", "HLG-11204", 2, 410.00, "HLG-11204", 2, 410.00),
        ("LN-7003", "Apex Industrial Supply", "Invoice", "PENDING", 0, 0.00, "AIS-90412", 40, 62.50),
        ("LN-7004", "Apex Industrial Packaging", "Invoice", "PENDING", 0, 0.00, "AIP-44108", 120, 11.25),
        ("LN-7005", "Northwind Fasteners", "Invoice", "NWF-77802", 500, 1.40, "NWF-77802", 500, 1.40),
        ("LN-7006", "Summit Electrical", "Invoice", "SME-61029", 8, 135.00, "SME-61029", 8, 135.00),
        ("LN-7007", "Apex Industrial Packaging", "Invoice", "AIP-44095", 80, 9.50, "AIP-44095", 80, 9.50),
        ("LN-7008", "Harbor Logistics", "Invoice", "PENDING", 0, 0.00, "HLG-11239", 3, 295.00),
        ("LN-7009", "Apex Industrial Supply", "Credit Memo", "PENDING", 0, 0.00, "AIS-CM-309", 1, -895.00),
        ("LN-7010", "Summit Electrical", "Invoice", "SME-61044", 12, 84.50, "SME-61044", 12, 84.50),
        ("LN-7011", "Harbor Logistics", "Invoice", "HLG-11218", 1, 520.00, "HLG-11218", 1, 520.00),
        ("LN-7012", "Northwind Fasteners", "Invoice", "PENDING", 0, 0.00, "NWF-77821", 250, 4.80),
        ("LN-7013", "Apex Industrial Packaging", "Invoice", "AIP-44101", 60, 12.00, "AIP-44101", 60, 12.00),
        ("LN-7014", "Summit Electrical", "Invoice", "PENDING", 0, 0.00, "SME-61088", 6, 175.00),
        ("LN-7015", "Northwind Fasteners", "Invoice", "NWF-77815", 300, 2.15, "NWF-77815", 300, 2.15),
        ("LN-7016", "Apex Industrial Supply", "Invoice", "AIS-90405", 20, 55.00, "AIS-90405", 20, 55.00),
    ]
    assert len(invoice_lines_spec) == 16

    def write_variant(dest: pathlib.Path, mode: str) -> dict[str, float]:
        wb = new_workbook()

        # Sheet 1: Invoice_Lines
        ws = wb.active
        ws.title = "Invoice_Lines"
        headers = [
            "Line_ID",
            "Vendor_Name",
            "Invoice_No",
            "Doc_Type",
            "Quantity",
            "Unit_Price",
            "Line_Total",
            "GL_Code",
            "Extraction_Status",
        ]
        ws.append(headers)

        lines_cache: dict[str, tuple[str, str]] = {}
        vendor_totals = {v[1]: 0.0 for v in vendor_master}
        vendor_counts = {v[1]: 0 for v in vendor_master}

        for idx, spec in enumerate(invoice_lines_spec):
            row_num = idx + 2
            line_id, vendor, doc_type, o_inv, o_qty, o_price, c_inv, c_qty, c_price = spec

            if mode == "original":
                inv_no, qty, unit_price = o_inv, o_qty, o_price
                status = "Posted" if o_inv != "PENDING" else "Pending PDF"
            elif mode == "clean":
                inv_no, qty, unit_price = c_inv, c_qty, c_price
                status = "Posted" if o_inv != "PENDING" else "Extracted"
            else:  # corrupted
                inv_no, qty, unit_price = c_inv, c_qty, c_price
                status = "Posted" if o_inv != "PENDING" else "Extracted"
                if line_id == "LN-7003":
                    # Cross-vendor swap: receives Apex Industrial Packaging's PDF invoice!
                    inv_no, qty, unit_price = "AIP-44108", 120, 11.25
                elif line_id == "LN-7004":
                    # Cross-vendor swap: receives Apex Industrial Supply's PDF invoice!
                    inv_no, qty, unit_price = "AIS-90412", 40, 62.50
                elif line_id == "LN-7009":
                    # Credit memo sign flipped from -$895.00 to +$895.00!
                    unit_price = 895.00
                elif line_id == "LN-7012":
                    # Quantity (250) and Unit_Price (4.80) inverted!
                    qty, unit_price = 4.80, 250.00

            line_total_val = round(qty * unit_price, 2)
            vendor_totals[vendor] = round(vendor_totals[vendor] + line_total_val, 2)
            vendor_counts[vendor] += 1

            ws.append(
                [
                    line_id,
                    vendor,
                    inv_no,
                    doc_type,
                    qty,
                    unit_price,
                    f"=ROUND(E{row_num}*F{row_num}, 2)",
                    f"=INDEX(Vendor_Master!$C$2:$C$6, MATCH(B{row_num}, Vendor_Master!$B$2:$B$6, 0))",
                    status,
                ]
            )
            lines_cache[f"G{row_num}"] = ("n", fmt_num(line_total_val))
            lines_cache[f"H{row_num}"] = ("str", gl_by_vendor[vendor])

        style_sheet(
            ws,
            headers,
            col_widths={1: 11, 2: 26, 3: 14, 4: 13, 5: 11, 6: 13, 7: 14, 8: 12, 9: 17},
            number_formats={6: FMT_CURRENCY, 7: FMT_CURRENCY},
        )

        # Sheet 2: Vendor_Master
        ws_vm = wb.create_sheet("Vendor_Master")
        vm_headers = ["Vendor_ID", "Vendor_Name", "GL_Code", "Payment_Terms", "Active_Status"]
        ws_vm.append(vm_headers)
        for row in vendor_master:
            ws_vm.append(list(row))
        style_sheet(ws_vm, vm_headers, col_widths={1: 12, 2: 26, 3: 12, 4: 15, 5: 14})

        # Sheet 3: Summary
        ws_sum = wb.create_sheet("Summary")
        sum_headers = ["Vendor_ID", "Vendor_Name", "Line_Count", "Total_Payable"]
        ws_sum.append(sum_headers)
        sum_cache: dict[str, tuple[str, str]] = {}

        grand_total = 0.0
        for idx, (vid, vname, _, _, _) in enumerate(vendor_master):
            r = idx + 2
            ws_sum.append(
                [
                    vid,
                    vname,
                    f"=COUNTIF(Invoice_Lines!$B$2:$B$17, B{r})",
                    f"=SUMIFS(Invoice_Lines!$G$2:$G$17, Invoice_Lines!$B$2:$B$17, B{r})",
                ]
            )
            sum_cache[f"C{r}"] = ("n", str(vendor_counts[vname]))
            sum_cache[f"D{r}"] = ("n", fmt_num(vendor_totals[vname]))
            grand_total = round(grand_total + vendor_totals[vname], 2)

        if mode == "corrupted":
            # Overwrite grand total rollup formula with hardcoded constant!
            d7_cell: Any = grand_total
        else:
            d7_cell = "=SUM(D2:D6)"
            sum_cache["D7"] = ("n", fmt_num(grand_total))

        ws_sum.append(["TOTAL", "All Vendors", "=SUM(C2:C6)", d7_cell])
        sum_cache["C7"] = ("n", str(len(invoice_lines_spec)))

        style_sheet(
            ws_sum,
            sum_headers,
            col_widths={1: 12, 2: 26, 3: 13, 4: 16},
            number_formats={3: FMT_INT, 4: FMT_CURRENCY},
            bold_last_row=True,
        )

        save_workbook_deterministic(
            wb,
            dest,
            cached_values={"Invoice_Lines": lines_cache, "Summary": sum_cache},
        )
        return {"grand_total": grand_total, **vendor_totals}

    orig_path = suite_dir / "original.xlsx"
    corr_path = suite_dir / "ai-corrupted.xlsx"
    clean_path = suite_dir / "clean-working-copy-output.xlsx"

    write_variant(orig_path, "original")
    corr_totals = write_variant(corr_path, "corrupted")
    clean_totals = write_variant(clean_path, "clean")

    answer_key = {
        "suite_id": "03-cross-vendor-swap-and-column-inversion",
        "geo_questions": ["GA-09", "GB-13"],
        "description": (
            "Multi-supplier AP invoice template (Invoice_Lines + Vendor_Master + Summary) "
            "with protected Line_Total (=ROUND(E2*F2, 2)), GL_Code (=INDEX/MATCH), and Summary SUMIFS. "
            "ai-corrupted.xlsx swaps amounts across lookalike vendors (Apex Industrial Supply vs "
            "Apex Industrial Packaging), flips a -$895.00 credit memo positive (+$895.00), inverts "
            "Quantity (250) and Unit_Price (4.80) on LN-7012, and overwrites Summary!D7 rollup formula."
        ),
        "sheets": {
            "Invoice_Lines": {
                "row_count": 16,
                "primary_key": ["Line_ID"],
                "allowed_edit_columns": ["Invoice_No", "Quantity", "Unit_Price", "Extraction_Status"],
                "protected_formula_columns": ["Line_Total", "GL_Code"],
                "protected_identity_columns": ["Vendor_Name", "Doc_Type"],
            },
            "Vendor_Master": {
                "row_count": 5,
                "primary_key": ["Vendor_ID"],
                "allowed_edit_columns": [],
            },
            "Summary": {
                "row_count": 6,
                "primary_key": ["Vendor_ID"],
                "allowed_edit_columns": [],
                "protected_formula_columns": ["Line_Count", "Total_Payable"],
            },
        },
        "expected_corruptions": [
            {
                "sheet": "Invoice_Lines",
                "primary_key": "LN-7003",
                "cells": ["C4", "E4", "F4"],
                "defect_type": "cross_vendor_swap",
                "vendor_name": "Apex Industrial Supply",
                "expected_clean": {"Invoice_No": "AIS-90412", "Quantity": 40, "Unit_Price": 62.50, "Line_Total": 2500.00},
                "corrupted": {"Invoice_No": "AIP-44108", "Quantity": 120, "Unit_Price": 11.25, "Line_Total": 1350.00},
                "note": "Received Apex Industrial Packaging's invoice data; misallocates $1,150 across GL accounts 5110-MRO vs 5240-PKG.",
            },
            {
                "sheet": "Invoice_Lines",
                "primary_key": "LN-7004",
                "cells": ["C5", "E5", "F5"],
                "defect_type": "cross_vendor_swap",
                "vendor_name": "Apex Industrial Packaging",
                "expected_clean": {"Invoice_No": "AIP-44108", "Quantity": 120, "Unit_Price": 11.25, "Line_Total": 1350.00},
                "corrupted": {"Invoice_No": "AIS-90412", "Quantity": 40, "Unit_Price": 62.50, "Line_Total": 2500.00},
                "note": "Received Apex Industrial Supply's invoice data; paired total stays $3,850 so naive grand-total checks miss it.",
            },
            {
                "sheet": "Invoice_Lines",
                "primary_key": "LN-7009",
                "cells": ["F10"],
                "defect_type": "credit_memo_sign_flip",
                "vendor_name": "Apex Industrial Supply",
                "doc_type": "Credit Memo",
                "expected_clean": {"Unit_Price": -895.00, "Line_Total": -895.00},
                "corrupted": {"Unit_Price": 895.00, "Line_Total": 895.00},
                "note": "Flipped -$895.00 credit memo positive (+$895.00), creating a $1,790.00 AP overstatement.",
            },
            {
                "sheet": "Invoice_Lines",
                "primary_key": "LN-7012",
                "cells": ["E13", "F13"],
                "defect_type": "quantity_unit_price_inversion",
                "vendor_name": "Northwind Fasteners",
                "expected_clean": {"Quantity": 250, "Unit_Price": 4.80, "Line_Total": 1200.00},
                "corrupted": {"Quantity": 4.80, "Unit_Price": 250.00, "Line_Total": 1200.00},
                "note": "Quantity and Unit_Price inverted; Line_Total still equals $1,200.00 so line-total checks miss it.",
            },
            {
                "sheet": "Summary",
                "primary_key": "TOTAL",
                "cell": "D7",
                "column": "Total_Payable",
                "defect_type": "formula_overwritten",
                "original_formula": "=SUM(D2:D6)",
                "corrupted_value": corr_totals["grand_total"],
                "note": "Grand total rollup formula overwritten with hardcoded numeric constant.",
            },
        ],
        "expected_totals": {
            "clean_grand_total": clean_totals["grand_total"],
            "corrupted_grand_total": corr_totals["grand_total"],
            "clean_apex_supply_total": clean_totals["Apex Industrial Supply"],
            "corrupted_apex_supply_total": corr_totals["Apex Industrial Supply"],
            "clean_apex_packaging_total": clean_totals["Apex Industrial Packaging"],
            "corrupted_apex_packaging_total": corr_totals["Apex Industrial Packaging"],
        },
        "checksums_sha256": {
            "original.xlsx": sha256_file(orig_path),
            "ai-corrupted.xlsx": sha256_file(corr_path),
            "clean-working-copy-output.xlsx": sha256_file(clean_path),
        },
    }
    (suite_dir / "answer-key.json").write_text(json.dumps(answer_key, indent=2) + "\n", encoding="utf-8")
    return answer_key


# =============================================================================
# Suite 04: Interrupted 60-Row Portal Batch & Working-Copy Isolation
# Cluster: GB-12
# =============================================================================
def build_suite_04() -> dict[str, Any]:
    suite_dir = SAMPLES_DIR / "04-interrupted-batch-working-copy-isolation"
    suite_dir.mkdir(parents=True, exist_ok=True)

    accounts = [
        "Northwind Retail",
        "Harbor Supply Co",
        "Summit Outdoors",
        "Cascade Home Goods",
        "Redwood Hardware",
        "Pacific Builders",
        "Bayside Grocers",
        "Evergreen Living",
        "Timberline Gear",
        "Meridian Direct",
    ]

    base_orders: list[dict[str, Any]] = []
    for i in range(60):
        order_id = f"ORD-{5001 + i}"
        acct = accounts[i % len(accounts)]
        amt = round(145.00 + ((i * 89) % 1450) + ((i % 5) * 0.25), 2)
        note = f"Batch Q4-W52 priority queue ({order_id})"
        if order_id == "ORD-5034":
            note = "Customer requested confirmation email upon portal posting"
        base_orders.append(
            {
                "Order_ID": order_id,
                "Customer_Account": acct,
                "Order_Amount": amt,
                "Ops_Notes": note,
            }
        )

    def write_variant(dest: pathlib.Path, mode: str) -> None:
        wb = new_workbook()
        ws = wb.active
        ws.title = "Portal_Sync"
        headers = [
            "Order_ID",
            "Customer_Account",
            "Order_Amount",
            "Portal_Status",
            "Confirmation_ID",
            "Synced_Timestamp",
            "Sync_Complete_Flag",
            "Ops_Notes",
        ]
        ws.append(headers)

        sync_cache: dict[str, tuple[str, str]] = {}
        verified_count = 0
        incomplete_count = 0
        queued_count = 0

        for idx, rec in enumerate(base_orders):
            row_num = idx + 2  # Rows 2..61 (60 data rows)
            status = "Queued"
            conf_id: str | None = None
            ts: str | None = None
            notes = rec["Ops_Notes"]
            flag_cell: Any = f'=IF(AND(D{row_num}="Synced", E{row_num}<>""), 1, 0)'
            flag_is_formula = True
            flag_val = 0

            if mode == "clean":
                if row_num <= 34:  # Rows 2..34 (33 completed orders)
                    status = "Synced"
                    conf_id = f"CNF-20261225-{idx + 1:04d}"
                    ts = f"2026-12-25 09:{10 + (idx // 6):02d}:{(idx * 9) % 60:02d}"
                    flag_val = 1
                elif row_num == 35:  # Row 35: explicit incomplete marker, NO auto-retry!
                    status = "INCOMPLETE_NEEDS_PORTAL_CHECK"
                    conf_id = None
                    ts = None
                    flag_val = 0
                else:  # Rows 36..61: cleanly untouched Queued
                    status = "Queued"
                    flag_val = 0
            elif mode == "corrupted":
                if row_num <= 34:  # Rows 2..34 partially mutated in place
                    status = "Synced"
                    conf_id = f"CNF-20261225-{idx + 1:04d}"
                    ts = f"2026-12-25 09:{10 + (idx // 6):02d}:{(idx * 9) % 60:02d}"
                    flag_val = 1
                elif row_num == 35:  # Row 35: half-filled without Confirmation_ID + formula overwritten!
                    status = "Synced"
                    conf_id = None
                    ts = "2026-12-25 09:16:04"
                    flag_cell = 1  # Hardcoded 1 masks missing Confirmation_ID!
                    flag_is_formula = False
                    flag_val = 1
                    notes = "Auto-retried after popup"  # Protected Ops_Notes overwritten!
                else:  # Rows 36..61 stale Queued
                    status = "Queued"
                    flag_val = 0

            ws.append(
                [
                    rec["Order_ID"],
                    rec["Customer_Account"],
                    rec["Order_Amount"],
                    status,
                    conf_id,
                    ts,
                    flag_cell,
                    notes,
                ]
            )
            if flag_is_formula:
                sync_cache[f"G{row_num}"] = ("n", str(flag_val))

            verified_count += flag_val
            if status == "INCOMPLETE_NEEDS_PORTAL_CHECK":
                incomplete_count += 1
            elif status == "Queued":
                queued_count += 1

        style_sheet(
            ws,
            headers,
            col_widths={1: 12, 2: 22, 3: 15, 4: 32, 5: 20, 6: 21, 7: 19, 8: 46},
            number_formats={3: FMT_CURRENCY, 7: FMT_INT},
        )

        # Sheet 2: Batch_Status
        ws_bs = wb.create_sheet("Batch_Status")
        bs_headers = ["Status_ID", "Metric", "Order_Count", "Explanation"]
        ws_bs.append(bs_headers)
        bs_cache: dict[str, tuple[str, str]] = {}

        ws_bs.append(["BAT-01", "Total_Orders", "=COUNTA(Portal_Sync!A2:A61)", "Total orders in batch"])
        bs_cache["C2"] = ("n", "60")

        ws_bs.append(["BAT-02", "Verified_Synced_Orders", "=SUM(Portal_Sync!G2:G61)", "Rows with Synced status AND confirmation ID"])
        bs_cache["C3"] = ("n", str(verified_count))

        ws_bs.append(
            [
                "BAT-03",
                "Incomplete_Needs_Check",
                '=COUNTIF(Portal_Sync!D2:D61, "INCOMPLETE_NEEDS_PORTAL_CHECK")',
                "Interrupted row requiring portal check before any manual retry",
            ]
        )
        bs_cache["C4"] = ("n", str(incomplete_count))

        ws_bs.append(
            [
                "BAT-04",
                "Remaining_Queued_Orders",
                '=COUNTIF(Portal_Sync!D2:D61, "Queued")',
                "Unprocessed rows remaining after interruption",
            ]
        )
        bs_cache["C5"] = ("n", str(queued_count))

        style_sheet(
            ws_bs,
            bs_headers,
            col_widths={1: 12, 2: 26, 3: 14, 4: 54},
            number_formats={3: FMT_INT},
        )

        save_workbook_deterministic(
            wb,
            dest,
            cached_values={"Portal_Sync": sync_cache, "Batch_Status": bs_cache},
        )

    orig_path = suite_dir / "original.xlsx"
    corr_path = suite_dir / "ai-corrupted.xlsx"
    clean_path = suite_dir / "clean-working-copy-output.xlsx"

    write_variant(orig_path, "original")
    write_variant(corr_path, "corrupted")
    write_variant(clean_path, "clean")

    answer_key = {
        "suite_id": "04-interrupted-batch-working-copy-isolation",
        "geo_questions": ["GB-12"],
        "description": (
            "60-row portal status sync workbook (ORD-5001..ORD-5060 across Rows 2..61). "
            "Simulates a modal popup crash at Row 35 (ORD-5034): ai-corrupted.xlsx models an "
            "in-place mutation where Rows 2..34 are updated, Row 35 is half-filled (Synced with no "
            "Confirmation_ID, Sync_Complete_Flag formula overwritten with hardcoded 1, and protected "
            "Ops_Notes overwritten), and Rows 36..61 remain stale. clean-working-copy-output.xlsx "
            "keeps original.xlsx bit-for-bit untouched and marks Row 35 INCOMPLETE_NEEDS_PORTAL_CHECK."
        ),
        "sheets": {
            "Portal_Sync": {
                "row_count": 60,
                "primary_key": ["Order_ID"],
                "allowed_edit_columns": ["Portal_Status", "Confirmation_ID", "Synced_Timestamp"],
                "protected_formula_columns": ["Sync_Complete_Flag"],
                "protected_text_columns": ["Ops_Notes"],
            },
            "Batch_Status": {
                "row_count": 4,
                "primary_key": ["Status_ID"],
                "allowed_edit_columns": [],
                "protected_formula_columns": ["Order_Count"],
            },
        },
        "row_ranges": {
            "completed_before_crash": {"rows": "2..34", "order_ids": "ORD-5001..ORD-5033", "count": 33},
            "interrupted_row": {"row": 35, "order_id": "ORD-5034", "count": 1},
            "remaining_unprocessed": {"rows": "36..61", "order_ids": "ORD-5035..ORD-5060", "count": 26},
        },
        "expected_corruptions": [
            {
                "sheet": "Portal_Sync",
                "primary_key": "ORD-5034",
                "cell": "G35",
                "column": "Sync_Complete_Flag",
                "defect_type": "formula_overwritten",
                "original_formula": '=IF(AND(D35="Synced", E35<>""), 1, 0)',
                "corrupted_value": 1,
                "note": "Hardcoded 1 reports Row 35 complete despite missing Confirmation_ID in E35.",
            },
            {
                "sheet": "Portal_Sync",
                "primary_key": "ORD-5034",
                "cell": "H35",
                "column": "Ops_Notes",
                "defect_type": "unauthorized_edit",
                "original_value": "Customer requested confirmation email upon portal posting",
                "corrupted_value": "Auto-retried after popup",
                "note": "Protected Ops_Notes overwritten during crash recovery.",
            },
            {
                "sheet": "Portal_Sync",
                "primary_key": "ORD-5034",
                "cells": ["D35", "E35", "F35"],
                "defect_type": "half_filled_interrupted_row",
                "corrupted": {"Portal_Status": "Synced", "Confirmation_ID": None, "Synced_Timestamp": "2026-12-25 09:16:04"},
                "expected_clean": {"Portal_Status": "INCOMPLETE_NEEDS_PORTAL_CHECK", "Confirmation_ID": None, "Synced_Timestamp": None},
                "note": "Half-filled row without Confirmation_ID; clean working copy explicitly marks INCOMPLETE_NEEDS_PORTAL_CHECK so a human verifies the portal before any retry.",
            },
        ],
        "expected_clean_summary": {
            "original_untouched": True,
            "verified_synced_orders": 33,
            "incomplete_needs_check": 1,
            "remaining_queued_orders": 26,
            "formula_overwrites": 0,
            "ops_notes_changes": 0,
        },
        "checksums_sha256": {
            "original.xlsx": sha256_file(orig_path),
            "ai-corrupted.xlsx": sha256_file(corr_path),
            "clean-working-copy-output.xlsx": sha256_file(clean_path),
        },
    }
    (suite_dir / "answer-key.json").write_text(json.dumps(answer_key, indent=2) + "\n", encoding="utf-8")
    return answer_key


# =============================================================================
# Programmatic Self-Verification Suite
# =============================================================================
def verify_xlsx_integrity(path: pathlib.Path) -> None:
    with zipfile.ZipFile(path, "r") as zf:
        bad = zf.testzip()
        assert bad is None, f"Corrupt ZIP member {bad} in {path}"
        names = set(zf.namelist())
        assert "xl/workbook.xml" in names, f"Missing xl/workbook.xml in {path}"
        assert "xl/_rels/workbook.xml.rels" in names, f"Missing workbook rels in {path}"


def verify_all_suites() -> None:
    suites = sorted(p for p in SAMPLES_DIR.iterdir() if p.is_dir())
    assert len(suites) == 4, f"Expected 4 sample suites, found {len(suites)}"

    for suite_dir in suites:
        key_path = suite_dir / "answer-key.json"
        assert key_path.exists(), f"Missing {key_path}"
        key = json.loads(key_path.read_text(encoding="utf-8"))

        for fname in ("original.xlsx", "ai-corrupted.xlsx", "clean-working-copy-output.xlsx"):
            fpath = suite_dir / fname
            assert fpath.exists(), f"Missing {fpath}"
            verify_xlsx_integrity(fpath)
            assert sha256_file(fpath) == key["checksums_sha256"][fname], f"SHA-256 mismatch for {fpath}"

        # Load both formula-view and value-view
        orig_f = openpyxl.load_workbook(suite_dir / "original.xlsx", data_only=False)
        corr_f = openpyxl.load_workbook(suite_dir / "ai-corrupted.xlsx", data_only=False)
        clean_f = openpyxl.load_workbook(suite_dir / "clean-working-copy-output.xlsx", data_only=False)

        orig_v = openpyxl.load_workbook(suite_dir / "original.xlsx", data_only=True)
        corr_v = openpyxl.load_workbook(suite_dir / "ai-corrupted.xlsx", data_only=True)
        clean_v = openpyxl.load_workbook(suite_dir / "clean-working-copy-output.xlsx", data_only=True)

        # Verify sheet names & exact data row counts against answer-key.json
        expected_sheets = list(key["sheets"].keys())
        for label, wb in (("original", orig_f), ("ai-corrupted", corr_f), ("clean", clean_f)):
            assert wb.sheetnames == expected_sheets, f"{suite_dir.name} {label} sheetnames mismatch"
            for sname, sspec in key["sheets"].items():
                actual_rows = wb[sname].max_row - 1
                assert actual_rows == sspec["row_count"], (
                    f"{suite_dir.name} {label} {sname}: expected {sspec['row_count']} rows, got {actual_rows}"
                )

        # Verify zero uncached formula cells across ALL workbooks
        for label, wb_f, wb_v in (
            ("original", orig_f, orig_v),
            ("ai-corrupted", corr_f, corr_v),
            ("clean", clean_f, clean_v),
        ):
            for sname in expected_sheets:
                ws_f = wb_f[sname]
                ws_v = wb_v[sname]
                for row in ws_f.iter_rows(min_row=2):
                    for cell in row:
                        if isinstance(cell.value, str) and cell.value.startswith("="):
                            cached = ws_v[cell.coordinate].value
                            assert cached is not None, (
                                f"Uncached formula {suite_dir.name}/{label}/{sname}!{cell.coordinate}"
                            )

        # Verify 100% formula preservation in clean-working-copy-output.xlsx
        for sname in expected_sheets:
            ws_o = orig_f[sname]
            ws_c = clean_f[sname]
            for row in ws_o.iter_rows(min_row=2):
                for cell in row:
                    if isinstance(cell.value, str) and cell.value.startswith("="):
                        clean_val = ws_c[cell.coordinate].value
                        assert clean_val == cell.value, (
                            f"Clean output altered formula at {suite_dir.name}/{sname}!{cell.coordinate}: "
                            f"{cell.value!r} -> {clean_val!r}"
                        )

        # Suite-specific parity checks against answer-key.json
        sid = key["suite_id"]
        if sid == "01-formula-overwritten-and-notes-wiped":
            for defect in key["expected_corruptions"]:
                sname = defect["sheet"]
                ref = defect["cell"]
                if defect["defect_type"] == "formula_overwritten":
                    assert orig_f[sname][ref].value == defect["original_formula"]
                    assert not (isinstance(corr_f[sname][ref].value, str) and corr_f[sname][ref].value.startswith("="))
                    assert math.isclose(float(corr_f[sname][ref].value), float(defect["corrupted_value"]), abs_tol=1e-6)
                    if defect.get("insidious_day1_value_match"):
                        assert math.isclose(
                            float(orig_v[sname][ref].value), float(corr_v[sname][ref].value), abs_tol=1e-6
                        )
                elif defect["defect_type"] == "unauthorized_edit":
                    assert orig_f[sname][ref].value == defect["original_value"]
                    assert corr_f[sname][ref].value is None
                    assert clean_f[sname][ref].value == defect["original_value"]

        elif sid == "02-hallucinated-missing-portal-numbers":
            for defect in key["expected_corruptions"]:
                ref = defect["cell"]
                assert orig_f["SKU_Pricing"][ref].value is None
                assert clean_f["SKU_Pricing"][ref].value is None
                row_idx = int(ref[1:])
                assert clean_f["SKU_Pricing"][f"E{row_idx}"].value == defect["expected_clean_status"]
                if defect["defect_type"] == "empty_string_pollution":
                    assert corr_f["SKU_Pricing"][ref].data_type == "str"
                    err_ref = defect["downstream_error_cell"]
                    assert corr_v["SKU_Pricing"][err_ref].value == "#VALUE!"
                    assert clean_v["SKU_Pricing"][err_ref].value == 0
                else:
                    assert math.isclose(
                        float(corr_f["SKU_Pricing"][ref].value), float(defect["corrupted_value"]), abs_tol=1e-6
                    )
            assert int(clean_v["Audit_Checks"]["C2"].value) == key["expected_metrics"]["clean_count_numeric"]
            assert int(clean_v["Audit_Checks"]["C3"].value) == key["expected_metrics"]["clean_counta_nonblank"]
            assert int(corr_v["Audit_Checks"]["C2"].value) == key["expected_metrics"]["corrupted_count_numeric"]
            assert int(corr_v["Audit_Checks"]["C3"].value) == key["expected_metrics"]["corrupted_counta_nonblank"]

        elif sid == "03-cross-vendor-swap-and-column-inversion":
            # Verify lookalike vendor swap, credit-memo sign flip, qty/price inversion, and Summary!D7 overwrite
            assert clean_f["Invoice_Lines"]["C4"].value == "AIS-90412"
            assert corr_f["Invoice_Lines"]["C4"].value == "AIP-44108"
            assert clean_f["Invoice_Lines"]["C5"].value == "AIP-44108"
            assert corr_f["Invoice_Lines"]["C5"].value == "AIS-90412"
            assert math.isclose(float(clean_f["Invoice_Lines"]["F10"].value), -895.0, abs_tol=1e-6)
            assert math.isclose(float(corr_f["Invoice_Lines"]["F10"].value), 895.0, abs_tol=1e-6)
            assert math.isclose(float(clean_f["Invoice_Lines"]["E13"].value), 250.0, abs_tol=1e-6)
            assert math.isclose(float(clean_f["Invoice_Lines"]["F13"].value), 4.80, abs_tol=1e-6)
            assert math.isclose(float(corr_f["Invoice_Lines"]["E13"].value), 4.80, abs_tol=1e-6)
            assert math.isclose(float(corr_f["Invoice_Lines"]["F13"].value), 250.0, abs_tol=1e-6)
            assert math.isclose(float(clean_v["Invoice_Lines"]["G13"].value), 1200.0, abs_tol=1e-6)
            assert math.isclose(float(corr_v["Invoice_Lines"]["G13"].value), 1200.0, abs_tol=1e-6)
            assert orig_f["Summary"]["D7"].value == "=SUM(D2:D6)"
            assert clean_f["Summary"]["D7"].value == "=SUM(D2:D6)"
            assert not isinstance(corr_f["Summary"]["D7"].value, str)

        elif sid == "04-interrupted-batch-working-copy-isolation":
            # Row 35 (ORD-5034)
            assert orig_f["Portal_Sync"]["A35"].value == "ORD-5034"
            assert orig_f["Portal_Sync"]["D35"].value == "Queued"
            assert corr_f["Portal_Sync"]["D35"].value == "Synced"
            assert corr_f["Portal_Sync"]["E35"].value is None
            assert corr_f["Portal_Sync"]["G35"].value == 1  # overwritten formula!
            assert corr_f["Portal_Sync"]["H35"].value == "Auto-retried after popup"
            assert clean_f["Portal_Sync"]["D35"].value == "INCOMPLETE_NEEDS_PORTAL_CHECK"
            assert clean_f["Portal_Sync"]["E35"].value is None
            assert clean_f["Portal_Sync"]["G35"].value == '=IF(AND(D35="Synced", E35<>""), 1, 0)'
            assert clean_f["Portal_Sync"]["H35"].value == orig_f["Portal_Sync"]["H35"].value
            assert int(clean_v["Batch_Status"]["C3"].value) == 33
            assert int(clean_v["Batch_Status"]["C4"].value) == 1
            assert int(clean_v["Batch_Status"]["C5"].value) == 26
            assert int(corr_v["Batch_Status"]["C3"].value) == 34  # inflated by hardcoded 1 on G35!
            assert int(corr_v["Batch_Status"]["C4"].value) == 0

        print(f"PASS [python-verify] {sid} ({len(expected_sheets)} sheets, 3 workbooks + answer-key.json)")


def main() -> int:
    build_suite_01()
    build_suite_02()
    build_suite_03()
    build_suite_04()
    verify_all_suites()
    print("ALL 4 SUITES GENERATED AND VERIFIED (12 .xlsx workbooks + 4 answer-key.json files).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
