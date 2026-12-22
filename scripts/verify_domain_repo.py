#!/usr/bin/env python3
"""Deterministic hardened verifier for Atlas3DSS/response-platos-key-ecosystem (PK-001..PK-004, NG-REC-01..76)."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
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

REQUIRED_ARXIV_IDS = (
    "2612.12233", "2612.15723", "2612.18595", "2612.22508",
    "2612.01594", "2612.02712", "2612.09098", "2612.08683",
    "2612.11053", "2612.17246", "2612.29034", "2612.06379",
)
REQUIRED_ANCESTORS = (
    "Schönemann", "Gower", "Hotelling", "Cartan",
    "Kruskal", "Hurwitz", "Fisher", "Ville",
)
ANCESTOR_MATRIX_KEYS = frozenset(
    {"Schonemann", "Gower", "Hotelling", "Cartan", "Riemann", "Kruskal", "Hurwitz", "Fisher", "Blackwell", "Ville"}
)
REQUIRED_HOMONYM_DISAMBIGUATIONS = (
    "Robert M. Gower", "Ville Komulainen", "Matena & Raffel",
)
REQUIRED_SILICON_RUNS = ("W10-11C", "W10-11D", "W10-11E", "W10-11F", "W10-11G", "W10-11M")
VALID_UNIT_IDS = ("PK-001", "PK-002", "PK-003", "PK-004")
VALID_UNIT_ID_SET = frozenset(VALID_UNIT_IDS)
M97_QUOTE = "We stress-test contemporary systems directly. We learn from the past. We thank the present. And we break apparent compactness upon surviving foundational theorems."
EXPECTED_16PDF_IDENTITIES = {'arxiv_2612.01594': ('PK-002', 24, 2580920, '692ed88b57b5fbea0eea9d6c9e2d31908f855f0c32877822b740a8e23523cf2c'), 'arxiv_2612.02712': ('PK-002', 59, 9616100, 'e3771b45a35d723c803741fa1a66ac61cf1a1fee24aa46b51de732a62bd51f37'), 'arxiv_2612.06379': ('PK-004', 28, 1290684, '3440d823363e196cdf26cfec5801e3031182db4a0a983afbbedfef53233d8220'), 'arxiv_2612.08683': ('PK-003', 18, 490786, 'ede920cf15c967ff7d5e6ac96d027bc9ffbd3d236c769fc65d16fadcbc903c7e'), 'arxiv_2612.09098': ('PK-003', 40, 1014796, '05fe032a18a8f00f28d7518089de4075bb6260836ecb6f06951f42b0127d1c04'), 'arxiv_2612.11053': ('PK-004', 12, 749750, '9281a9ebf455e41e60db8d6d597ae3c3b84d5edec43a579dbda9d147ed0539db'), 'arxiv_2612.12233': ('PK-002', 17, 319370, 'a0550a3941966e8a5403180c9e11a022b453eff3a2702825948f341d37efe3cf'), 'arxiv_2612.15723': ('PK-002', 23, 863412, 'c145cf16e791d4fb3ff272aee716dcc8162f7ee1fa2edc7ae82cdf92b2deca36'), 'arxiv_2612.17246': ('PK-004', 83, 15584880, 'de43159d128362a370b815d3a01dbcf4f3437efb8413011d766ba9d55bb3668a'), 'arxiv_2612.18595': ('PK-002', 5, 928378, '3a64c70b325adc6023753f1f6093af07ab5fbc482eec5b89223e22b1a3b6e50f'), 'arxiv_2612.22508': ('PK-002', 5, 659330, 'ee4804ce02fe0bf8fdb8f8ec0e78282efc62d734a91d882d638e6a58b9ac15b6'), 'arxiv_2612.29034': ('PK-004', 126, 4703088, 'bb5f3ebdccb97d49d42c46e94328cd6cbcdd1f475ed83d1ea8891d0e5e8af28a'), 'code_vernij_platos_imprint_pdf': ('PK-003', 6, 314162, 'e776bee3f59e4abeb38fd9bfd00bac96ad8dd4479a4fedd97a8fd628482b1722'), 'flagship_platos_key': ('PK-001', 22, 1031417, '2b221c4f5ed39289182657563c720a044e11de382eb2460d269fa73bdd4fb7f8'), 'writeup_ide_weight_edits_pdf': ('PK-003', 60, 3772886, '3c04beedcdf886711056d291ffcca65f427d66a31ca79b3dffa20fc6efd7852e'), 'writeup_reid_symposion_pdf': ('PK-002', 17, 623544, 'c553d7f1eee8b463f986b3f442a823d65a07f79385df5b96fabfaab0851a8e41')}
EXPECTED_16PDF_ANCESTOR_MATRIX = {'arxiv_2612.01594': {'raw': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}, 'true': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}}, 'arxiv_2612.02712': {'raw': {'Schonemann': 0, 'Gower': 1, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 11, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}, 'true': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 11, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}}, 'arxiv_2612.06379': {'raw': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}, 'true': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}}, 'arxiv_2612.08683': {'raw': {'Schonemann': 1, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}, 'true': {'Schonemann': 1, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}}, 'arxiv_2612.09098': {'raw': {'Schonemann': 0, 'Gower': 2, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}, 'true': {'Schonemann': 0, 'Gower': 2, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}}, 'arxiv_2612.11053': {'raw': {'Schonemann': 1, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}, 'true': {'Schonemann': 1, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}}, 'arxiv_2612.12233': {'raw': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 1}, 'true': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}}, 'arxiv_2612.15723': {'raw': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}, 'true': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}}, 'arxiv_2612.17246': {'raw': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 2, 'Blackwell': 0, 'Ville': 0}, 'true': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}}, 'arxiv_2612.18595': {'raw': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}, 'true': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}}, 'arxiv_2612.22508': {'raw': {'Schonemann': 2, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}, 'true': {'Schonemann': 2, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}}, 'arxiv_2612.29034': {'raw': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}, 'true': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}}, 'code_vernij_platos_imprint_pdf': {'raw': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}, 'true': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}}, 'flagship_platos_key': {'raw': {'Schonemann': 3, 'Gower': 1, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}, 'true': {'Schonemann': 3, 'Gower': 1, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}}, 'writeup_ide_weight_edits_pdf': {'raw': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}, 'true': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}}, 'writeup_reid_symposion_pdf': {'raw': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}, 'true': {'Schonemann': 0, 'Gower': 0, 'Hotelling': 0, 'Cartan': 0, 'Riemann': 0, 'Kruskal': 0, 'Hurwitz': 0, 'Fisher': 0, 'Blackwell': 0, 'Ville': 0}}}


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


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def is_valid_nonzero_sha256(val: object) -> bool:
    return isinstance(val, str) and bool(re.fullmatch(r"[0-9a-f]{64}", val)) and val != "0" * 64


def is_nonneg_int(val: object) -> bool:
    return not isinstance(val, bool) and isinstance(val, int) and val >= 0


def tracked_files() -> list[Path]:
    out = []
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(ROOT)
        if rel.parts[0] == ".git" or rel.as_posix() == "SHA256SUMS.txt" or "__pycache__" in rel.parts:
            continue
        out.append(p)
    return out


def write_sums() -> None:
    lines = [f"{sha256_file(p)}  {p.relative_to(ROOT).as_posix()}" for p in tracked_files()]
    (ROOT / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def extract_attn_strip(text: str) -> str:
    m = re.search(r"^## Attention Strip[^\n]*\n(.*?)(?=^---$|^### |^## |\Z)", text, flags=re.MULTILINE | re.DOTALL)
    return m.group(1).strip() if m else ""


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

    errors: list[str] = []

    for pc in ROOT.rglob("__pycache__"):
        errors.append(f"PYCACHE_FOUND: {pc.relative_to(ROOT)}")
    for pdf in ROOT.rglob("*.pdf"):
        errors.append(f"THIRD_PARTY_PDF_REDISTRIBUTED: {pdf.relative_to(ROOT)}")

    lic_path = ROOT / "LICENSE"
    if not lic_path.exists():
        errors.append("MISSING_LICENSE")
    elif "MIT + NO CLAUDE" not in lic_path.read_text(encoding="utf-8"):
        errors.append("INVALID_LICENSE_EXPECTED_MITNC_1_0")

    root_mds = ("README.md", "ACKNOWLEDGEMENTS.md", "M97_ANCESTOR_DERIVATIONS.md", "ECOSYSTEM_G0_INVENTORY.md")
    for req_md in root_mds:
        mp = ROOT / req_md
        if not mp.exists():
            errors.append(f"MISSING_ROOT_MD: {req_md}")
            continue
        mtxt = mp.read_text(encoding="utf-8")
        check_links(mp, mtxt, errors)
        check_gfm_tables(req_md, mtxt, errors)
        if "## What We Cannot Say" not in mtxt or "certifies_zero_unknowns: false" not in mtxt:
            errors.append(f"MISSING_UNCERTAINTY_BOUNDS: {req_md}")

    readme_text = (ROOT / "README.md").read_text(encoding="utf-8")
    m = re.search(r"^## Attention Strip[^\n]*?(\d+)\s+words", readme_text, flags=re.MULTILINE)
    awc = word_count(extract_attn_strip(readme_text))
    if not m:
        errors.append("MISSING_README_ATTN_LABEL")
    elif int(m.group(1)) != awc:
        errors.append(f"README_ATTN_LABEL_MISMATCH: claims {m.group(1)}, actual {awc}")

    # M97 anchor & strict G05 attribution checks
    m97_text = (ROOT / "M97_ANCESTOR_DERIVATIONS.md").read_text(encoding="utf-8")
    for fn, txt in (("README.md", readme_text), ("M97_ANCESTOR_DERIVATIONS.md", m97_text)):
        if M97_QUOTE not in txt:
            errors.append(f"MISSING_M97_ANCHOR: {fn}")
    for author_tok in ("Vivien Cheng", "Jerry Liu", "Stuart H. Sul", "Yasa Baig", "Morris Yau", "Christopher Ré", "Hazy Research"):
        if author_tok not in readme_text:
            errors.append(f"MISSING_G05_FLAGSHIP_AUTHOR_IN_README: {author_tok}")
    for anc in REQUIRED_ANCESTORS:
        if anc not in m97_text:
            errors.append(f"MISSING_ANCESTOR_IN_M97: {anc}")
    for hom in REQUIRED_HOMONYM_DISAMBIGUATIONS:
        if hom not in m97_text:
            errors.append(f"MISSING_HOMONYM_DISAMBIGUATION: {hom}")

    rg = json.loads((ROOT / "REVERSE_GRAPH.json").read_text(encoding="utf-8"))
    inv = json.loads((ROOT / "ECOSYSTEM_G0_INVENTORY.json").read_text(encoding="utf-8"))
    for label, doc in [("REVERSE_GRAPH.json", rg), ("ECOSYSTEM_G0_INVENTORY.json", inv)]:
        if doc.get("certifies_zero_unknowns") is not False:
            errors.append(f"{label} certifies_zero_unknowns must be false")
        wwcs = doc.get("what_we_cannot_say")
        if not isinstance(wwcs, str) or len(wwcs.strip()) < 20:
            errors.append(f"{label} missing non-empty what_we_cannot_say")

    # 1) Frozen 16 PDFs + exact canonical (slug, owner, pages, bytes, sha256) + canonical raw/true ancestor matrix
    pdfs = inv.get("frozen_primary_pdfs", [])
    pdf_sum = inv.get("frozen_primary_pdfs_summary", {})
    inv_pdf_owner: dict[str, str] = {}
    inv_pdf_meta: dict[str, dict] = {}
    recomp_true_docs: dict[str, int] = {}
    if len(pdfs) != 16 or pdf_sum.get("total_pdfs") != 16:
        errors.append(f"EXPECTED_16_FROZEN_PDFS: got {len(pdfs)}")
    else:
        seen_pslugs: set[str] = set()
        tot_p = 0
        for row in pdfs:
            ps = row.get("slug", "")
            if ps in seen_pslugs:
                errors.append(f"DUPLICATE_PDF_SLUG: {ps}")
            seen_pslugs.add(ps)
            owner = row.get("response_id")
            if owner not in VALID_UNIT_ID_SET:
                errors.append(f"UNKNOWN_PDF_UNIT_OWNER: {ps} -> {owner!r}")
            else:
                inv_pdf_owner[ps] = owner
                inv_pdf_meta[ps] = row
            if not is_valid_nonzero_sha256(row.get("sha256")):
                errors.append(f"INVALID_OR_ZERO_PDF_SHA256: {ps}")
            if isinstance(row.get("pages"), bool) or not isinstance(row.get("pages"), int) or row["pages"] < 5:
                errors.append(f"INVALID_PDF_PAGES: {ps} -> {row.get('pages')}")
            else:
                tot_p += row["pages"]
            if isinstance(row.get("bytes"), bool) or not isinstance(row.get("bytes"), int) or row["bytes"] <= 0:
                errors.append(f"INVALID_PDF_BYTES: {ps}")
            want_id = EXPECTED_16PDF_IDENTITIES.get(ps)
            if want_id is None:
                errors.append(f"UNEXPECTED_PDF_SLUG: {ps}")
            elif (owner, row.get("pages"), row.get("bytes"), row.get("sha256")) != tuple(want_id):
                errors.append(f"CANONICAL_PDF_IDENTITY_MISMATCH: {ps}")
            rh = row.get("raw_regex_hits")
            th = row.get("true_pre2009_ancestor_hits")
            if not isinstance(rh, dict) or not isinstance(th, dict) or set(rh.keys()) != ANCESTOR_MATRIX_KEYS or set(th.keys()) != ANCESTOR_MATRIX_KEYS:
                errors.append(f"INVALID_ANCESTOR_HIT_KEYS: {ps}")
            else:
                want_anc = EXPECTED_16PDF_ANCESTOR_MATRIX.get(ps)
                if want_anc and (rh != want_anc["raw"] or th != want_anc["true"]):
                    errors.append(f"CANONICAL_ANCESTOR_MATRIX_MISMATCH: {ps}")
                for ak in ANCESTOR_MATRIX_KEYS:
                    rv, tv = rh[ak], th[ak]
                    if not is_nonneg_int(rv) or not is_nonneg_int(tv) or tv > rv:
                        errors.append(f"INVALID_ANCESTOR_HIT_COUNT: {ps}.{ak} raw={rv!r} true={tv!r}")
                    elif tv > 0:
                        recomp_true_docs[ak] = recomp_true_docs.get(ak, 0) + 1
        if tot_p != 545 or pdf_sum.get("total_pages") != 545:
            errors.append(f"PDF_TOTAL_PAGES_MISMATCH: actual={tot_p}, declared={pdf_sum.get('total_pages')}")
        if pdf_sum.get("true_pre2009_ancestor_doc_counts") != recomp_true_docs or recomp_true_docs.get("Schonemann") != 4:
            errors.append(f"ANCESTOR_DOC_COUNTS_MISMATCH: actual={recomp_true_docs}, declared={pdf_sum.get('true_pre2009_ancestor_doc_counts')}")
        for aid in REQUIRED_ARXIV_IDS:
            if f"arxiv_{aid}" not in seen_pslugs:
                errors.append(f"MISSING_REQUIRED_ARXIV_PDF: {aid}")

    # 2) Probed 116 ecosystem URLs + unique URLs + truncated flag + 8 DEFERRED_BOT_GATE + 0 WAF bypasses
    urls = inv.get("ecosystem_urls", [])
    usum = inv.get("ecosystem_urls_summary", {})
    if len(urls) != 116 or usum.get("total_probed_urls") != 116 or usum.get("waf_bypass_attempts") != 0:
        errors.append(f"ECOSYSTEM_URL_COUNT_OR_BYPASS_FAIL: len={len(urls)}, sum={usum}")
    else:
        st_cnt: dict[str, int] = {}
        seen_urls: set[str] = set()
        trunc_cnt = 0
        for u in urls:
            if "saved_path" in u:
                errors.append(f"PRIVATE_SAVED_PATH_FIELD_PRESENT: {u.get('url')}")
            if not isinstance(u.get("truncated"), bool):
                errors.append(f"MISSING_OR_BAD_TRUNCATED_BOOL: {u.get('url')}")
            elif u["truncated"]:
                trunc_cnt += 1
            uval = u.get("url", "")
            if not isinstance(uval, str) or not uval.strip() or uval in seen_urls:
                errors.append(f"DUPLICATE_OR_BLANK_ECOSYSTEM_URL: {uval!r}")
            seen_urls.add(uval)
            st = str(u.get("g0_status", ""))
            st_cnt[st] = st_cnt.get(st, 0) + 1
        def_tot = st_cnt.get("DEFERRED_BOT_GATE_HTML_CHALLENGE", 0) + st_cnt.get("DEFERRED_BOT_GATE_HTTP_403", 0)
        if def_tot != 8 or usum.get("deferred_bot_gate_total") != 8 or st_cnt != usum.get("status_counts") or usum.get("truncated_probe_count") != trunc_cnt:
            errors.append(f"ECOSYSTEM_URL_STATUS_MISMATCH: actual={st_cnt}, trunc={trunc_cnt}, declared={usum}")

    # 3) Sealed live-silicon cross-references (6 runs, unique files, non-zero sha256, valid cluster_link)
    sruns = inv.get("live_silicon_cross_references", [])
    sids = [x.get("run_id") for x in sruns]
    if tuple(sids) != REQUIRED_SILICON_RUNS:
        errors.append(f"LIVE_SILICON_RUNS_MISMATCH: {sids}")
    seen_sfiles: set[str] = set()
    for sr in sruns:
        if not is_valid_nonzero_sha256(sr.get("sha256")):
            errors.append(f"INVALID_OR_ZERO_SILICON_SHA256: {sr.get('run_id')}")
        sf = sr.get("file", "")
        if not isinstance(sf, str) or not sf.strip() or sf in seen_sfiles:
            errors.append(f"DUPLICATE_OR_BLANK_SILICON_FILE: {sf!r}")
        seen_sfiles.add(sf)
        if sr.get("cluster_link") not in VALID_UNIT_ID_SET:
            errors.append(f"UNKNOWN_SILICON_CLUSTER_LINK: {sr.get('run_id')} -> {sr.get('cluster_link')!r}")

    # 4) Recursive nogood ledger consistency (60 inherited + 16 newly popped = 76)
    baseline = rg.get("recursive_nogoods_baseline", [])
    if len(baseline) != 60 or len(set(baseline)) != 60:
        errors.append(f"EXPECTED_60_INHERITED_BASELINE_NOGOODS: got {len(baseline)}")
    if inv.get("recursive_nogoods_inherited_count") != 60 or inv.get("recursive_nogoods_inherited_slugs") != baseline:
        errors.append("INVENTORY_INHERITED_NOGOODS_MISMATCH")
    new_ngs = inv.get("recursive_nogoods_newly_popped", [])
    ng_ids_by_unit: dict[str, list[str]] = {u: [] for u in VALID_UNIT_IDS}
    if inv.get("recursive_nogoods_newly_popped_count") != 16 or len(new_ngs) != 16:
        errors.append(f"EXPECTED_16_NEW_NOGOODS: got {len(new_ngs)}")
    else:
        want_ids = [f"NG-REC-{i:02d}" for i in range(61, 77)]
        if [x.get("id") for x in new_ngs] != want_ids:
            errors.append("NEW_NOGOOD_IDS_NOT_SEQUENTIAL_61_76")
        for x in new_ngs:
            orig = x.get("origin_response")
            if orig not in VALID_UNIT_ID_SET:
                errors.append(f"UNKNOWN_NOGOOD_ORIGIN_UNIT: {x.get('id')} -> {orig!r}")
            else:
                ng_ids_by_unit[orig].append(x["id"])
            st = x.get("statement", "")
            if not isinstance(st, str) or len(st.strip()) < 20 or "|" in st:
                errors.append(f"BAD_NOGOOD_STATEMENT: {x.get('id')}")

    # 5) Reverse-graph 4 units (PK-001..PK-004) + disjoint PDF ownership + prereg linkage + ATTN caps + inner verifiers
    limits = rg["binding_layer_attn_limits"]
    expected_up = {"L5": "L4", "L4": "L3", "L3": "L2", "L2": "L1", "L1": "L0", "L0": "MAIN_HUB"}
    expected_down = {"L0": "L1", "L1": "L2", "L2": "L3", "L3": "L4", "L4": "L5"}

    responses = rg.get("responses", [])
    if len(responses) != 4:
        errors.append(f"EXPECTED_4_ECOSYSTEM_UNITS: got {len(responses)}")

    running_ng: set[str] = set(baseline)
    seen_rids: set[str] = set()
    seen_slugs: set[str] = set()
    all_popped_order: list[str] = []
    covered_pdfs: set[str] = set()

    for resp in responses:
        rid = resp.get("response_id")
        slug = resp.get("slug")
        root_rel = resp.get("root_path", "")
        if rid not in VALID_UNIT_ID_SET:
            errors.append(f"UNKNOWN_RESPONSE_ID: {rid!r}")
        if rid in seen_rids:
            errors.append(f"DUPLICATE_RESPONSE_ID: {rid}")
        seen_rids.add(str(rid))
        if slug in seen_slugs:
            errors.append(f"DUPLICATE_RESPONSE_SLUG: {slug}")
        seen_slugs.add(str(slug))

        pslugs = resp.get("pdf_slugs", [])
        if not isinstance(pslugs, list) or len(pslugs) < 1:
            errors.append(f"{rid} EMPTY_PDF_SLUGS")
        else:
            for ps in pslugs:
                if ps in covered_pdfs:
                    errors.append(f"CROSS_UNIT_PDF_OVERLAP: {ps} in {rid}")
                covered_pdfs.add(ps)
                if inv_pdf_owner.get(ps) != rid:
                    errors.append(f"PDF_OWNER_MISMATCH: {ps} inventory={inv_pdf_owner.get(ps)} vs reverse_graph={rid}")

        inherited = resp.get("recursive_nogoods_inherited", [])
        popped = resp.get("new_nogoods_popped", [])
        if len(set(inherited)) != len(inherited) or set(inherited) != running_ng:
            errors.append(f"{rid} broken monotonic inheritance")
        if len(popped) != 4 or len(set(popped)) != 4 or set(popped) & running_ng:
            errors.append(f"{rid} invalid new_nogoods_popped: {popped}")
        running_ng |= set(popped)
        all_popped_order.extend(popped)

        prefix = root_rel.rstrip("/") + "/"
        for key in ("ridge_hole_mask", "preregistration"):
            rp = resp.get(key, "")
            if not isinstance(rp, str) or not rp.startswith(prefix) or not (ROOT / rp).exists():
                errors.append(f"{rid} PATH_CONFINEMENT_OR_MISSING ({key}): {rp}")

        # Cross-check unit PREREG new_nogoods, inherited_nogood_range & exact PDF slug/sha/bytes/pages against hub inventory
        pr_path = ROOT / resp.get("preregistration", "")
        if pr_path.is_file():
            pr_doc = json.loads(pr_path.read_text(encoding="utf-8"))
            if pr_doc.get("response_id") != rid:
                errors.append(f"{rid} PREREG_UNIT_ID_MISMATCH: {pr_doc.get('response_id')}")
            if rid in ng_ids_by_unit and pr_doc.get("new_nogoods") != ng_ids_by_unit[rid]:
                errors.append(f"{rid} PREREG_NEW_NOGOODS_MISMATCH: {pr_doc.get('new_nogoods')} vs {ng_ids_by_unit[rid]}")
            expected_range = f"NG-REC-01..{len(inherited):02d}"
            if pr_doc.get("inherited_nogood_range") != expected_range:
                errors.append(f"{rid} PREREG_INHERITED_RANGE_MISMATCH: {pr_doc.get('inherited_nogood_range')} vs {expected_range}")
            tw_doc = pr_doc.get("target_work", {})
            if len(pslugs) > 1:
                cpdfs = tw_doc.get("cluster_pdfs")
                if not isinstance(cpdfs, list) or len(cpdfs) != len(pslugs):
                    errors.append(f"{rid} PREREG_CLUSTER_PDFS_MISSING_OR_COUNT_MISMATCH")
                else:
                    cp_slugs = [cp.get("slug") for cp in cpdfs]
                    if set(cp_slugs) != set(pslugs) or len(cp_slugs) != len(set(cp_slugs)):
                        errors.append(f"{rid} PREREG_CLUSTER_PDF_SLUGS_MISMATCH: {cp_slugs} vs {pslugs}")
                    for cp in cpdfs:
                        csl = cp.get("slug", "")
                        im = inv_pdf_meta.get(csl)
                        if not im or (cp.get("sha256"), cp.get("bytes"), cp.get("pages")) != (im.get("sha256"), im.get("bytes"), im.get("pages")):
                            errors.append(f"{rid} PREREG_CLUSTER_PDF_META_MISMATCH: {csl}")
            elif len(pslugs) == 1:
                im = inv_pdf_meta.get(pslugs[0])
                if not im or (tw_doc.get("pdf_sha256"), tw_doc.get("pdf_bytes"), tw_doc.get("pdf_pages")) != (im.get("sha256"), im.get("bytes"), im.get("pages")):
                    errors.append(f"{rid} PREREG_LEAD_PDF_META_MISMATCH: {pslugs[0]}")

        slider = resp["reverse_slider"]
        seen_paths: set[str] = set()
        for lvl, want_up in expected_up.items():
            node = slider.get(lvl)
            if not node:
                errors.append(f"{rid} missing slider layer {lvl}")
                continue
            if node.get("slide_up") != want_up:
                errors.append(f"{rid} {lvl}.slide_up={node.get('slide_up')} != {want_up}")
            if lvl in expected_down and node.get("slide_down") != expected_down[lvl]:
                errors.append(f"{rid} {lvl}.slide_down={node.get('slide_down')} != {expected_down[lvl]}")
            if lvl == "L5" and node.get("jump_top") != "L0":
                errors.append(f"{rid} L5.jump_top={node.get('jump_top')} != L0")
            rel_p = node.get("path", "")
            if not isinstance(rel_p, str) or not rel_p.startswith(prefix):
                errors.append(f"{rid} OUTSIDE_SLIDER_PATH: {lvl} -> {rel_p}")
            if rel_p in seen_paths:
                errors.append(f"{rid} DUPLICATE_SLIDER_PATH: {lvl} -> {rel_p}")
            seen_paths.add(rel_p)
            fp = ROOT / rel_p
            if not fp.name.startswith(f"{lvl}_") or not fp.exists():
                errors.append(f"{rid} MISSING_OR_MISNAMED_LAYER: {rel_p}")
                continue
            wc = word_count(fp.read_text(encoding="utf-8"))
            cap = limits[lvl]["max_words"]
            if wc > cap:
                errors.append(f"ATTN_LIMIT_EXCEEDED: {rel_p} has {wc} > {cap} words")

        inner_v = ROOT / root_rel / "scripts" / "verify_response.py"
        if not inner_v.exists():
            errors.append(f"MISSING_INNER_VERIFIER ({rid})")
        else:
            cmd = [sys.executable, "-B", "-W", "error", str(inner_v)]
            if args.write_sums:
                cmd.append("--write-sums")
            res = subprocess.run(cmd, capture_output=True, text=True)
            if res.returncode != 0:
                errors.append(f"INNER_VERIFY_FAIL ({rid}): {res.stdout}\n{res.stderr}")

    if seen_rids != VALID_UNIT_ID_SET:
        errors.append(f"UNIT_SET_MISMATCH: {sorted(seen_rids)}")
    if len(running_ng) != 76:
        errors.append(f"EXPECTED_76_TOTAL_NOGOODS: got {len(running_ng)}")
    if [x.get("slug") for x in new_ngs] != all_popped_order:
        errors.append("NEW_NOGOOD_SLUGS_DO_NOT_MATCH_RESPONSES")
    if covered_pdfs != set(inv_pdf_owner.keys()) or len(covered_pdfs) != 16:
        errors.append(f"PDF_COVERAGE_MISMATCH: got {len(covered_pdfs)}/16")

    if args.write_sums:
        write_sums()

    for p in tracked_files():
        rel = p.relative_to(ROOT).as_posix()
        txt = p.read_text(encoding="utf-8")
        for hit in scan_forbidden_leaks(txt):
            errors.append(f"FORBIDDEN_LEAK ({hit}) in {rel}")
        if p.suffix in (".md", ".json"):
            if re.search(r"Atlas(?:'s|’s)?\s+Plato(?:'s|’s)?\s+Key|our\s+Plato(?:'s|’s)?\s+Key", txt, flags=re.IGNORECASE):
                errors.append(f"G05_MISATTRIBUTION_VIOLATION in {rel}")
        if not rel.endswith("scripts/verify_domain_repo.py") and not rel.endswith("scripts/verify_response.py"):
            for pat in FORBIDDEN_STYLE_PATTERNS:
                if re.search(pat, txt, flags=re.IGNORECASE):
                    errors.append(f"FORBIDDEN_STYLE ({pat}) in {rel}")

    sums_path = ROOT / "SHA256SUMS.txt"
    if not sums_path.exists():
        errors.append("MISSING_SHA256SUMS")
    else:
        rec = {}
        for line in sums_path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                h, rel = line.split("  ", 1)
                rec[rel] = h
        cur = {p.relative_to(ROOT).as_posix(): sha256_file(p) for p in tracked_files()}
        if rec != cur:
            errors.append("SHA256SUMS_MISMATCH")

    if errors:
        print("VERIFY_DOMAIN_REPO: FAIL")
        for e in errors:
            print("  -", e)
        return 1

    print(
        f"VERIFY_DOMAIN_REPO: PASS "
        f"(units={len(responses)}, pdfs=16, pages=545, urls=116, deferred_bot_gate=8, "
        f"silicon_runs=6, nogoods={len(running_ng)}, tracked_files={len(tracked_files())}, "
        f"reverse_graph_attn=OK, m97=OK, g05=OK, sha256sums=OK, leaks=0)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
