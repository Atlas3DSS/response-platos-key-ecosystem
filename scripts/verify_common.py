"""Shared pure-stdlib verification primitives for Atlas3DSS/response-platos-key-ecosystem.

Consolidates T0 cryptographic/schema invariants, T1 precompiled regex FSAs,
and T2 deterministic unit verification logic shared by scripts/verify_domain_repo.py
and the four PK-001..PK-004 verify_response.py entrypoints.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

FORBIDDEN_PATH_RES: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        r"(?<![A-Za-z0-9.-])/home/[a-zA-Z0-9._-]+",
        re.compile(r"(?<![A-Za-z0-9.-])/home/[a-zA-Z0-9._-]+"),
    ),
    (
        r"(?<![A-Za-z0-9.-])/Users/[a-zA-Z0-9._-]+",
        re.compile(r"(?<![A-Za-z0-9.-])/Users/[a-zA-Z0-9._-]+"),
    ),
    (
        r"[A-Za-z]:\\Users\\[a-zA-Z0-9._-]+",
        re.compile(r"[A-Za-z]:\\Users\\[a-zA-Z0-9._-]+"),
    ),
)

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

FORBIDDEN_STYLE_PATTERNS: tuple[str, ...] = (
    r"This isn't [^\n]{1,60} — it's ",
    r"This is not [^\n]{1,60} — it is ",
    r"\bSounds obvious, right\?",
    r"\bAnd here's the kicker:",
    r"\brock-solid\b",
    r"\btrivially\b",
    r"\bdelve\b",
    r"\bwalk(?:ing|ed|s)?\s+(?:the\s+|our\s+)?(?:4|four\s+)?dogs?\b",
    r"\b(?:4|four|two|three|cross)[\s-]+dogs?\b",
)
FORBIDDEN_STYLE_RES: tuple[tuple[str, re.Pattern[str]], ...] = tuple(
    (pat, re.compile(pat, flags=re.IGNORECASE)) for pat in FORBIDDEN_STYLE_PATTERNS
)

LAYER_CAPS: dict[str, int] = {
    "L0": 280,
    "L1": 1100,
    "L2": 1600,
    "L3": 1100,
    "L4": 900,
    "L5": 2500,
}
EXPECTED_GATE_IDS = frozenset({"U1", "U2", "U3", "U4", "U5"})

# Precompiled T1 FSA regex constants
TOKEN_SCAN_RE = re.compile(r"/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+|[A-Za-z0-9_-]{5,}")
WORD_ALPHA_RE = re.compile(r"[A-Za-z]+")
WORD_COUNT_RE = re.compile(r"\b[\w'-]+\b")
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
GFM_SPLIT_RE = re.compile(r"(?<!\\)\|")
GFM_SEP_RE = re.compile(r"\s*:?-{3,}:?\s*")
GFM_SPAN_RE = re.compile(r"`[^`]+`|\$[^$]+\$")
UNESCAPED_PIPE_RE = re.compile(r"(?<!\\)\|")
G05_MISATTR_RE = re.compile(
    r"Atlas(?:'s|’s)?\s+Plato(?:'s|’s)?\s+Key|our\s+Plato(?:'s|’s)?\s+Key",
    flags=re.IGNORECASE,
)
ATTN_LABEL_RE = re.compile(r"^## Attention Strip[^\n]*?(\d+)\s+words", flags=re.MULTILINE)
ATTN_STRIP_RE = re.compile(
    r"^## Attention Strip[^\n]*\n(.*?)(?=^---$|^### |^## |\Z)",
    flags=re.MULTILINE | re.DOTALL,
)
SHA256_HEX_RE = re.compile(r"[0-9a-f]{64}")
NG_REC_RE = re.compile(r"NG-REC-\d{2}")
NUM_GLUED_RE = re.compile(r"[A-Za-z_][A-Za-z0-9._-]*\d[A-Za-z0-9._-]*")
NUM_TOK_RE = re.compile(
    r"(?:>=|<=|>|<)?\s*[+-]?\d+(?:,\d{3})*(?:\.\d+)?(?:\s*(?:%|pp|x|nats|bpw))?"
)
DIGIT_RE = re.compile(r"\d")
WS_COLLAPSE_RE = re.compile(r"\s+")
ESSAY_TGT_RE = re.compile(
    r"\*Falsifies target if:\*(.*?)(?=\n\s*-\s*\*Falsifies Atlas if:\*|\Z)",
    flags=re.DOTALL,
)
ESSAY_ATL_RE = re.compile(r"\*Falsifies Atlas if:\*(.*?)(?=\Z)", flags=re.DOTALL)


def scan_forbidden_leaks(
    text: str,
    safe_toks: set[str] | None = None,
    safe_tris: set[str] | None = None,
) -> list[str]:
    hits: list[str] = []
    for raw_pat, pat in FORBIDDEN_PATH_RES:
        if pat.search(text):
            hits.append(f"path:{raw_pat}")
    seen_toks: set[str] = set()
    for raw in TOKEN_SCAN_RE.findall(text):
        low = raw.lower()
        if low in seen_toks or (safe_toks is not None and low in safe_toks):
            continue
        seen_toks.add(low)
        h = hashlib.sha256(low.encode("utf-8")).hexdigest()[:16]
        if h in FORBIDDEN_TOKEN_SHA256_16:
            hits.append(f"sha256:{h}")
            continue
        pref_hit = False
        for plen in FORBIDDEN_PREFIX_LENS:
            if len(low) >= plen:
                pref = low[:plen]
                if safe_toks is not None and pref in safe_toks:
                    continue
                hp = hashlib.sha256(pref.encode("utf-8")).hexdigest()[:16]
                if hp in FORBIDDEN_TOKEN_SHA256_16:
                    hits.append(f"sha256_prefix:{hp}")
                    pref_hit = True
                    break
                if safe_toks is not None:
                    safe_toks.add(pref)
        if not pref_hit and safe_toks is not None:
            safe_toks.add(low)
    words = [w.lower() for w in WORD_ALPHA_RE.findall(text)]
    seen_tri: set[str] = set()
    for i in range(len(words) - 2):
        tri = f"{words[i]} {words[i + 1]} {words[i + 2]}"
        if tri in seen_tri or (safe_tris is not None and tri in safe_tris):
            continue
        seen_tri.add(tri)
        ht = hashlib.sha256(tri.encode("utf-8")).hexdigest()[:16]
        if ht in FORBIDDEN_PHRASE_SHA256_16:
            hits.append(f"sha256_phrase:{ht}")
        elif safe_tris is not None:
            safe_tris.add(tri)
    return hits


def word_count(text: str) -> int:
    return len(WORD_COUNT_RE.findall(text))


def sha256_file(path: Path) -> str:
    with path.open("rb") as fh:
        if hasattr(hashlib, "file_digest"):
            return hashlib.file_digest(fh, "sha256").hexdigest()
        return hashlib.sha256(fh.read()).hexdigest()


def is_valid_nonzero_sha256(val: object) -> bool:
    return isinstance(val, str) and bool(SHA256_HEX_RE.fullmatch(val)) and val != "0" * 64


def is_nonneg_int(val: object) -> bool:
    return not isinstance(val, bool) and isinstance(val, int) and val >= 0


def tracked_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(root)
        if rel.parts[0] == ".git" or rel.as_posix() == "SHA256SUMS.txt" or "__pycache__" in rel.parts:
            continue
        files.append(p)
    return files


def write_sums(root: Path) -> None:
    lines = [f"{sha256_file(p)}  {p.relative_to(root).as_posix()}" for p in tracked_files(root)]
    (root / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def extract_section(text: str, heading: str, stop_at_hr_or_h3: bool = False) -> str:
    if heading == "Attention Strip" and stop_at_hr_or_h3:
        m = ATTN_STRIP_RE.search(text)
        return m.group(1).strip() if m else ""
    stopper = r"(?=^---$|^### |^## |\Z)" if stop_at_hr_or_h3 else r"(?=^## |\Z)"
    pattern = rf"^## {re.escape(heading)}.*?\n(.*?){stopper}"
    m = re.search(pattern, text, flags=re.MULTILINE | re.DOTALL)
    return m.group(1).strip() if m else ""


def check_attn_label(rel: str, text: str, errors: list[str]) -> int:
    m = ATTN_LABEL_RE.search(text)
    attn = extract_section(text, "Attention Strip", stop_at_hr_or_h3=True)
    awc = word_count(attn)
    if not m:
        errors.append(f"MISSING_ATTN_LABEL: {rel}")
    else:
        claimed = int(m.group(1))
        if claimed != awc:
            errors.append(f"ATTN_LABEL_MISMATCH: {rel} claims {claimed} words, actual {awc}")
    return awc


def check_links(root: Path, md_path: Path, text: str, errors: list[str]) -> None:
    for target in LINK_RE.findall(text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        clean = target.split("#", 1)[0]
        if not clean:
            continue
        if not (md_path.parent / clean).resolve().exists():
            errors.append(f"BROKEN_LINK in {md_path.relative_to(root)}: {target}")


def _split_gfm_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|") and not stripped.endswith("\\|"):
        stripped = stripped[:-1]
    return GFM_SPLIT_RE.split(stripped)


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
            if len(sep_cells) != header_cols or not all(GFM_SEP_RE.fullmatch(c) for c in sep_cells):
                errors.append(
                    f"MALFORMED_GFM_SEPARATOR in {rel}:{block[1][0]}: expected {header_cols} delimiter cells"
                )
            for lineno, row in block:
                cols = len(_split_gfm_row(row))
                if cols != header_cols:
                    errors.append(
                        f"GFM_COLUMN_MISMATCH in {rel}:{lineno}: got {cols} cols, expected {header_cols}"
                    )
                for span in GFM_SPAN_RE.findall(row):
                    if UNESCAPED_PIPE_RE.search(span):
                        errors.append(f"UNESCAPED_GFM_TABLE_PIPE in {rel}:{lineno}: {span}")
        else:
            i += 1


def _extract_num_tokens(s: str) -> list[str]:
    cleaned = NUM_GLUED_RE.sub(" ", s.replace("`", ""))
    return [WS_COLLAPSE_RE.sub(" ", t.strip()) for t in NUM_TOK_RE.findall(cleaned) if DIGIT_RE.search(t)]


def verify_response_unit(
    unit_root: Path,
    write_sums_flag: bool = False,
    safe_toks: set[str] | None = None,
    safe_tris: set[str] | None = None,
    text_cache: dict[Path, str] | None = None,
    hash_cache: dict[Path, str] | None = None,
    leak_checked: set[Path] | None = None,
) -> tuple[int, list[str], str]:
    """Run all deterministic response-unit checks on a PK-001..PK-004 directory."""
    if write_sums_flag:
        write_sums(unit_root)

    errors: list[str] = []
    if safe_toks is None:
        safe_toks = set()
    if safe_tris is None:
        safe_tris = set()

    def _read_and_hash(p: Path) -> tuple[str, str]:
        rp = p.resolve()
        if text_cache is not None and hash_cache is not None and rp in text_cache and rp in hash_cache:
            return text_cache[rp], hash_cache[rp]
        raw = p.read_bytes()
        txt = raw.decode("utf-8")
        dig = hashlib.sha256(raw).hexdigest()
        if text_cache is not None:
            text_cache[rp] = txt
        if hash_cache is not None:
            hash_cache[rp] = dig
        return txt, dig

    def _read_text(p: Path) -> str:
        return _read_and_hash(p)[0]

    for pc in unit_root.rglob("__pycache__"):
        errors.append(f"PYCACHE_FOUND: {pc.relative_to(unit_root)}")

    lic_path = unit_root / "LICENSE"
    if not lic_path.exists():
        errors.append("MISSING_LICENSE")
    elif "MIT + NO CLAUDE" not in _read_text(lic_path):
        errors.append("INVALID_LICENSE_EXPECTED_MITNC_1_0")

    digest = json.loads(_read_text(unit_root / "digest.json"))
    prereg = json.loads(_read_text(unit_root / digest["preregistration"]))
    mask_doc = json.loads(_read_text(unit_root / digest["ridge_hole_support_mask"]))

    for label, doc in [("digest.json", digest), ("prereg", prereg), ("mask_doc", mask_doc)]:
        if doc.get("certifies_zero_unknowns") is not False:
            errors.append(f"{label} certifies_zero_unknowns must be false")
        wwcs = doc.get("what_we_cannot_say")
        if not isinstance(wwcs, str) or len(wwcs.strip()) < 20:
            errors.append(f"{label} missing non-empty what_we_cannot_say string")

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
    if (
        not isinstance(nngs, list)
        or len(nngs) != 4
        or len(set(nngs)) != 4
        or not all(isinstance(x, str) and NG_REC_RE.fullmatch(x) for x in nngs)
    ):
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
    if not is_valid_nonzero_sha256(sha):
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
                if not is_valid_nonzero_sha256(csha):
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
        mp = unit_root / md_req
        if not mp.exists():
            errors.append(f"MISSING_REQUIRED_MD: {md_req}")
        else:
            mtxt = _read_text(mp)
            if "## What We Cannot Say" not in mtxt or "certifies_zero_unknowns: false" not in mtxt:
                errors.append(f"MISSING_UNCERTAINTY_BOUNDS: {md_req}")

    unit_files = tracked_files(unit_root)
    current_hashes: dict[str, str] = {}
    for p in unit_files:
        rel = p.relative_to(unit_root).as_posix()
        text, dig = _read_and_hash(p)
        current_hashes[rel] = dig
        for hit in scan_forbidden_leaks(text, safe_toks=safe_toks, safe_tris=safe_tris):
            errors.append(f"FORBIDDEN_LEAK ({hit}) in {rel}")
        if leak_checked is not None:
            leak_checked.add(p.resolve())
        if rel != "scripts/verify_response.py":
            for raw_pat, pat in FORBIDDEN_STYLE_RES:
                if pat.search(text):
                    errors.append(f"FORBIDDEN_STYLE ({raw_pat}) in {rel}")
        if p.suffix == ".md":
            check_links(unit_root, p, text, errors)
            check_gfm_tables(rel, text, errors)
        if p.suffix in (".md", ".json"):
            if G05_MISATTR_RE.search(text):
                errors.append(f"G05_MISATTRIBUTION_VIOLATION in {rel}")

    policy = digest["attention_policy"]
    l0_text = _read_text(unit_root / "layers/L0_elevator.md")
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
        etext = _read_text(unit_root / entry["path"])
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
        lp = unit_root / layer["path"]
        if lvl == "L4" and "_pvf_" not in lp.name:
            errors.append(f"L4_FILENAME_MISSING_PVF: {layer['path']}")
        ltext = _read_text(lp)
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
        ltext = _read_text(unit_root / pspec["leaf_path"])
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

        hole_lines = [ln.strip() for ln in holes_sec.splitlines() if ln.strip()]
        if len(hole_lines) != bit_list.count(0):
            errors.append(
                f"PUNCHED_HOLES_LINE_COUNT_MISMATCH: {pname} has {len(hole_lines)} lines, "
                f"expected {bit_list.count(0)} 1-line pointers"
            )
        for hline in hole_lines:
            if not hline.startswith("- `") or word_count(hline) > 25:
                errors.append(f"SUBSTANTIVE_OR_MALFORMED_HOLE_TEXT: {pname} -> {hline[:80]}")

        for bad_term in pspec["forbidden_in_active_ridges"]:
            if bad_term in ridges_sec:
                errors.append(f"CROSS_PILLAR_NOISE_LEAK: {pname} Active Ridges contains '{bad_term}'")

    for t, cnt in tangent_ridge_counts.items():
        if not (1 <= cnt <= 2):
            errors.append(f"TANGENT_NOT_SPARSE: {t} active in {cnt} pillars (want 1..2)")

    readme_txt = _read_text(unit_root / "README.md")
    if "We stress-test contemporary systems directly." not in readme_txt:
        errors.append("MISSING_M97_ANCHOR_IN_README")
    if "Hazy Research" not in readme_txt or "Cheng" not in readme_txt:
        errors.append("MISSING_G05_HAZY_ATTRIBUTION_IN_README")

    e4_entries = [e for e in digest.get("essays", []) if e.get("id") == "ESSAY_IV"]
    if len(e4_entries) == 1 and isinstance(gates, list) and len(gates) == 5:
        e4_txt = _read_text(unit_root / e4_entries[0]["path"])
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
            m_tgt = ESSAY_TGT_RE.search(sec_txt)
            m_atl = ESSAY_ATL_RE.search(sec_txt)
            if not m_tgt or not m_atl:
                errors.append(f"ESSAY_IV_MISSING_TARGET_OR_ATLAS_CLAUSE: {gid}")
                continue
            for field, clause_txt in (("falsifies_target_if", m_tgt.group(1)), ("falsifies_atlas_if", m_atl.group(1))):
                p_toks = _extract_num_tokens(str(g.get(field, "")))
                e_toks = _extract_num_tokens(clause_txt)
                if p_toks != e_toks:
                    errors.append(
                        f"ESSAY_IV_PREREG_FIELD_THRESHOLD_DRIFT ({gid}.{field}): prereg={p_toks} vs essay={e_toks}"
                    )

    sums_path = unit_root / "SHA256SUMS.txt"
    if not sums_path.exists():
        errors.append("MISSING_SHA256SUMS: run with --write-sums first")
    else:
        recorded: dict[str, str] = {}
        for line in sums_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            digest_hex, rel = line.split("  ", 1)
            recorded[rel] = digest_hex
        if recorded != current_hashes:
            errors.append("SHA256SUMS_MISMATCH")

    if errors:
        return 1, errors, "VERIFY_RESPONSE: FAIL"

    summary = (
        f"VERIFY_RESPONSE: PASS "
        f"(essays={len(digest['essays'])}, layers={len(digest['layers'])}, "
        f"leaves={len(pillars)}, tangents={len(all_tangents)}, "
        f"tracked_files={len(unit_files)}, sha256sums=OK, leaks=0, style_violations=0)"
    )
    return 0, [], summary


def run_verify_response_cli(unit_root: Path, argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write-sums", action="store_true")
    args = ap.parse_args(argv)
    rc, errors, summary = verify_response_unit(unit_root, write_sums_flag=args.write_sums)
    print(summary)
    for err in errors:
        print(f"  - {err}")
    return rc
