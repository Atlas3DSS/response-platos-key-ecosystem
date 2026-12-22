# L5: Primary Forensic Proofs, W10-11D Telemetry & 7-PDF Matrix (`PK-002`)

**Slide:** [L4 Kaggle/Gutenberg Bridge](L4_kaggle_pvf_gutenberg_bridge.md) <- `L5` -> [Hub Root](../../../README.md)

## Attention Strip (57 words)

This file pins every Cluster C1 PDF identity (seven frozen PDFs totaling 150 pages), exact word-boundary ancestor counts with homonym disambiguation (Robert M. Gower and Ville Komulainen), exact small-sample sign-test and Ville e-process derivations, and the sealed live-silicon W10-11D V100 falsification JSON (att-f5c0a4fd) comparing Schindler synthetic transfer and Catalan PK-Audit on Qwen3.5-0.8B to frozen DeepHermes-3-Llama-3-3B-Preview.

---

## 1. Frozen `7`-PDF Stage-0 Inventory (`150` Total Pages)

| Slug | Primary Work | Pages | Bytes | SHA-256 (16-hex) | Verified Pre-2009 Ancestors |
|---|---|---:|---:|---|---|
| `arxiv_2612.12233` | Fung & Omidvar (EN↔KO Cross-Corpus) | `17` | `319,370` | `a0550a3941966e8a` | `0` (`Ville` hit = coauthor `Ville Komulainen`) |
| `arxiv_2612.15723` | Schindler (Verdict-Only Synthetic LoRA) | `23` | `863,412` | `c145cf16e791d4fb` | `0` |
| `arxiv_2612.18595` | Catalan (*PK-Audit* Unlearning) | `5` | `928,378` | `3a64c70b325adc60` | `0` |
| `arxiv_2612.22508` | Catalan (*Borrowing Eyes* VLM->LLM) | `5` | `659,330` | `ee4804ce02fe0bf8` | `Schönemann` (`1` body + `1` bib) |
| `arxiv_2612.01594` | Chen & Li (Frozen Speech Bridge) | `24` | `2,580,920` | `692ed88b57b5fbea` | `0` |
| `arxiv_2612.02712` | Sun & Maier (Language-Native `SO(d)` / BW) | `59` | `9,616,100` | `e3771b45a35d723c` | `Riemann(ian)` `11` (`Gower` = `Robert M. Gower`) |
| `writeup_reid_symposion_pdf` | Conor Reid (*Symposion* Pre-RLHF) | `17` | `623,544` | `c553d7f1eee8b463` | `0` |

## 2. Proof A — Sealed Live-Silicon `W10-11D` Audit (`Tesla V100-PCIE-32GB`, `att-f5c0a4fd`)

Verified verbatim from `w10_11_D.json` (`sha256=87b51dca131e665e`, `121.99 s`, donor `Qwen3.5-0.8B` -> frozen recipient `NousResearch/DeepHermes-3-Llama-3-3B-Preview`, `certifies_zero_unknowns: false`):
- **Shallow-Unlearning Directional Invariance (`PK-Audit` Context, Honest `S=0` Caveat):** After the shallow unlearning step on the donor, `donor_mid_layer_shift_rel_l2 = 1.4587` while **`pk_audit_mid_layer_retention_cos_after_shallow_unlearn = 1.0000`**; crucially, however, **`donor_after_shallow_unlearn_nll` remained `0.0`** (equal to `donor_taught_novel_nll = 0.0`), so `W10-11D` does **not** demonstrate successful behavioral forgetting on the donor—only mid-layer directional invariance under the applied shallow update.
- **Schindler (`2612.15723`) Cross-Family Extension Shuffled-Null Falsification** (note: `2612.15723`'s own tests stay within `Qwen3.5`, whereas `W10-11D` tests a cross-family extension `Qwen3.5-0.8B -> Llama-3-3B`):
  - `frozen_recipient_novel_nll_baseline` = **`5.5416`**
  - `frozen_recipient_novel_nll_pre_teach_patch` = **`6.6249`**
  - `frozen_recipient_novel_nll_taught_patch` = **`6.2523`**
  - `frozen_recipient_novel_nll_shuffled_null` = **`6.2120`**
  - `schindler_delta_taught_vs_pre` = **`-0.3726`** (apparent improvement if shuffled null is omitted!)
  - `schindler_delta_taught_vs_shuffled` = **`+0.0403`** (**worse** than shuffled null, and `+0.7107` worse than unpatched recipient `5.5416`!).

## 3. Proof B — Exact Sign-Test & Screening Bounds (`2612.12233`, `2612.22508`, `NG-REC-65`, `NG-REC-66`)

1. **Borrowing Eyes Visual Shift (`2612.22508` p. `3`, `N = 59`):** Only marginal accuracies are reported (`23/59 = 38.9831%` vs `25/59 = 42.3729%`). Let `n_+` be items gained and `n_-` lost (`n_+ - n_- = 2`). Minimizing `n_+ + n_-` gives `n_+ = 2, n_- = 0`, where exact two-sided paired sign-test is `p = 2 * (1/2)^2 = 0.5000`; every `n_- >= 1` yields strictly larger `p`, proving exact **`p >= 0.5000`**. Thus the `+3.4 pp` visual shift gain is statistically unconfirmed. Moreover, `Llama-3.1-8B-Inst` (`30.5% = 18/59`) layer selection was swept on the test set, and `Qwen3-8B` collapses to `1.7%` (`1/59`, `cos = 0.33` vs `81.4%` self-swap).
2. **Cross-Corpus Selection Bias (`2612.12233`):** Only `5.7%–6.6%` of candidate facts survive joint recall across EN and KO models; EN↔KO transfer (`37.9%` / `34.6%`) sits `-16.0 pp` (HPLT) and `-17.8 pp` (Phi-2) below EN↔EN, relies on a single Korean model (`HPLT-KO`), and flips sign on Kanana–Apertus across map/split choices.

## 4. Proof C — Exact `retain90` Donor-Bleed Ville E-Process (`2612.18595`, `NG-REC-67`)

On TOFU's `50` memory-dependent items, `retain90` (a twin model trained WITHOUT the forget set) jumps from `0%` (`0/50`) to **`14.0%` (`7/50`)** under donor patching (while `RWKU-GA/NPO` bleeds `~13%` wrong-entity answers vs `5%` chance). Because `count(D) - count(N) = count(D minus N) - count(N minus D)`, aggregate recovery (`65.0%` GradDiff; `44%` vs `40%` random rotation on the 50-item subset) cannot separate recipient retention from donor answer carriage without controlling `retain90`:
- Under `H_0: P(X_i = 1 | F_{i-1}) <= p_0 = 1/50` (`2%`), `lambda = 5` gives `E_i = 1 + 5(X_i - 1/50) in {9/10, 59/10}` (`E[E_i | F_{i-1}] <= 1`). Exact wealth at `7/50` hits:
  - **`M_50 = (59/10)^7 * (9/10)^43 = 2,681.5876 > 20`** (anytime `alpha = 0.05` rejection of `<= 2%` bleed!).
- Under looser `H_0: p_0 = 1/20` (`5%`), `lambda = 2` gives `E_i in {9/10, 29/10}` and endpoint **`M_50 = (29/10)^7 * (9/10)^43 = 18.5872 < 20`** (while a single next hit reaches `M_51 = 53.9029 > 20`, and without arrival order an endpoint `< 20` cannot rule out an earlier interim crossing such as `M_3 = (29/10)^3 = 24.3890 > 20`).

## What We Cannot Say

- `certifies_zero_unknowns: false`. All proofs verify exact frozen PDF numbers, sign-test/Ville arithmetic, and `W10-11D` telemetry; `U1-U5` remain Stage-0.
