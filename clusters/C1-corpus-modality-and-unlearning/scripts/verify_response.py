#!/usr/bin/env python3
"""Deterministic verifier for a PhD cross-talk response package.

Enforces:
1. Monkey Digest human-ATTN word budgets across L0-L5, Essays I-IV, and Leaves P1-P5,
   plus exact Attention Strip (XX words) heading-to-body consistency.
2. Exact 5x7 Ridge (1) / Hole (0) support-mask integrity, non-blank Active Ridge bodies
   (>= 20 words each), concise 1-line Punched Hole pointers (<= 25 words each), and
   zero cross-pillar forbidden-term leakage.
3. Strict Stage-0 prereg invariants (status, zero_fabricated_numbers, exact U1..U5 gate
   IDs, non-empty metric strings, neutral ville_e_value_stage0 == 1.0, plausible
   pdf_bytes >= 100000, valid non-zero PDF sha256/pages) and MITNC-1.0 LICENSE.
4. Zero private-vault / local-filesystem / internal-codename leaks (SHA-256 token &
   3-word phrase hashes + self-scan) and zero house-style AI cliches.
5. Presence of '## What We Cannot Say' (Markdown), 'what_we_cannot_say' (JSON), and
   'certifies_zero_unknowns: false' bounds, plus full GFM table column-count safety.
6. Local markdown relative link integrity and SHA256SUMS.txt verification.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FORBIDDEN_PATH_PATTERNS = [
    r"(?<![A-Za-z0-9.-])/home/[a-zA-Z0-9._-]+",
    r"(?<![A-Za-z0-9.-])/Users/[a-zA-Z0-9._-]+",
    r"[A-Za-z]:\\Users\\[a-zA-Z0-9._-]+",
]

# SHA-256[:16] lowercase token & phrase hashes for internal-only codenames (zero plaintext in public scripts)
FORBIDDEN_TOKEN_SHA256_16 = frozenset(
    {
        "6c75189518f5fd03",
        "7a36bf07519a2319",
        "2c7a92cb7e394033",
        "43c46b9167528623",
        "25fcc7018bc44681",
        "6761bca9dc5f3303",
        "ef77165974a42e40",
        "5bfd8eeac26f2ee9",
    }
)
FORBIDDEN_PHRASE_SHA256_16 = frozenset({"8612bfb2863a44c8"})
FORBIDDEN_PREFIX_LENS = (5, 11, 12, 13, 15, 16, 24)

FORBIDDEN_STYLE_PATTERNS = [
    r"This isn't [^\n]{1,60} — it's ",
    r"This is not [^\n]{1,60} — it is ",
    r"\bSounds obvious, right\?",
    r"\bAnd here's the kicker:",
    r"\brock-solid\b",
    r"\btrivially\b",
    r"\bdelve\b",
    r"\bwalk(?:ing|ed|s)?\s+(?:the\s+|our\s+)?(?:4|four\s+)?dogs?\b",
    r"\b(?:4|four|two|three|cross)[\s-]+dogs?\b",
]

LAYER_CAPS = {
    "L0": 280,
    "L1": 1100,
    "L2": 1600,
    "L3": 1100,
    "L4": 900,
    "L5": 2500,
}

EXPECTED_GATE_IDS = {"U1", "U2", "U3", "U4", "U5"}


def scan_forbidden_leaks(text: str) -> list[str]:
    hits: list[str] = []
    for pat in FORBIDDEN_PATH_PATTERNS:
        if re.search(pat, text):
            hits.append(f"path:{pat}")
    seen_toks: set[str] = set()
    for raw in re.findall(r"/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+|[A-Za-z0-9_-]{5,}", text):
        low = raw.lower()
        if low in seen_toks:
            continue
        seen_toks.add(low)
        h = hashlib.sha256(low.encode("utf-8")).hexdigest()[:16]
        if h in FORBIDDEN_TOKEN_SHA256_16:
            hits.append(f"sha256:{h}")
            continue
        for plen in FORBIDDEN_PREFIX_LENS:
            if len(low) >= plen:
                hp = hashlib.sha256(low[:plen].encode("utf-8")).hexdigest()[:16]
                if hp in FORBIDDEN_TOKEN_SHA256_16:
                    hits.append(f"sha256_prefix:{hp}")
                    break
    words = [w.lower() for w in re.findall(r"[A-Za-z]+", text)]
    seen_tri: set[str] = set()
    for i in range(len(words) - 2):
        tri = f"{words[i]} {words[i+1]} {words[i+2]}"
        if tri in seen_tri:
            continue
        seen_tri.add(tri)
        ht = hashlib.sha256(tri.encode("utf-8")).hexdigest()[:16]
        if ht in FORBIDDEN_PHRASE_SHA256_16:
            hits.append(f"sha256_phrase:{ht}")
    return hits


def word_count(text: str) -> int:
    return len(re.findall(r"\b[\w'-]+\b", text))


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tracked_files() -> list[Path]:
    files = []
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(ROOT)
        if rel.parts[0] == ".git" or rel.name == "SHA256SUMS.txt" or "__pycache__" in rel.parts:
            continue
        files.append(p)
    return files


def write_sums() -> None:
    lines = [f"{sha256_file(p)}  {p.relative_to(ROOT).as_posix()}" for p in tracked_files()]
    (ROOT / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def extract_section(text: str, heading: str, stop_at_hr_or_h3: bool = False) -> str:
    stopper = r"(?=^---$|^### |^## |\Z)" if stop_at_hr_or_h3 else r"(?=^## |\Z)"
    pattern = rf"^## {re.escape(heading)}.*?\n(.*?){stopper}"
    m = re.search(pattern, text, flags=re.MULTILINE | re.DOTALL)
    return m.group(1).strip() if m else ""


def check_attn_label(rel: str, text: str, errors: list[str]) -> int:
    m = re.search(r"^## Attention Strip[^\n]*?(\d+)\s+words", text, flags=re.MULTILINE)
    attn = extract_section(text, "Attention Strip", stop_at_hr_or_h3=True)
    awc = word_count(attn)
    if not m:
        errors.append(f"MISSING_ATTN_LABEL: {rel}")
    else:
        claimed = int(m.group(1))
        if claimed != awc:
            errors.append(f"ATTN_LABEL_MISMATCH: {rel} claims {claimed} words, actual {awc}")
    return awc


def check_links(md_path: Path, text: str, errors: list[str]) -> None:
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        clean = target.split("#", 1)[0]
        if not clean:
            continue
        if not (md_path.parent / clean).resolve().exists():
            errors.append(f"BROKEN_LINK in {md_path.relative_to(ROOT)}: {target}")


def _split_gfm_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|") and not stripped.endswith("\\|"):
        stripped = stripped[:-1]
    return re.split(r"(?<!\\)\|", stripped)


def check_gfm_tables(rel: str, text: str, errors: list[str]) -> None:
    lines = text.splitlines()
    in_code = False
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.lstrip().startswith("```"):
            in_code = not in_code
            i += 1
            continue
        if in_code:
            i += 1
            continue
        if line.lstrip().startswith("|"):
            block: list[tuple[int, str]] = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                block.append((i + 1, lines[i]))
                i += 1
            if len(block) < 2:
                errors.append(f"MALFORMED_GFM_TABLE in {rel}:{block[0][0]}: single-row table")
                continue
            header_cols = len(_split_gfm_row(block[0][1]))
            sep_cells = _split_gfm_row(block[1][1])
            if len(sep_cells) != header_cols or not all(re.fullmatch(r"\s*:?-{3,}:?\s*", c) for c in sep_cells):
                errors.append(f"MALFORMED_GFM_SEPARATOR in {rel}:{block[1][0]}: expected {header_cols} delimiter cells")
            for lineno, row in block:
                cols = len(_split_gfm_row(row))
                if cols != header_cols:
                    errors.append(f"GFM_COLUMN_MISMATCH in {rel}:{lineno}: got {cols} cols, expected {header_cols}")
                for span in re.findall(r"`[^`]+`|\$[^$]+\$", row):
                    if re.search(r"(?<!\\)\|", span):
                        errors.append(f"UNESCAPED_GFM_TABLE_PIPE in {rel}:{lineno}: {span}")
        else:
            i += 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write-sums", action="store_true")
    args = ap.parse_args()

    if args.write_sums:
        write_sums()

    errors: list[str] = []

    for pc in ROOT.rglob("__pycache__"):
        errors.append(f"PYCACHE_FOUND: {pc.relative_to(ROOT)}")

    lic_path = ROOT / "LICENSE"
    if not lic_path.exists():
        errors.append("MISSING_LICENSE")
    elif "MIT + NO CLAUDE" not in lic_path.read_text(encoding="utf-8"):
        errors.append("INVALID_LICENSE_EXPECTED_MITNC_1_0")

    digest = json.loads((ROOT / "digest.json").read_text(encoding="utf-8"))
    prereg = json.loads((ROOT / digest["preregistration"]).read_text(encoding="utf-8"))
    mask_doc = json.loads((ROOT / digest["ridge_hole_support_mask"]).read_text(encoding="utf-8"))

    for label, doc in [("digest.json", digest), ("prereg", prereg), ("mask_doc", mask_doc)]:
        if doc.get("certifies_zero_unknowns") is not False:
            errors.append(f"{label} certifies_zero_unknowns must be false")
        wwcs = doc.get("what_we_cannot_say")
        if not isinstance(wwcs, str) or len(wwcs.strip()) < 20:
            errors.append(f"{label} missing non-empty what_we_cannot_say string")

    # Strict Stage-0 prereg semantic checks
    if prereg.get("status") != "STAGE_0_PRE_REGISTERED_NOT_YET_EXECUTED":
        errors.append(f"PREREG_BAD_STATUS: {prereg.get('status')}")
    drc = prereg.get("delta_reporting_contract", {})
    if drc.get("zero_fabricated_numbers") is not True:
        errors.append("PREREG_ZERO_FABRICATED_NUMBERS_MUST_BE_TRUE")
    m0_val = drc.get("ville_e_value_stage0")
    if isinstance(m0_val, bool) or not isinstance(m0_val, (int, float)) or m0_val != 1.0:
        errors.append(f"PREREG_NON_NEUTRAL_STAGE0_M0: {m0_val!r}")
    alpha_val = drc.get("alpha_anytime")
    if isinstance(alpha_val, bool) or not isinstance(alpha_val, (int, float)) or not (0.0 < float(alpha_val) < 1.0):
        errors.append(f"PREREG_INVALID_ALPHA_ANYTIME: {alpha_val!r}")
    if prereg.get("response_id") != digest.get("response_id"):
        errors.append(f"PREREG_DIGEST_RESPONSE_ID_MISMATCH: {prereg.get('response_id')} vs {digest.get('response_id')}")
    nngs = prereg.get("new_nogoods")
    irng = prereg.get("inherited_nogood_range")
    if not isinstance(nngs, list) or len(nngs) != 4 or len(set(nngs)) != 4 or not all(isinstance(x, str) and re.fullmatch(r"NG-REC-\d{2}", x) for x in nngs):
        errors.append(f"PREREG_INVALID_NEW_NOGOODS: {nngs!r}")
    else:
        nums = [int(x.split("-")[-1]) for x in nngs]
        if nums != list(range(nums[0], nums[0] + 4)):
            errors.append(f"PREREG_NON_SEQUENTIAL_NEW_NOGOODS: {nngs!r}")
        expected_irng = f"NG-REC-01..{nums[0] - 1:02d}"
        if irng != expected_irng:
            errors.append(f"PREREG_INHERITED_RANGE_MISMATCH: got {irng!r}, want {expected_irng!r}")

    gates = prereg.get("locked_falsification_gates", [])
    if not isinstance(gates, list) or len(gates) != 5:
        errors.append(f"PREREG_EXPECTED_5_GATES: {len(gates) if isinstance(gates, list) else 'invalid'}")
    else:
        seen_gids: set[str] = set()
        seen_ft: set[str] = set()
        seen_fa: set[str] = set()
        for g in gates:
            gid = g.get("gate_id")
            if not isinstance(gid, str) or not gid.strip():
                errors.append(f"PREREG_MISSING_GATE_ID: {g}")
            elif gid in seen_gids:
                errors.append(f"PREREG_DUP_GATE_ID: {gid}")
            else:
                seen_gids.add(gid)
            chap = g.get("chapter")
            if not isinstance(chap, str) or len(chap.strip()) < 5:
                errors.append(f"PREREG_EMPTY_CHAPTER: {gid}")
            metric = g.get("metric")
            if not isinstance(metric, str) or len(metric.strip()) < 10:
                errors.append(f"PREREG_MISSING_OR_SHORT_METRIC: {gid}")
            fa = g.get("falsifies_atlas_if")
            if not isinstance(fa, str) or len(fa.strip()) < 10:
                errors.append(f"PREREG_INVALID_ATLAS_GATE: {gid}")
            elif fa.strip() in seen_fa:
                errors.append(f"PREREG_DUPLICATE_ATLAS_GATE: {gid}")
            else:
                seen_fa.add(fa.strip())
            ft = g.get("falsifies_target_if")
            if not isinstance(ft, str) or len(ft.strip()) < 10:
                errors.append(f"PREREG_NULL_OR_EMPTY_TARGET_GATE: {gid}")
            elif ft.strip() in seen_ft:
                errors.append(f"PREREG_DUPLICATE_TARGET_GATE: {gid}")
            else:
                seen_ft.add(ft.strip())
            if isinstance(ft, str) and isinstance(fa, str) and ft.strip() == fa.strip():
                errors.append(f"PREREG_IDENTICAL_TARGET_AND_ATLAS_GATE: {gid}")
        if seen_gids != EXPECTED_GATE_IDS:
            errors.append(f"PREREG_GATE_ID_SET_MISMATCH: got {sorted(seen_gids)}, want {sorted(EXPECTED_GATE_IDS)}")

    tw = prereg.get("target_work", {})
    if not isinstance(tw.get("title"), str) or len(tw["title"].strip()) < 10:
        errors.append("PREREG_INVALID_TITLE")
    sha = tw.get("pdf_sha256", "")
    if not re.fullmatch(r"[0-9a-f]{64}", sha) or sha == "0" * 64:
        errors.append(f"PREREG_INVALID_PDF_SHA256: {sha}")
    if isinstance(tw.get("pdf_pages"), bool) or not isinstance(tw.get("pdf_pages"), int) or tw["pdf_pages"] < 5:
        errors.append(f"PREREG_INVALID_PDF_PAGES: {tw.get('pdf_pages')}")
    if isinstance(tw.get("pdf_bytes"), bool) or not isinstance(tw.get("pdf_bytes"), int) or tw["pdf_bytes"] < 100_000:
        errors.append(f"PREREG_IMPLAUSIBLE_PDF_BYTES: {tw.get('pdf_bytes')}")
    if "cluster_arxiv_ids" in tw or "cluster_pdfs" in tw:
        cpdfs = tw.get("cluster_pdfs")
        if not isinstance(cpdfs, list) or len(cpdfs) < 1:
            errors.append("PREREG_EMPTY_OR_MISSING_CLUSTER_PDFS")
        else:
            seen_cslugs: set[str] = set()
            lead_matched = False
            for cp in cpdfs:
                csl = cp.get("slug", "")
                if not isinstance(csl, str) or not csl.strip() or csl in seen_cslugs:
                    errors.append(f"PREREG_BAD_OR_DUP_CLUSTER_PDF_SLUG: {csl!r}")
                seen_cslugs.add(csl)
                csha = cp.get("sha256", "")
                if not isinstance(csha, str) or not re.fullmatch(r"[0-9a-f]{64}", csha) or csha == "0" * 64:
                    errors.append(f"PREREG_INVALID_CLUSTER_PDF_SHA256: {csl}")
                if isinstance(cp.get("pages"), bool) or not isinstance(cp.get("pages"), int) or cp["pages"] < 5:
                    errors.append(f"PREREG_INVALID_CLUSTER_PDF_PAGES: {csl}")
                if isinstance(cp.get("bytes"), bool) or not isinstance(cp.get("bytes"), int) or cp["bytes"] < 10_000:
                    errors.append(f"PREREG_INVALID_CLUSTER_PDF_BYTES: {csl}")
                if csha == sha and cp.get("pages") == tw.get("pdf_pages") and cp.get("bytes") == tw.get("pdf_bytes"):
                    lead_matched = True
            if not lead_matched:
                errors.append("PREREG_LEAD_PDF_NOT_IN_CLUSTER_PDFS")

    for md_req in ("README.md", "ACKNOWLEDGEMENTS.md"):
        mp = ROOT / md_req
        if not mp.exists():
            errors.append(f"MISSING_REQUIRED_MD: {md_req}")
        else:
            mtxt = mp.read_text(encoding="utf-8")
            if "## What We Cannot Say" not in mtxt or "certifies_zero_unknowns: false" not in mtxt:
                errors.append(f"MISSING_UNCERTAINTY_BOUNDS: {md_req}")

    for p in tracked_files():
        rel = p.relative_to(ROOT).as_posix()
        text = p.read_text(encoding="utf-8")
        for hit in scan_forbidden_leaks(text):
            errors.append(f"FORBIDDEN_LEAK ({hit}) in {rel}")
        if rel != "scripts/verify_response.py":
            for pat in FORBIDDEN_STYLE_PATTERNS:
                if re.search(pat, text, flags=re.IGNORECASE):
                    errors.append(f"FORBIDDEN_STYLE ({pat}) in {rel}")
        if p.suffix == ".md":
            check_links(p, text, errors)
            check_gfm_tables(rel, text, errors)

    policy = digest["attention_policy"]
    l0_text = (ROOT / "layers/L0_elevator.md").read_text(encoding="utf-8")
    l0_wc = word_count(l0_text)
    if l0_wc > policy["l0_max_words"]:
        errors.append(f"L0 too long: {l0_wc} > {policy['l0_max_words']} words")

    if len(digest.get("essays", [])) != 4:
        errors.append(f"EXPECTED_4_ESSAYS: got {len(digest.get('essays', []))}")
    seen_eids: set[str] = set()
    seen_epaths: set[str] = set()
    for entry in digest["essays"]:
        eid = entry.get("id", "")
        epath_s = entry.get("path", "")
        if eid in seen_eids:
            errors.append(f"DUPLICATE_ESSAY_ID: {eid}")
        seen_eids.add(eid)
        if epath_s in seen_epaths:
            errors.append(f"DUPLICATE_ESSAY_PATH: {epath_s}")
        seen_epaths.add(epath_s)
        ep = ROOT / entry["path"]
        etext = ep.read_text(encoding="utf-8")
        ewc = word_count(etext)
        if ewc > policy["essay_max_words"]:
            errors.append(f"ESSAY_WORD_CAP_EXCEEDED: {entry['path']} has {ewc} > {policy['essay_max_words']}")
        awc = check_attn_label(entry["path"], etext, errors)
        lo, hi = policy["essay_attn_strip_words"]
        if not (lo <= awc <= hi):
            errors.append(f"ESSAY_ATTN_STRIP_OUT_OF_RANGE: {entry['path']} has {awc} words (want {lo}..{hi})")
        if "## What We Cannot Say" not in etext:
            errors.append(f"MISSING_WHAT_WE_CANNOT_SAY: {entry['path']}")
        if "certifies_zero_unknowns: false" not in etext:
            errors.append(f"MISSING_UNCERTAINTY_FLAG: {entry['path']}")

    seen_layers: set[str] = set()
    for layer in digest["layers"]:
        lvl = layer["level"]
        seen_layers.add(lvl)
        lp = ROOT / layer["path"]
        if lvl == "L4" and "_pvf_" not in lp.name:
            errors.append(f"L4_FILENAME_MISSING_PVF: {layer['path']}")
        ltext = lp.read_text(encoding="utf-8")
        lwc = word_count(ltext)
        if lvl in LAYER_CAPS and lwc > LAYER_CAPS[lvl]:
            errors.append(f"LAYER_WORD_CAP_EXCEEDED: {layer['path']} has {lwc} > {LAYER_CAPS[lvl]}")
        if lvl != "L0":
            check_attn_label(layer["path"], ltext, errors)
        if "## What We Cannot Say" not in ltext:
            errors.append(f"MISSING_WHAT_WE_CANNOT_SAY: {layer['path']}")
        if "certifies_zero_unknowns: false" not in ltext:
            errors.append(f"MISSING_UNCERTAINTY_FLAG: {layer['path']}")
    if seen_layers != {"L0", "L1", "L2", "L3", "L4", "L5"}:
        errors.append(f"INCOMPLETE_DIGEST_LAYERS: {sorted(seen_layers)}")

    all_tangents = list(mask_doc["tangents"].keys())
    if len(all_tangents) != 7:
        errors.append(f"Expected 7 tangents, got {len(all_tangents)}")
    pillars = mask_doc["pillars"]
    if len(pillars) != 5:
        errors.append(f"Expected 5 pillars, got {len(pillars)}")

    tangent_ridge_counts = {t: 0 for t in all_tangents}
    for pname, pspec in pillars.items():
        lpath = ROOT / pspec["leaf_path"]
        ltext = lpath.read_text(encoding="utf-8")
        lwc = word_count(ltext)
        if lwc > policy["leaf_max_words"]:
            errors.append(f"LEAF_WORD_CAP_EXCEEDED: {pspec['leaf_path']} has {lwc} > {policy['leaf_max_words']}")
        if "## What We Cannot Say" not in ltext or "certifies_zero_unknowns: false" not in ltext:
            errors.append(f"LEAF_MISSING_BOUNDS: {pspec['leaf_path']}")

        ridges_sec = extract_section(ltext, "Active Ridges")
        holes_sec = extract_section(ltext, "Punched Holes")
        mask = pspec["mask"]
        bit_list = [mask[t] for t in all_tangents]
        if sum(bit_list) < 2 or bit_list.count(0) < 4:
            errors.append(f"MASK_BALANCE_FAIL: {pname} bits={bit_list}")

        for t, bit in mask.items():
            if bit == 1:
                tangent_ridge_counts[t] += 1
                m_ridge = re.search(
                    rf"^### Ridge `{re.escape(t)}`\s*\n(.*?)(?=^### |\Z)",
                    ridges_sec,
                    flags=re.MULTILINE | re.DOTALL,
                )
                if not m_ridge:
                    errors.append(f"MISSING_ACTIVE_RIDGE: {pname} missing {t}")
                elif word_count(m_ridge.group(1).strip()) < 20:
                    errors.append(f"BLANK_OR_TRIVIAL_ACTIVE_RIDGE: {pname} {t} has <20 words")
                if f"`{t}` (`0`)" in holes_sec:
                    errors.append(f"RIDGE_LISTED_AS_HOLE: {pname} has {t} in Holes")
            elif bit == 0:
                if f"`{t}` (`0`)" not in holes_sec:
                    errors.append(f"MISSING_PUNCHED_HOLE: {pname} missing hole {t}")
                if f"### Ridge `{t}`" in ridges_sec:
                    errors.append(f"HOLE_LEAKED_INTO_RIDGES: {pname} put hole {t} into Active Ridges")
            else:
                errors.append(f"NON_BINARY_MASK: {pname}.{t}={bit}")

        # Enforce concise 1-line pointer discipline inside Punched Holes (no substantive hole paragraphs)
        hole_lines = [ln.strip() for ln in holes_sec.splitlines() if ln.strip()]
        if len(hole_lines) != bit_list.count(0):
            errors.append(f"PUNCHED_HOLES_LINE_COUNT_MISMATCH: {pname} has {len(hole_lines)} lines, expected {bit_list.count(0)} 1-line pointers")
        for hline in hole_lines:
            if not hline.startswith("- `") or word_count(hline) > 25:
                errors.append(f"SUBSTANTIVE_OR_MALFORMED_HOLE_TEXT: {pname} -> {hline[:80]}")

        for bad_term in pspec["forbidden_in_active_ridges"]:
            if bad_term in ridges_sec:
                errors.append(f"CROSS_PILLAR_NOISE_LEAK: {pname} Active Ridges contains '{bad_term}'")

    for t, cnt in tangent_ridge_counts.items():
        if not (1 <= cnt <= 2):
            errors.append(f"TANGENT_NOT_SPARSE: {t} active in {cnt} pillars (want 1..2)")

    # Track-B G05 Attribution, M97 Contestable Anchor & ESSAY_IV <-> PREREG Threshold Alignment Guard
    readme_txt = (ROOT / "README.md").read_text(encoding="utf-8")
    if "We stress-test contemporary systems directly." not in readme_txt:
        errors.append("MISSING_M97_ANCHOR_IN_README")
    if "Hazy Research" not in readme_txt or "Cheng" not in readme_txt:
        errors.append("MISSING_G05_HAZY_ATTRIBUTION_IN_README")
    for p_g05 in tracked_files():
        if p_g05.suffix in (".md", ".json"):
            t_g05 = p_g05.read_text(encoding="utf-8")
            if re.search(r"Atlas(?:'s|’s)?\s+Plato(?:'s|’s)?\s+Key|our\s+Plato(?:'s|’s)?\s+Key", t_g05, flags=re.IGNORECASE):
                errors.append(f"G05_MISATTRIBUTION_VIOLATION in {p_g05.relative_to(ROOT)}")

    # Verify ESSAY_IV gate thresholds match PREREG U1..U5 FIELD-SPECIFICALLY (target vs Atlas clauses, incl. prose thresholds!)
    e4_entries = [e for e in digest.get("essays", []) if e.get("id") == "ESSAY_IV"]
    if len(e4_entries) == 1 and isinstance(gates, list) and len(gates) == 5:
        e4_txt = (ROOT / e4_entries[0]["path"]).read_text(encoding="utf-8")
        def _extract_num_tokens(s: str) -> list[str]:
            # Extract all standalone numeric/comparator threshold literals (ignoring numbers glued inside model/study IDs like Qwen3-8B, W10-11F, H_3, M_5)
            cleaned = re.sub(r"[A-Za-z_][A-Za-z0-9._-]*\d[A-Za-z0-9._-]*", " ", s.replace("`", ""))
            return [re.sub(r"\s+", " ", t.strip()) for t in re.findall(r"(?:>=|<=|>|<)?\s*[+-]?\d+(?:,\d{3})*(?:\.\d+)?(?:\s*(?:%|pp|x|nats|bpw))?", cleaned) if re.search(r"\d", t)]
        for g in gates:
            gid = g.get("gate_id", "")
            m_sec = re.search(
                rf"- \*\*`{re.escape(gid)}`\s*\(.*?(?=\n- \*\*`U[1-5]`|\n## |\Z)",
                e4_txt,
                flags=re.DOTALL,
            )
            if not m_sec:
                errors.append(f"ESSAY_IV_MISSING_GATE_SECTION: {gid}")
                continue
            sec_txt = m_sec.group(0)
            m_tgt = re.search(r"\*Falsifies target if:\*(.*?)(?=\n\s*-\s*\*Falsifies Atlas if:\*|\Z)", sec_txt, flags=re.DOTALL)
            m_atl = re.search(r"\*Falsifies Atlas if:\*(.*?)(?=\Z)", sec_txt, flags=re.DOTALL)
            if not m_tgt or not m_atl:
                errors.append(f"ESSAY_IV_MISSING_TARGET_OR_ATLAS_CLAUSE: {gid}")
                continue
            for field, clause_txt in (("falsifies_target_if", m_tgt.group(1)), ("falsifies_atlas_if", m_atl.group(1))):
                p_toks = _extract_num_tokens(str(g.get(field, "")))
                e_toks = _extract_num_tokens(clause_txt)
                if p_toks != e_toks:
                    errors.append(f"ESSAY_IV_PREREG_FIELD_THRESHOLD_DRIFT ({gid}.{field}): prereg={p_toks} vs essay={e_toks}")

    sums_path = ROOT / "SHA256SUMS.txt"
    if not sums_path.exists():
        errors.append("MISSING_SHA256SUMS: run with --write-sums first")
    else:
        recorded: dict[str, str] = {}
        for line in sums_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            digest_hex, rel = line.split("  ", 1)
            recorded[rel] = digest_hex
        current = {p.relative_to(ROOT).as_posix(): sha256_file(p) for p in tracked_files()}
        if recorded != current:
            errors.append("SHA256SUMS_MISMATCH")

    if errors:
        print("VERIFY_RESPONSE: FAIL")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        f"VERIFY_RESPONSE: PASS "
        f"(essays={len(digest['essays'])}, layers={len(digest['layers'])}, "
        f"leaves={len(pillars)}, tangents={len(all_tangents)}, "
        f"tracked_files={len(tracked_files())}, sha256sums=OK, leaks=0, style_violations=0)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
