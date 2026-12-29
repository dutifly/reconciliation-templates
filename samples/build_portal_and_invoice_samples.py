"""Run with Python 3.9+ and openpyxl 3.1.5 from the samples directory."""
from datetime import datetime, timedelta
from hashlib import sha256

from openpyxl import Workbook

from build_control_samples import ROOT, save, sheet


def ledger():
    book = Workbook()
    page = sheet(book, "Requests",
                 "Request_ID|Start|End|Expected_File|Expected_Bytes|Observed_Bytes|"
                 "Expected_SHA256|Observed_SHA256|Bytes_OK|SHA_OK|Submission_State|File_Verified",
                 [17, 15, 15, 40, 19, 19, 74, 74, 14, 14, 39, 18])
    cache = {}
    for n in range(1, 121):
        r = n + 1
        key = f"REQ-{n:04}"
        start = datetime(2026, 1, 1) + timedelta(days=2 * n)
        end = start + timedelta(days=n % 28)
        name = f"{key}_{start:%Y%m%d}_{end:%Y%m%d}.csv"
        payload = f"id,start,end\n{key},{start:%Y-%m-%d},{end:%Y-%m-%d}\n".encode()
        observed = {3: payload[:-1], 4: payload.replace(b"0004", b"0005")}.get(n, payload)
        if n in (5, 6):
            observed = b""
        state = "OUTCOME_UNKNOWN_TIMEOUT_HOLD" if n == 6 else "READ_ONLY"
        page.append([key, start, end, name, len(payload), len(observed) or None,
                     sha256(payload).hexdigest(), sha256(observed).hexdigest() if observed else None,
                     f'=--AND(ISNUMBER(F{r}),E{r}>0,E{r}=F{r})',
                     f'=--AND(LEN(G{r})=64,G{r}=H{r})', state,
                     f'=--AND(I{r}=1,J{r}=1,K{r}="READ_ONLY")'])
        for col in "BC":
            page[f"{col}{r}"].number_format = "yyyy-mm-dd"
        cache.update({f"I{r}": int(len(observed) == len(payload)),
                      f"J{r}": int(observed == payload), f"L{r}": int(n not in (3, 4, 5, 6))})
    answers = sheet(book, "Expected", "IDs|Verified|Reason", [28, 16, 58])
    answers.append(["0001, 0002, 0007 to 0120", 116, "Payload matches the reference"])
    for key, reason in [("0003", "Missing final newline"), ("0004", "Wrong ID, same size"),
                        ("0005", "Missing export"), ("0006", "Unconfirmed write, hold for vendor")]:
        answers.append([key, 0, reason])
    save(book, ROOT / "portal-batch-id-download-log/portal_download_ledger_120ids.xlsx",
         {"Requests": cache})


def tracker():
    book = Workbook()
    page = sheet(book, "AP",
                 "Supplier|Invoice_ID|Invoice_Date|Invoice_Month|Service_Start|Service_End|"
                 "Amount_USD|Accrual_Period_Formula|Prepaid_Split_Flag|AP_Reviewer_Notes|Source_PDF",
                 [22, 16, 18, 19, 17, 17, 17, 30, 24, 47, 24])
    answers = sheet(book, "Expected", "Invoice_ID|Bill_Month|Service_Month|Review", [18, 18, 20, 42])
    cache = {}
    cases = [
        ("Bay Rigging", "BR-81", "2026-12-04", "2026-11-02", "2026-11-30", 842.50,
         "Match to November lift ticket", "2026-11", 0),
        ("Lark Storage", "LS-14", "2026-12-08", "2026-12-15", "2027-01-14", 3100,
         "Request allocation schedule", None, 1),
        ("Vale Telecom", "VT-70", "2026-12-21", "2027-01-01", "2027-01-31", 175,
         "Check advance billing terms", "2027-01", 1),
        ("Bay Rigging", "BR-82", "2026-12-22", None, None, 407,
         "Awaiting signed work order", None, 1),
    ]
    for r, (vendor, ref, bill, start, end, amount, note, month, flag) in enumerate(cases, 2):
        date, first, last = [datetime.fromisoformat(x) if x else None for x in (bill, start, end)]
        page.append([vendor, ref, date, f'=IF(ISNUMBER(C{r}),YEAR(C{r})*100+MONTH(C{r}),0)',
                     first, last, amount,
                     f'=IF(AND(COUNT(E{r}:F{r})=2,F{r}>=E{r},YEAR(E{r})=YEAR(F{r}),'
                     f'MONTH(E{r})=MONTH(F{r})),YEAR(E{r})*100+MONTH(E{r}),0)',
                     f'=--OR(D{r}=0,H{r}=0,H{r}>D{r})', note, ref + ".pdf"])
        for col in "CEF":
            page[f"{col}{r}"].number_format = "yyyy-mm-dd"
        for col in "DH":
            page[f"{col}{r}"].number_format = '0000"-"00;[Red]0;"CHECK"'
        page[f"G{r}"].number_format = '#,##0.00'
        cache.update({f"D{r}": int(date.strftime("%Y%m")),
                      f"H{r}": int(month.replace("-", "")) if month else 0, f"I{r}": flag})
        answers.append([ref, bill[:7], month or "CHECK", note if flag else "No split"])
    save(book, ROOT / "supplier-pdf-invoice-tracker/ap_service_period_tracker_template.xlsx",
         {"AP": cache})


if __name__ == "__main__":
    ledger()
    tracker()
