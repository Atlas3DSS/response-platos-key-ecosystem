# L5: Primary Forensics, W10-11E/F/G Telemetry & 4-PDF Matrix (`PK-003`)

**Slide:** [L4 Kaggle/Gutenberg Bridge](L4_kaggle_pvf_gutenberg_bridge.md) <- `L5` -> [Hub Root](../../../README.md)

## Attention Strip (64 words)

This file pins every Cluster C2 frozen PDF (four PDFs totaling 124 pages), exact word-boundary ancestor verification, algebraic proofs of Gower gauge superposition and Wang's identity-hub reduction, and exact recomputed numbers from our sealed live-silicon V100 JSONs W10-11E (KV RoPE+GQA 1024 to 512), W10-11F (4-model GPA and 3-cycle holonomy), and W10-11G (4-model 3.000 bpw WHT64+8-gon PTQ and 25% FFN-skip knees, att-f5c0a4fd).

---

## 1. Frozen `4`-PDF Stage-0 Inventory (`124` Total Pages)

| Slug | Primary Work | Pages | Bytes | SHA-256 (16-hex) | Verified Pre-2009 Ancestors |
|---|---|---:|---:|---|---|
| `arxiv_2612.09098` | Greenhalgh et al. (*TransLatent* 20-Model GPA) | `40` | `1,014,796` | `05fe032a18a8f00f` | `Gower` (`1` body + `1` bib); all other 7 = `0` |
| `arxiv_2612.08683` | Bandyopadhyay (*Universal Neuralese* KV) | `18` | `490,786` | `ede920cf15c967ff` | `Schönemann` (`1` body p. `2` `[34]` + `1` bib p. `17` `[34]`, spacing diaeresis `Sch¨onemann`); other 7 = `0` |
| `code_vernij_platos_imprint_pdf` | Vernij (*Plato's Imprint* Woodbury Edits) | `6` | `314,162` | `e776bee3f59e4abe` | `0` across all 8 ancestors |
| `writeup_ide_weight_edits_pdf` | Ide et al. (*Weight Edits / Next-Token Diffs*) | `60` | `3,772,886` | `3c04beedcdf88671` | `0` across all 8 ancestors |

## 2. Proof A — Gower (1975) Gauge Superposition & Identity-Hub Confound (`NG-REC-69`)

1. **Exact Orthogonal Gauge Freedom:** In GPA (`Gower 1975`), minimizing `sum_{i<j} norm_F(X_i R_i - X_j R_j)^2` over `R_i in O(d)` is strictly invariant under simultaneous right-multiplication `R_i -> R_i Q` for any `Q in O(d)` (with `E[Q_{ii}] = 0` under Haar-random `Q`). Thus `478/507` SAE features aligning across the `6` core models (`15` pairs, `r >= 0.7`, pp. `1–2`) while matched neurons yield **median** write-direction cosine **`0.06`** across identical-architecture seeds (`2612.09098` p. `9`) reflects subspace-level gauge equivalence rather than canonical neuron alignment.
2. **Identity-Reference Cross-Covariance Reduction (Wang Sciscape):** On shared facts, projecting `X` and `Y` onto a model-free identity frame `I` preserves cross-covariance `(X^T I)(I^T Y) = X^T Y`; empirically Wang's model-free identity hub retains `94.8%` on shared facts and collapses to `~7%` on disjoint facts (vs `92.7%` true consensus). Ulukaya's `54`-run benchmark independently confirms calibration-distribution sensitivity (`89%` SciFact nDCG@10 on `900` own-index docs vs `48%` on `4,500` OOD news, plus `100`-doc SVD conditioning collapse).

## 3. Proof B — Sealed Live-Silicon `W10-11E` (KV RoPE+GQA `1024 -> 512`, `att-f5c0a4fd`)

Verified verbatim from `w10_11_E.json` (`sha256=1f56d70cacea0f02`, `Tesla V100-PCIE-32GB`, `32.34 s`, `donor_kv_dim = 1,024`, `recip_kv_dim = 512`, `certifies_zero_unknowns: false`):

| Condition (`W10-11E`) | Method | `top1_retrieval` | `mean_cos` | `rel_l2` |
|---|---|---:|---:|---:|
| `same_pos_K` | Global Procrustes | `0.1667` | `0.6204` | `1.0576` |
| `same_pos_K` | Local Tangent `k=20` | `0.1667` | **`0.6943`** | **`0.8351`** |
| `rope_shifted_K` | Global Procrustes | `0.1667` | `0.5218` | `1.2315` |
| `rope_shifted_K` | Local Tangent `k=20` | `0.0833` | **`0.6751`** | **`0.8540`** |
| `same_pos_V` | Global Procrustes | `0.1667` | `0.4209` | `1.2065` |
| `same_pos_V` | Local Tangent `k=20` | `0.1667` | **`0.5384`** | **`0.9683`** |
| `rope_shifted_V` | Global Procrustes | `0.0833` | `0.4240` | `1.2100` |
| `rope_shifted_V` | Local Tangent `k=20` | `0.0000` | **`0.5520`** | **`0.9582`** |

*Honest `S=0` Reading:* Global Procrustes breaks (`rel_l2 > 1.05`, hitting `1.2315` under RoPE shift), and local `k = 20` cuts `rel_l2` by `21%–31%` and lifts cosine `+0.074..+0.153`, YET `top1_retrieval` on RoPE-shifted `K`/`V` remains low (`0.0833`/`0.0000`), confirming that `rel_l2`/cosine rescue alone does not guarantee exact key-value retrieval (`NG-REC-70`).

## 4. Proof C — Sealed Live-Silicon `W10-11F` (4-Model GPA) & `W10-11G` (`3.000 bpw` PTQ Knees)

1. **`W10-11F` (`w10_11_F.json`, `sha256=8fe389b69d0ff022`, `k = 32`, `31.43 s`):** Across all `4` model triples (`Qwen3.5-0.8B`, `DeepHermes-3-Llama-3-3B-Preview`, `Qwen3.5-4B`, `Qwen2.5-7B-Instruct`), normalized 3-cycle holonomy spans **`H_3 = 0.0700..0.0855`**, in-domain 2-hop chains match direct cosine (`0.7531..0.8560` vs `0.7541..0.8582`), and 4-model GPA hits **`0.7563`** held-out factual cosine—yet drops sharply to **`0.5726`** on OOD abstract (`6.25%` chance top-1 on `3/4` cycles!).
2. **`W10-11G` (`w10_11_G.json`, `sha256=6e2a21868b414218`, `Tesla V100-PCIE-32GB`, `82.73 s`, peak VRAM `[00]` unlogged in sealed JSON, `3.000 bpw` WHT64+8-gon PTQ + 25% FFN-skip knees; `128 B` codebook + per-group scales):**
   - `Qwen3.5-4B` (`32L`, `<= 4B` compliant): FP16 PPL `33.54` -> PTQ `45.46` (`KL = 0.2187`); 25% FFN-skip `delta_nll`: early **`+5.0296`**, mid **`+0.6006`** (`8.37x` safer!), late `+4.2414`.
   - `Qwen3.5-0.8B` (`24L`, `<= 4B` compliant): FP16 `50.90` -> PTQ `77.56` (`KL = 0.3432`); skips early `+2.2998`, mid `+0.8860`, late `+5.2309`.
   - `Qwen2.5-7B-Instruct` (`28L`) — **[ARCHIVED / PRE-4B-CAP HISTORICAL LOG ONLY — exceeds current `<= 4B` active-intervention ceiling; retained read-only for archival provenance with NO `Toggle-OFF = 0.0` verification claim; active Atlas weight/activation interventions are strictly scoped to `<= 4B` models with `> 4B` models kept frozen/read-only]**: FP16 `33.62` -> PTQ `49.29` (`KL = 0.4597`); skips early `+9.0586`, mid `+1.5106`, late `+5.6373`.
   - `DeepHermes-3-Llama-3-3B-Preview` (`28L`, `<= 4B` compliant): FP16 **`48.77`** -> PTQ **`266.06`** (**`KL = 1.6602`**, `7.59x` worse than `Qwen3.5-4B`!); skips early `+7.1040`, mid `+3.8568`, late `+3.2478`.

## What We Cannot Say

- `certifies_zero_unknowns: false`. `W10-11E/F/G` verify V100 cosine, `rel_l2`, holonomy, and PTQ/skip knees; live end-to-end decoding comparisons at equal serialized bytes (including bases) await `U2` and `U4`.
