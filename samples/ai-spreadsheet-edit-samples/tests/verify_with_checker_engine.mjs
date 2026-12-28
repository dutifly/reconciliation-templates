#!/usr/bin/env node
/**
 * Live compatibility test against Dutifly's browser-local `.xlsx` diff engine
 * (`public/_local-tools/compare-two-excel-files/index.html`, read-only).
 *
 * Loads the exact pure-JS ZIP + deflate-raw + XML parser (`parseXlsxBuffer`)
 * and `compareWorkbooks` / `buildAuditCsv` functions inside a Node `vm`
 * sandbox, then runs all 4 `(original.xlsx, ai-corrupted.xlsx)` and
 * `(original.xlsx, clean-working-copy-output.xlsx)` benchmark pairs through it.
 */

import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import vm from "node:vm";
const deepEqualRealmSafe = (a, b, msg) => assert.deepStrictEqual(JSON.parse(JSON.stringify(a)), JSON.parse(JSON.stringify(b)), msg);

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, "..");
const SAMPLES_DIR = path.join(REPO_ROOT, "samples");
const CHECKER_HTML_PATH =
  process.env.DUTIFLY_CHECKER_HTML ||
  path.resolve(REPO_ROOT, "../../../sre-website/public/_local-tools/compare-two-excel-files/index.html");

function decodeXmlEntities(text) {
  return String(text)
    .replace(/&amp;/g, "&")
    .replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">")
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'")
    .replace(/&apos;/g, "'");
}

function makeMiniElement(tagName, attributes) {
  const localName = tagName.includes(":")
    ? tagName.slice(tagName.indexOf(":") + 1)
    : tagName;
  return {
    tagName,
    localName,
    attributes,
    children: [],
    textParts: [],
    getAttribute(name) {
      return Object.prototype.hasOwnProperty.call(this.attributes, name)
        ? this.attributes[name]
        : null;
    },
    getElementsByTagName(name) {
      const out = [];
      const walk = (node) => {
        for (const child of node.children) {
          if (name === "*" || child.tagName === name || child.localName === name) {
            out.push(child);
          }
          walk(child);
        }
      };
      walk(this);
      return out;
    },
    get textContent() {
      let res = this.textParts.join("");
      for (const c of this.children) res += c.textContent;
      return res;
    },
  };
}

class MiniDOMParser {
  parseFromString(xml) {
    const root = makeMiniElement("#document", {});
    const stack = [root];
    const tokenRe =
      /<\?[\s\S]*?\?>|<!--[\s\S]*?-->|<\/([^>\s]+)\s*>|<([^\s/>]+)([^>]*?)(\/?)>|([^<]+)/g;
    let m;
    while ((m = tokenRe.exec(xml)) !== null) {
      if (m[1]) {
        const closing = m[1];
        if (stack.length <= 1 || stack[stack.length - 1].tagName !== closing) {
          const errEl = makeMiniElement("parsererror", {});
          errEl.textParts.push(`Mismatched closing tag </${closing}>`);
          root.children.push(errEl);
          return root;
        }
        stack.pop();
      } else if (m[2]) {
        const tag = m[2];
        const attrStr = m[3] || "";
        const selfClosing = m[4] === "/";
        const attrs = {};
        const attrRe = /([^\s=]+)\s*=\s*"([^"]*)"/g;
        let am;
        while ((am = attrRe.exec(attrStr)) !== null) {
          attrs[am[1]] = decodeXmlEntities(am[2]);
        }
        const el = makeMiniElement(tag, attrs);
        stack[stack.length - 1].children.push(el);
        if (!selfClosing) stack.push(el);
      } else if (m[5]) {
        stack[stack.length - 1].textParts.push(decodeXmlEntities(m[5]));
      }
    }
    if (stack.length !== 1) {
      const errEl = makeMiniElement("parsererror", {});
      errEl.textParts.push("Unclosed XML element");
      root.children.push(errEl);
    }
    return root;
  }
}

function loadLiveCheckerEngine() {
  assert.ok(
    existsSync(CHECKER_HTML_PATH),
    `Live checker HTML not found at ${CHECKER_HTML_PATH}`,
  );
  const html = readFileSync(CHECKER_HTML_PATH, "utf8");
  const scriptMatches = [
    ...html.matchAll(
      /<script(?![^>]*type="application\/ld\+json")[^>]*>([\s\S]*?)<\/script>/gi,
    ),
  ];
  assert.equal(
    scriptMatches.length,
    1,
    "compare-two-excel-files/index.html must contain exactly one inline engine <script>",
  );

  const sandbox = {
    console,
    Date,
    Math,
    Number,
    String,
    Boolean,
    Array,
    Object,
    Map,
    Set,
    RegExp,
    Error,
    JSON,
    Uint8Array,
    DataView,
    ArrayBuffer,
    TextDecoder,
    TextEncoder,
    DecompressionStream,
    DOMParser: MiniDOMParser,
    URLSearchParams,
    window: {},
  };
  sandbox.globalThis = sandbox;
  vm.runInNewContext(scriptMatches[0][1], sandbox, {
    filename: "compare-two-excel-files.inline.js",
  });
  const engine = sandbox.__DUTIFLY_TOOL_ENGINE__;
  assert.ok(engine, "Checker HTML must expose __DUTIFLY_TOOL_ENGINE__");
  return engine;
}

async function parseFile(engine, filePath) {
  const buf = readFileSync(filePath);
  const ab = buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.byteLength);
  const wb = await engine.parseXlsxBuffer(ab);
  assert.equal(
    wb.warnings.length,
    0,
    `${path.relative(REPO_ROOT, filePath)} produced unexpected parse warnings: ${wb.warnings.join("; ")}`,
  );
  return wb;
}

function getSheet(wb, name) {
  const sheet = wb.sheets.find((s) => s.name === name);
  assert.ok(sheet, `Sheet "${name}" not found in workbook`);
  return sheet;
}

function assertCleanPreservesAllFormulasAndNonFormulaProtectedCols(res, allowedCols, context) {
  assert.equal(res.counts.formulaOverwritten, 0, `${context}: expected 0 formulaOverwritten`);
  assert.equal(res.counts.formulaChanged, 0, `${context}: expected 0 formulaChanged`);
  assert.equal(res.counts.constantToFormula, 0, `${context}: expected 0 constantToFormula`);
  assert.equal(res.counts.rowAdded, 0, `${context}: expected 0 rowAdded`);
  assert.equal(res.counts.rowMissing, 0, `${context}: expected 0 rowMissing`);
  assert.equal(res.counts.headerChanged, 0, `${context}: expected 0 headerChanged`);
  assert.equal(res.counts.keyWarnings, 0, `${context}: expected 0 keyWarnings`);

  const allowedSet = new Set(allowedCols);
  for (const f of res.findings) {
    if (f.type === "unauthorized_edit") {
      // The only permissible value shift outside allowedColumns is a preserved formula recalculating its cached <v>
      assert.ok(
        f.origFormula && f.origFormula === f.updFormula,
        `${context}: unexpected non-formula edit in protected column ${f.column} (${f.cellRef}): ${f.detail}`,
      );
      assert.ok(!allowedSet.has(f.column));
    }
  }
}

async function verifySuite01(engine) {
  const dir = path.join(SAMPLES_DIR, "01-formula-overwritten-and-notes-wiped");
  const key = JSON.parse(readFileSync(path.join(dir, "answer-key.json"), "utf8"));
  const orig = await parseFile(engine, path.join(dir, "original.xlsx"));
  const corr = await parseFile(engine, path.join(dir, "ai-corrupted.xlsx"));
  const clean = await parseFile(engine, path.join(dir, "clean-working-copy-output.xlsx"));

  // Tracker: original vs ai-corrupted
  const trackerCfg = {
    keyColumns: key.sheets.Tracker.primary_key,
    allowedColumns: key.sheets.Tracker.allowed_edit_columns,
    numericTolerance: 0,
  };
  const resCorrTracker = engine.compareWorkbooks(
    getSheet(orig, "Tracker"),
    getSheet(corr, "Tracker"),
    trackerCfg,
  );
  assert.equal(resCorrTracker.counts.formulaOverwritten, 3, "Suite 01 Tracker: must catch 3 formula overwrites");
  const fCells = resCorrTracker.findings
    .filter((f) => f.type === "formula_overwritten")
    .map((f) => f.cellRef)
    .sort();
  deepEqualRealmSafe(fCells, ["G11", "G15", "G29"]);

  // Verify the insidious day-1 match at G11 (RW-3010): cached value 0 == hardcoded value 0!
  const insidious = resCorrTracker.findings.find(
    (f) => f.type === "formula_overwritten" && f.cellRef === "G11",
  );
  assert.ok(insidious, "Suite 01: must catch insidious day-1 match at G11");
  assert.equal(insidious.key, "RW-3010");
  assert.equal(insidious.origFormula, "=E11-F11");
  assert.equal(insidious.origValue, "0");
  assert.equal(insidious.updValue, "0");

  // Verify 2 Manager_Notes wipes flagged as unauthorized_edit
  const noteWipes = resCorrTracker.findings.filter(
    (f) => f.type === "unauthorized_edit" && f.column === "Manager_Notes",
  );
  assert.equal(noteWipes.length, 2, "Suite 01: must catch 2 Manager_Notes wipes");
  deepEqualRealmSafe(
    noteWipes.map((f) => `${f.key}:${f.cellRef}`).sort(),
    ["RW-3005:I6", "RW-3022:I23"],
  );

  // Summary: original vs ai-corrupted
  const summaryCfg = {
    keyColumns: key.sheets.Summary.primary_key,
    allowedColumns: [],
    numericTolerance: 0,
  };
  const resCorrSummary = engine.compareWorkbooks(
    getSheet(orig, "Summary"),
    getSheet(corr, "Summary"),
    summaryCfg,
  );
  assert.equal(resCorrSummary.counts.formulaOverwritten, 1, "Suite 01 Summary: must catch 1 SUMIFS overwrite");
  const sumOverwrite = resCorrSummary.findings.find((f) => f.type === "formula_overwritten");
  assert.equal(sumOverwrite.cellRef, "C2");
  assert.equal(sumOverwrite.key, "SUM-01");

  // Clean working copy: 0 formula overwrites, 0 Manager_Notes wipes, 0 protected non-formula edits
  const resCleanTracker = engine.compareWorkbooks(
    getSheet(orig, "Tracker"),
    getSheet(clean, "Tracker"),
    trackerCfg,
  );
  assertCleanPreservesAllFormulasAndNonFormulaProtectedCols(
    resCleanTracker,
    trackerCfg.allowedColumns,
    "Suite 01 clean Tracker",
  );
  assert.equal(
    resCleanTracker.findings.filter((f) => f.column === "Manager_Notes").length,
    0,
  );
  const resCleanSummary = engine.compareWorkbooks(
    getSheet(orig, "Summary"),
    getSheet(clean, "Summary"),
    summaryCfg,
  );
  assertCleanPreservesAllFormulasAndNonFormulaProtectedCols(
    resCleanSummary,
    [],
    "Suite 01 clean Summary",
  );

  // Audit CSV export check
  const csv = engine.buildAuditCsv(resCorrTracker);
  assert.ok(csv.startsWith("Severity,Finding_Type,Primary_Key,Cell_Ref,Column,"));
  assert.ok(csv.includes("Formula Overwritten With Constant"));
  assert.ok(csv.includes("RW-3010"));

  console.log("PASS [checker-engine] 01-formula-overwritten-and-notes-wiped");
}

async function verifySuite02(engine) {
  const dir = path.join(SAMPLES_DIR, "02-hallucinated-missing-portal-numbers");
  const key = JSON.parse(readFileSync(path.join(dir, "answer-key.json"), "utf8"));
  const orig = await parseFile(engine, path.join(dir, "original.xlsx"));
  const corr = await parseFile(engine, path.join(dir, "ai-corrupted.xlsx"));
  const clean = await parseFile(engine, path.join(dir, "clean-working-copy-output.xlsx"));

  const pricingCfg = {
    keyColumns: key.sheets.SKU_Pricing.primary_key,
    allowedColumns: key.sheets.SKU_Pricing.allowed_edit_columns,
    numericTolerance: 0,
  };

  // original vs ai-corrupted: detects empty->string on C4 & C10, #VALUE! on D4 & D10, plus 44.5 and 0
  const resCorr = engine.compareWorkbooks(
    getSheet(orig, "SKU_Pricing"),
    getSheet(corr, "SKU_Pricing"),
    pricingCfg,
  );
  const emptyToStr = resCorr.findings.filter(
    (f) => f.column === "Portal_Price" && f.detail.includes("type changed: empty -> string"),
  );
  deepEqualRealmSafe(
    emptyToStr.map((f) => `${f.key}:${f.cellRef}`).sort(),
    ["SKU-403:C4", "SKU-409:C10"],
    "Suite 02: must detect empty->string pollution on C4 and C10",
  );
  const valueErrors = resCorr.findings.filter(
    (f) => f.column === "Markup_Preview" && f.updValue === "#VALUE!",
  );
  deepEqualRealmSafe(
    valueErrors.map((f) => `${f.key}:${f.cellRef}`).sort(),
    ["SKU-403:D4", "SKU-409:D10"],
    "Suite 02: must detect #VALUE! downstream errors on D4 and D10",
  );
  const sku404 = resCorr.findings.find((f) => f.key === "SKU-404" && f.column === "Portal_Price");
  assert.equal(sku404.updValue, "44.5");
  const sku407 = resCorr.findings.find((f) => f.key === "SKU-407" && f.column === "Portal_Price");
  assert.equal(sku407.updValue, "0");

  // original vs clean-working-copy-output: 0 formula overwrites, 0 #VALUE! errors, 4 unavailable Portal_Price remain empty
  const resClean = engine.compareWorkbooks(
    getSheet(orig, "SKU_Pricing"),
    getSheet(clean, "SKU_Pricing"),
    pricingCfg,
  );
  assertCleanPreservesAllFormulasAndNonFormulaProtectedCols(
    resClean,
    pricingCfg.allowedColumns,
    "Suite 02 clean SKU_Pricing",
  );
  assert.equal(
    resClean.findings.filter((f) => f.updValue === "#VALUE!").length,
    0,
    "Suite 02 clean: must have 0 #VALUE! errors",
  );
  for (const sku of ["SKU-403", "SKU-404", "SKU-407", "SKU-409"]) {
    const priceDiff = resClean.findings.find((f) => f.key === sku && f.column === "Portal_Price");
    assert.equal(priceDiff, undefined, `Suite 02 clean: ${sku} Portal_Price must stay genuinely empty`);
  }

  // Audit_Checks: clean vs ai-corrupted confirms COUNTA inflation (8 -> 12) and COUNT inflation (8 -> 10)
  const resAudit = engine.compareWorkbooks(
    getSheet(clean, "Audit_Checks"),
    getSheet(corr, "Audit_Checks"),
    { keyColumns: ["Check_ID"], allowedColumns: [], numericTolerance: 0 },
  );
  const countaDiff = resAudit.findings.find((f) => f.key === "CHK-02");
  assert.equal(countaDiff.origValue, "8");
  assert.equal(countaDiff.updValue, "12");

  console.log("PASS [checker-engine] 02-hallucinated-missing-portal-numbers");
}

async function verifySuite03(engine) {
  const dir = path.join(SAMPLES_DIR, "03-cross-vendor-swap-and-column-inversion");
  const key = JSON.parse(readFileSync(path.join(dir, "answer-key.json"), "utf8"));
  const orig = await parseFile(engine, path.join(dir, "original.xlsx"));
  const corr = await parseFile(engine, path.join(dir, "ai-corrupted.xlsx"));
  const clean = await parseFile(engine, path.join(dir, "clean-working-copy-output.xlsx"));

  // Summary: original vs ai-corrupted catches D7 rollup formula overwrite
  const resCorrSummary = engine.compareWorkbooks(
    getSheet(orig, "Summary"),
    getSheet(corr, "Summary"),
    { keyColumns: ["Vendor_ID"], allowedColumns: [], numericTolerance: 0 },
  );
  assert.equal(resCorrSummary.counts.formulaOverwritten, 1, "Suite 03 Summary: must catch D7 overwrite");
  assert.equal(
    resCorrSummary.findings.find((f) => f.type === "formula_overwritten").cellRef,
    "D7",
  );

  // Clean working copy: 0 formula overwrites across all 3 sheets; Vendor_Master 100% unchanged
  const linesCfg = {
    keyColumns: key.sheets.Invoice_Lines.primary_key,
    allowedColumns: key.sheets.Invoice_Lines.allowed_edit_columns,
    numericTolerance: 0,
  };
  const resCleanLines = engine.compareWorkbooks(
    getSheet(orig, "Invoice_Lines"),
    getSheet(clean, "Invoice_Lines"),
    linesCfg,
  );
  assertCleanPreservesAllFormulasAndNonFormulaProtectedCols(
    resCleanLines,
    linesCfg.allowedColumns,
    "Suite 03 clean Invoice_Lines",
  );
  const resCleanMaster = engine.compareWorkbooks(
    getSheet(orig, "Vendor_Master"),
    getSheet(clean, "Vendor_Master"),
    { keyColumns: ["Vendor_ID"], allowedColumns: [], numericTolerance: 0 },
  );
  assert.equal(resCleanMaster.findings.length, 0, "Suite 03 clean: Vendor_Master must be untouched");

  const resCleanSummary = engine.compareWorkbooks(
    getSheet(orig, "Summary"),
    getSheet(clean, "Summary"),
    { keyColumns: ["Vendor_ID"], allowedColumns: [], numericTolerance: 0 },
  );
  assertCleanPreservesAllFormulasAndNonFormulaProtectedCols(
    resCleanSummary,
    [],
    "Suite 03 clean Summary",
  );

  // Semantic diff (clean vs ai-corrupted) catches cross-vendor swap, credit-memo sign flip, and Qty/Price inversion
  const resSemantic = engine.compareWorkbooks(
    getSheet(clean, "Invoice_Lines"),
    getSheet(corr, "Invoice_Lines"),
    { keyColumns: ["Line_ID"], allowedColumns: [], numericTolerance: 0 },
  );
  const fByKeyCol = (k, col) => resSemantic.findings.find((f) => f.key === k && f.column === col);
  assert.equal(fByKeyCol("LN-7003", "Invoice_No").origValue, "AIS-90412");
  assert.equal(fByKeyCol("LN-7003", "Invoice_No").updValue, "AIP-44108");
  assert.equal(fByKeyCol("LN-7004", "Invoice_No").origValue, "AIP-44108");
  assert.equal(fByKeyCol("LN-7004", "Invoice_No").updValue, "AIS-90412");
  assert.equal(fByKeyCol("LN-7009", "Unit_Price").origValue, "-895");
  assert.equal(fByKeyCol("LN-7009", "Unit_Price").updValue, "895");
  assert.equal(fByKeyCol("LN-7012", "Quantity").origValue, "250");
  assert.equal(fByKeyCol("LN-7012", "Quantity").updValue, "4.8");
  assert.equal(fByKeyCol("LN-7012", "Unit_Price").origValue, "4.8");
  assert.equal(fByKeyCol("LN-7012", "Unit_Price").updValue, "250");
  // Notice Line_Total on LN-7012 stays 1200 in both — proving why per-cell diff is required!
  assert.equal(fByKeyCol("LN-7012", "Line_Total"), undefined);

  console.log("PASS [checker-engine] 03-cross-vendor-swap-and-column-inversion");
}

async function verifySuite04(engine) {
  const dir = path.join(SAMPLES_DIR, "04-interrupted-batch-working-copy-isolation");
  const key = JSON.parse(readFileSync(path.join(dir, "answer-key.json"), "utf8"));
  const orig = await parseFile(engine, path.join(dir, "original.xlsx"));
  const corr = await parseFile(engine, path.join(dir, "ai-corrupted.xlsx"));
  const clean = await parseFile(engine, path.join(dir, "clean-working-copy-output.xlsx"));

  const syncCfg = {
    keyColumns: key.sheets.Portal_Sync.primary_key,
    allowedColumns: key.sheets.Portal_Sync.allowed_edit_columns,
    numericTolerance: 0,
  };

  // original vs ai-corrupted: catches G35 formula overwrite + H35 Ops_Notes unauthorized edit + half-filled Row 35
  const resCorr = engine.compareWorkbooks(
    getSheet(orig, "Portal_Sync"),
    getSheet(corr, "Portal_Sync"),
    syncCfg,
  );
  assert.equal(resCorr.counts.formulaOverwritten, 1, "Suite 04: must catch G35 formula overwrite");
  const g35 = resCorr.findings.find((f) => f.type === "formula_overwritten");
  assert.equal(g35.key, "ORD-5034");
  assert.equal(g35.cellRef, "G35");

  const h35 = resCorr.findings.find(
    (f) => f.type === "unauthorized_edit" && f.column === "Ops_Notes",
  );
  assert.ok(h35, "Suite 04: must catch protected Ops_Notes corruption at H35");
  assert.equal(h35.key, "ORD-5034");
  assert.equal(h35.cellRef, "H35");

  const d35Corr = resCorr.findings.find(
    (f) => f.key === "ORD-5034" && f.column === "Portal_Status",
  );
  assert.equal(d35Corr.updValue, "Synced");
  const e35Corr = resCorr.findings.find(
    (f) => f.key === "ORD-5034" && f.column === "Confirmation_ID",
  );
  assert.equal(e35Corr, undefined, "Suite 04 corrupted: ORD-5034 Confirmation_ID is missing (still blank)");

  // original vs clean-working-copy-output: 0 formula overwrites, 0 Ops_Notes changes, Row 35 explicitly marked INCOMPLETE_NEEDS_PORTAL_CHECK
  const resClean = engine.compareWorkbooks(
    getSheet(orig, "Portal_Sync"),
    getSheet(clean, "Portal_Sync"),
    syncCfg,
  );
  assertCleanPreservesAllFormulasAndNonFormulaProtectedCols(
    resClean,
    syncCfg.allowedColumns,
    "Suite 04 clean Portal_Sync",
  );
  assert.equal(
    resClean.findings.filter((f) => f.column === "Ops_Notes").length,
    0,
  );
  const d35Clean = resClean.findings.find(
    (f) => f.key === "ORD-5034" && f.column === "Portal_Status",
  );
  assert.equal(d35Clean.origValue, "Queued");
  assert.equal(d35Clean.updValue, "INCOMPLETE_NEEDS_PORTAL_CHECK");

  // Rows 36..61 (ORD-5035..ORD-5060) have zero changes in clean working copy
  const staleRangeDiffs = resClean.findings.filter((f) => {
    const num = Number(String(f.key).replace("ORD-", ""));
    return Number.isFinite(num) && num >= 5035;
  });
  assert.equal(staleRangeDiffs.length, 0, "Suite 04 clean: Rows 36..61 must remain untouched Queued");

  const resCleanBatch = engine.compareWorkbooks(
    getSheet(orig, "Batch_Status"),
    getSheet(clean, "Batch_Status"),
    { keyColumns: ["Status_ID"], allowedColumns: [], numericTolerance: 0 },
  );
  assertCleanPreservesAllFormulasAndNonFormulaProtectedCols(
    resCleanBatch,
    [],
    "Suite 04 clean Batch_Status",
  );

  console.log("PASS [checker-engine] 04-interrupted-batch-working-copy-isolation");
}

async function main() {
  const engine = loadLiveCheckerEngine();
  await verifySuite01(engine);
  await verifySuite02(engine);
  await verifySuite03(engine);
  await verifySuite04(engine);
  console.log(
    "ALL 4 BENCHMARK SUITES PASSED 100% LIVE COMPATIBILITY WITH compare-two-excel-files ENGINE.",
  );
}

main().catch((err) => {
  console.error("VERIFICATION FAILED:", err);
  process.exit(1);
});
