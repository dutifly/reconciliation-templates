"""Rebuild both synthetic controls with Python 3.9+ and openpyxl 3.1.5."""
from datetime import datetime
from io import BytesIO
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent


def sheet(book, title, labels, widths):
    page = book.create_sheet(title)
    page.append(labels.split("|"))
    page.freeze_panes = "B2"
    page.sheet_view.showGridLines = False
    for col, width in enumerate(widths, 1):
        page.column_dimensions[get_column_letter(col)].width = width
    return page


def save(book, target, caches):
    del book["Sheet"]
    for page in book:
        page.auto_filter.ref = page.dimensions
        page.row_dimensions[1].height = 23
        for row in page:
            for c in row:
                header = c.row == 1
                c.font = Font(name="Calibri", bold=header, color="FFFFFF" if header else "153451")
                color = "154761" if header else ("E0F4EF" if c.data_type == "f" else
                                                "EFF5FA" if c.row % 2 == 0 else "FFFFFF")
                c.fill = PatternFill("solid", fgColor=color)
    book.properties.created = datetime(2026, 12, 1)
    buf = BytesIO()
    book.save(buf)
    # Keep ZIP timestamps and core metadata stable. Cache numeric results for preview readers.
    with ZipFile(buf) as source, ZipFile(target, "w") as out:
        for name in sorted(source.namelist()):
            data = source.read(name).replace(b"<v />", b"<v></v>")
            if name == "docProps/core.xml":
                data = re.sub(rb"(<dcterms:modified[^>]*>).*?</", rb"\g<1>2026-12-01T00:00:00Z</", data)
            for i, page in enumerate(book, 1):
                if name == f"xl/worksheets/sheet{i}.xml":
                    for addr, value in caches.get(page.title, {}).items():
                        pattern = rb'(<c r="' + addr.encode() + rb'"[^>]*><f>[^<]*</f><v>)</v>'
                        data, n = re.subn(pattern, lambda m: m[1] + str(value).encode() + b"</v>", data)
                        assert n == 1, addr
            out.writestr(ZipInfo(name), data)
    cached = load_workbook(target, data_only=True)
    formulas = load_workbook(target)
    for page in book:
        for row in page:
            for c in row:
                assert formulas[page.title][c.coordinate].value == c.value
                if c.data_type == "f":
                    assert cached[page.title][c.coordinate].value == caches[page.title][c.coordinate]


def shipments(candidate):
    book = Workbook()
    s = sheet(book, "Shipments", "Tracking ID|Yesterday|Status|Variance|Changes to date|Manager notes",
              [20, 19, 19, 15, 22, 36])
    log = sheet(book, "Reads", "Tracking ID|Outcome|Returned status", [20, 18, 24])
    cache = {}
    total = 0
    for i in range(1, 46):
        key = f"PKG-{i:03}"
        row = i + 1
        changed = candidate and i in (2, 6, 9, 14, 18)
        status = "Delivered" if changed else "In transit"
        total += int(changed)
        s.append([key, "In transit", status, f"=--(B{row}<>C{row})", f"=SUM($D$2:D{row})",
                  "Check dock receipt" if i % 3 == 0 else "Retain dispatch reference"])
        cache.update({f"D{row}": int(changed), f"E{row}": total})
        if candidate and i <= 19:
            log.append([key, "Read" if i < 19 else "Blocked", status if i < 19 else None])
    name = "interrupted_candidate_row19" if candidate else "shipment_master_45rows"
    save(book, ROOT / "mid-batch-interruption-row34" / (name + ".xlsx"), {"Shipments": cache})


def close():
    book = Workbook()
    plan = sheet(book, "Expected", "Property|Building|Report|Period|Copies|Missing|Extra",
                 [15, 24, 23, 15, 13, 13, 13])
    files = sheet(book, "Received", "Property|Report|Period|File", [15, 23, 15, 44])
    buildings = dict(LC17="Lilac Court", AR26="Amber Row", BF03="Beech Flats", CD21="Cedar Dock",
                     EH12="Elm Hall", FM08="Fern Mill", GP05="Grove Park", HS14="Hazel Steps")
    cache = {}
    for key, building in buildings.items():
        for report in ("Rent roll", "Income statement", "AP aging"):
            r = plan.max_row + 1
            count = {"LC17": 2, "AR26": 0}.get(key, 1) if report == "AP aging" else 1
            plan.append([key, building, report, "2026-11",
                         f"=COUNTIFS(Received!A$2:A$100,A{r},Received!B$2:B$100,C{r},Received!C$2:C$100,D{r})",
                         f"=--(E{r}=0)", f"=MAX(0,E{r}-1)"])
            cache.update({f"E{r}": count, f"F{r}": int(count == 0), f"G{r}": max(0, count-1)})
            for version in range(1, count+1):
                files.append([key, report, "2026-11", f"{key}_202611_{report}_v{version}.xlsx"])
    assert files.max_row == plan.max_row == 25
    save(book, ROOT / "yardi-breeze-month-end-control/property_export_control_24files.xlsx",
         {"Expected": cache})


if __name__ == "__main__":
    shipments(False)
    shipments(True)
    close()
