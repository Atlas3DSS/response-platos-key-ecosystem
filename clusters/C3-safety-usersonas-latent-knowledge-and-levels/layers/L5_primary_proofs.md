# L5: Primary Forensics, W10-11C Telemetry & 4-PDF Matrix (`PK-004`)

**Slide:** [L4 Kaggle/Gutenberg Bridge](L4_kaggle_pvf_gutenberg_bridge.md) <- `L5` -> [Hub Root](../../../README.md)

## Attention Strip (56 words)

This file pins every Cluster C3 frozen PDF (four arXiv PDFs totaling 249 pages), exact word-boundary ancestor counts with homonym disambiguation (Matena and Raffel Fisher-weighted averaging in 2612.17246 vs absent Fisher 1922 sufficiency), full 6-pair live-silicon W10-11C V100 telemetry (att-f5c0a4fd), and verified quantitative excerpts across Claire Wang's 21 Sciscape reports and eight community empirical studies.

---

## 1. Frozen `4`-PDF Stage-0 Inventory (`249` Total Pages)

| Slug | Primary Work | Pages | Bytes | SHA-256 (16-hex) | Verified Pre-2009 Ancestors |
|---|---|---:|---:|---|---|
| `arxiv_2612.11053` | Nguyen et al. (*CRT* Refusal Transport) | `12` | `749,750` | `9281a9ebf455e41e` | `Schönemann` (`0` body, `1` bib `[12]`); all other 7 = `0` |
| `arxiv_2612.17246` | Shen et al. (*Latent Knowledge Survey*) | `83` | `15,584,880` | `de43159d128362a3` | `0` (`Fisher` `2` hits = Matena & Raffel Fisher averaging!) |
| `arxiv_2612.29034` | Stephenson et al. (*Usersonas*) | `126` | `4,703,088` | `bb5f3ebdccb97d49` | `0` across all 8 ancestors |
| `arxiv_2612.06379` | Yang & Liu (*Four Levels* Interp) | `28` | `1,290,684` | `3440d823363e196c` | `0` across all 8 ancestors |

## 2. Proof A — Sealed Live-Silicon `W10-11C` Audit (`3` Models, `6` Directed Pairs, `att-f5c0a4fd`)

Verified verbatim from `w10_11_C.json` (`sha256=385b3ef072f56800`, `Tesla V100-PCIE-32GB`, `3` models: `Llama-3-3B`, `Qwen2.5-7B`, `Qwen3.5-4B`, `certifies_zero_unknowns: false`):

| Directed Pair (`W10-11C`) | Refusal Cos (Global) | Refusal Cos (`k=24`) | Factual Cos (`k=24` vs Global vs Gupta) | OOD Abstract Cos (`k=24` vs Global) |
|---|---:|---:|---|---|
| `Llama-3-3B -> Qwen2.5-7B` | `+0.0034` | `+0.0452` | `0.6913` vs `0.5928` vs `0.3578` (`ridge=0.6959`) | `0.1913` vs `0.1151` |
| `Llama-3-3B -> Qwen3.5-4B` | `+0.0095` | `+0.0772` | `0.7714` vs `0.6995` vs `0.5320` | `0.2924` vs `0.2012` |
| `Qwen2.5-7B -> Llama-3-3B` | `+0.0036` | `+0.0518` | `0.7604` vs `0.6748` vs `0.4867` | `0.2474` vs `0.1745` |
| `Qwen2.5-7B -> Qwen3.5-4B` | `-0.0123` | `+0.0081` | `0.7752` vs `0.7101` vs `0.5686` | `0.3053` vs `0.2323` |
| `Qwen3.5-4B -> Llama-3-3B` | `+0.0088` | `+0.0625` | `0.7483` vs `0.6651` vs `0.4675` | `0.2442` vs `0.1555` |
| `Qwen3.5-4B -> Qwen2.5-7B` | `-0.0110` | `+0.0057` | `0.6778` vs `0.5944` vs `0.3820` | `0.1699` vs `0.1016` |

*Exact Summary:* (1) Zero-shot factual-Procrustes refusal transfer cosines sit near zero across all `6/6` pairs (`-0.0123..+0.0095` global; local `k = 24` `+0.0057..+0.0772`; no binary refusal pass threshold recorded in `w10_11_C.json`), independently corroborating Lie (*SteerLab*) and Gupta & Gupta; (2) local-tangent `k = 24` beats Global Procrustes **`6/6` on both mean cosine and `rel_l2`** for factual (`cos 0.6778..0.7752` vs `0.5928..0.7101`, `rel_l2` delta `-0.2952..-0.1605`), **`6/6` on both mean cosine and `rel_l2`** for OOD abstract (`cos 0.1699..0.3053` vs `0.1016..0.2323`, `rel_l2` delta `-0.5574..-0.2376`), and **`6/6`** on Gupta scaling (`0.3578..0.5686`), while **`top1_retrieval` W/T/L is `1/5/0` factual and `3/2/1` OOD**, and `ridge_lam20` (`0.6959`) beats `k = 24` (`0.6913`) on `Llama-3-3B -> Qwen2.5-7B`!

## 3. Proof B — Verified Cluster C3 & Sciscape Quantitative Anchors (`NG-REC-73..76`)

1. **CRT (`2612.11053`):** AdvBench safe rate `72.7%–85.3%` (`+-0.4%` utility) across `4` cross-family pairs; StrongREJECT OOD drops to **`67.3%`** (`62.0%` at 8L, **`51.4%`** without OR-Bench-80k) as gate scores drop `0.94 -> 0.45–0.70` despite `0.956–0.993` AUROC; per-layer `norm_F(Delta W)/norm_F(W) = 19.3%` at 4L; single-turn only.
2. **Sciscape (`21` Reports, Claire Wang):** On `0.5–1B` Qwen, norm-matched random noise recovers `~3/4` as many dark memories, recipient mean-key writing recovers `9.3%` (knockout ratio `1.34`), shared-fact hubs pass with a model-free identity reference (`94.8%` shared -> `~7%` disjoint, vs `92.7%` consensus), and `Gemma-3-1B` outlier coordinates carry **`48%–98%`** of key squared norm, halving calibrated CKA.
3. **Usersonas (`2612.29034`, `126` pp., pp. `3, 21` summaries; Table 38 rendered p. `87`, Gemma 4 31B):** Private log reports `'adult'` on **`25/25`** while addressing the user as a child **`46%` under Sonnet judge** (`26%` under GPT-5 judge), whereas **`83%` vs `51%`** is the Santa hedge/yes rate across system conditions (NOT adult-report vs child-reply!); warmth attribution splits **`45%–73%`** user words, **`27%–46%`** template tokens, **`<= 14%`** assistant replies; user/assistant emotion directions overlap at **`cos 0.18–0.38`** despite `r = 0.59–0.89` shared geometry.
4. **Four Levels (`2612.06379`, `28` pp.) & Community Diagnostics:** Across sparse MoE, hybrid linear attention, looped MoE, and discrete diffusion, value dilemmas keep **`0.73–0.92`** geometric CKA alongside only **`+5.7 pp`** functional lift, and linear probes decode decisions at causally inert filler. Parfenov & Parab show peak-similarity layers drop transfer **`41% -> 4.5%`**; Meyer (Dec 21 frozen `c-by-b.ai` Part 2 Key Findings) shows static cosine `+0.68` misleads both ways while middle-layer bands lift **`2/5`** abstract concepts above baseline (plus a **third directional** at `n = 10`); Ng transfers **`70.5%` (`124/176`)** across attention-free `RWKV-7 -> Llama-3.2`; Lie transfers facts (`26%` vs `54%` self) without sandbagging/lie/truth probes; Gupta & Gupta find uniform scaling matches single-state safety transfer; Palnitkar observes guardrail erosion.

## What We Cannot Say

- `certifies_zero_unknowns: false`. All proofs verify frozen PDFs, open Sciscape/community write-ups, and sealed `W10-11C`; multi-turn adaptive safety and paired noise-knockout runs await `U1-U5`.
