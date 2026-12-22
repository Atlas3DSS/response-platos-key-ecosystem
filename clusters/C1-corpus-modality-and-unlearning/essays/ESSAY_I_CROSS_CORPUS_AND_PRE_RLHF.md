# Essay I: Cross-Corpus Disjointness, Pre-RLHF Quarantine & Screening Bias (`PK-002`)

**Mirrors:** Fung & Omidvar (`2612.12233`) & Conor Reid (*Symposion*) · **Links:** [L0](../layers/L0_elevator.md) · [L5 Proofs](../layers/L5_primary_proofs.md)

## Attention Strip (93 words)

Fung and Omidvar (arXiv:2612.12233) and Conor Reid (Symposion) attack the sharpest confound in shared-representation claims: shared English pretraining corpora and shared RLHF recipes. Fung and Omidvar demonstrate 37.9% EN-to-KO and 34.6% KO-to-EN transfer at just 1.84% passage overlap, while Reid trains pre-RLHF ~1B models on time-quarantined Ancient Greek, Classical Chinese, and Latin-Italian corpora. Both challenge Atlas's shared-corpus English benchmarks directly. Yet auditing both PDFs exposes conditional screening (5.7%-6.6% survival), -16.0 to -17.8 pp cross-script penalties, Kanana-Apertus sign flips, and Reid's single Qwen3 architecture.

---

## 1. Genuine Advances That Strike Atlas Hard

We warmly credit **Fung & Omidvar (`2612.12233`)** and **Conor Reid (*Symposion*)** for addressing a blind spot shared by both Stanford Hazy Research's flagship benchmark (`PK-001`) and Atlas's own public repositories (`local-tangent-procrustes-hub`, `quotient-manifold-bridges`): when two English LLMs train on overlapping internet scrapes and similar post-training pipelines, linear transfer could simply reflect shared corpus statistics rather than convergent world geometry.

- **Fung & Omidvar (`2612.12233`, `17` pp.):** Align `HPLT-EN` / `GPT-Neo` / `Phi-2` with `HPLT-KO` at `1.84%` passage overlap and `0.014%` Hangul in the English corpus, achieving `37.9%` EN→KO and `34.6%` KO→EN versus `4.7%`/`2.9%` chance.
- **Reid (*Symposion*, `17` pp.):** Trains pre-RLHF `~1B` `Qwen3ForCausalLM` models strictly on time-quarantined Ancient Greek (`<= 610 CE`), Classical Chinese (`<= 1279 CE`), and Latin/Italian (`<= 1450 CE`), finding literary genres `2x` more linearly coherent than virtues (`p = .0041`) and `79`-anchor closed-form swaps beating mean erasure.

Neither Atlas's `141/144` author hub nor `W10-11M` includes a `1.84%`-overlap cross-script quarantine or pre-RLHF historical corpus control (`U1`).

## 2. Four Structural Boundaries Inside Cross-Corpus Transfer (`NG-REC-65`)

1. **Severe Joint-Recall Screening (`5.7%–6.6%`):** Fung & Omidvar's `37.9%`/`34.6%` figures evaluate only the `5.7%–6.6%` of candidate facts jointly recalled by both models—measuring a heavily conditioned high-frequency subset, not unscreened cross-lingual knowledge.
2. **Large Cross-Script Deficit & Single Target Model:** EN↔KO transfer still sits **`-16.0 pp`** (`HPLT`) and **`-17.8 pp`** (`Phi-2`) below EN↔EN transfer, depends on a single Korean model (`HPLT-KO`), and suffers **Kanana–Apertus sign flips** across map and split choices.
3. **Shared Architecture & Ablation Fragility in *Symposion*:** All three historical models share the identical `Qwen3ForCausalLM` architecture (entangling architectural inductive bias with corpus convergence), and halving Zhaohun `<si>` starves downstream reasoning (`-0.154`), paralleling Atlas `Wall 5` subspace interference.
4. **Ancestral Omission (`M97`):** Neither PDF cites Schönemann (1966), Hotelling (1936), Kruskal (1964), Fisher (1922), or Ville (1939) (the single `Ville` hit in `2612.12233` is coauthor `Ville Komulainen`!).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Unscreened cross-script and multi-architecture pre-RLHF transfer remain unmeasured until `U1` executes.
