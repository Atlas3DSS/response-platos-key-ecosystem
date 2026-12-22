# Essay II: Directional Asymmetry, Width Bottlenecks & The Global-vs-Local Chart Knee

**Mirrors:** Cheng et al. (2026) Sec. 3-4.2 & `transfer/gpa_12x12.csv` · **Links:** [L0](../layers/L0_elevator.md) · [L5 Proofs](../layers/L5_primary_proofs.md)

## Attention Strip (104 words)

Cross-family median accuracy (40.34%, 72.49% retention) masks three geometric structural limits inside transfer_12x12.csv and gpa_shared_space_12x12.csv: large directional asymmetries across unordered pairs (median 4.08 pp raw, max 15.73 pp; retention asymmetry up to 22.87 pp), recipient-width bottlenecks concentrating four of the five worst retention pairs on qwen2.5-1.5b (d=1,536), and global PCA/GPA rank ceilings where r=64 retains only 41.0% and r=1,536 GPA beats validation-selected pairwise maps on just 33/132 pairs. Symmetrically, this cuts against Atlas's k=64 universal-chart narrative and is directly illuminated by our live W10-11M maze boundary.

---

## 1. Directional Asymmetry & Recipient-Width Bottlenecks (`NG-REC-62`)

If two models shared a single isometric Euclidean space, `A -> B` and `B -> A` retention would be approximately symmetric. Recomputing all `66` unordered pairs in `transfer_12x12.csv` falsifies symmetry:
- **Raw accuracy asymmetry:** median `|acc_AB - acc_BA| = 4.08 pp`, reaching **`15.73 pp`** on `gemma2-27b <-> granite3.1-2b` (`24.61%` vs `40.34%`).
- **Retention asymmetry:** median `6.84 pp`, peaking at **`22.87 pp`** on `granite3.1-2b <-> qwen2.5-14b` (`59.42%` vs `82.29%`).
- **Recipient-width wall:** Four of the five lowest-retention pairs out of `132` share `qwen2.5-1.5b` (`d = 1,536`) as recipient (`56.63%–58.24%`), whereas the single highest-retention pair overall (`llama3.1-8b -> llama3.2-3b`, `92.42%`) is a pruned/distilled parent-child pair from the same family!

## 2. High-Rank Global Subspaces vs Atlas `k=64` Local Charts (`S1`)

Cheng et al.'s 132-pair PCA sweep (`paper_summary.json`) lands a hard, clean strike against any claim that a single `k = 64` or `k = 128` chart captures general factual geometry:
- Global PCA retains only **`4.8%`** (`1.81%`) at `r = 16`, **`17.6%`** (`6.97%`) at `r = 32`, **`41.0%`** (`16.06%`) at `r = 64`, and **`69.7%`** (`27.58%`) at `r = 128`, requiring **`r = 256..512`** (`88.6%..97.2%`) and **`r = 1,024`** (`100.7%`) to recover full transfer.
- Meanwhile, the 12-model Gower-style GPA hub (`r = 1,536`, fixed per-model layer) achieves median `37.77%`, matching or beating fixed-layer direct maps (`36.05%`) on `101/132` pairs (`94` strict wins, `7` ties) — yet strictly beating **validation-selected pairwise maps (`40.34%`) on only `33/132` pairs**!

## 3. The Honest Global-vs-Local Chart Knee (`W10-11M` Live Silicon)

Atlas's `local-tangent-procrustes-hub` achieved `97.92%` (`141/144`) at `k = 64` INT4 (`2.125 KB` core, excluding basis matrices) on narrow author teleportation, yet fell `91.0% -> 65.28%` on OOD `emotion -> abstract` (`GH3 FLOP`) and `9/12` & `7/12` across hybrid `Gemma-4-E4B` (5:1 sliding) `<->` `Qwen3.5-4B` (GatedDeltaNet, `SA3 FLOP`).

Our sealed live-silicon **`W10-11M` Blind-Box Two-Sided Logical Maze** benchmark ([`Atlas3DSS/maze-nogood-boundary-transfer@6e4d21d92825`](https://github.com/Atlas3DSS/maze-nogood-boundary-transfer), `Tesla V100-PCIE-32GB`, `N = 100` calibration anchors, `20` mazes / `10` unseen holdout, `12 x 20 = 240` directed decisions across `4` LLMs, `60` Leave-One-Domain-Out folds, `0` words transferred, `Toggle-OFF = 0.0`, `att-f5c0a4fd`) pins down the flat-regime bias-variance trade-off honestly:
- On `N = 100` English calibration anchors with low domain curvature, **Single Global Procrustes (`97.92%` avoid, `82.50%` 2-sided unlock, `96.67%` LODO)** beat under-sampled `k = 20` local tangent charts (**`96.67%` / `73.33%` / `95.21%`**, `Ville M_t = 93.72..404.27`), except into `Llama-3-3B` (mean **`95.00%`** local vs **`91.67%`** global across the three donors: `90%`, `95%`, `90%`). Both crushed Shuffled-Wall (`54.58%` avoid, `0.83%` unlock) and Uniform-Scaling-Only (`41.67%` avoid, `0.00%` unlock) on `12/12` pairs.
- Separately, the curved multi-domain gauge fixture inside `maze-nogood-boundary-transfer@6e4d21d92825` (absent from `w10_11_M_maze_boundary_transfer_v100.json`, `H_3 = 2.6131`) shows single global Procrustes dropping to **`40.0%`** (`M_t = 0.0791`), while local tangent charts hit **`100.0%`** (`M_t = 57.6650`).

Thus neither global Procrustes nor naive `k = 20` local charts universally dominate: anchor budget `N`, recipient width `d_B`, and curvature `H_3` jointly determine the optimal chart atlas (`U1` tests curvature/anchor regimes; `U2` tests disjoint multi-hop preservation and GPA vs direct).

## What We Cannot Say

- `certifies_zero_unknowns: false`. The full `(N, k, d_B, H_3)` crossover frontier on Wikidata `8,800`-fact generation remains unmeasured (`U1` and `U2` isolate curvature/anchor-budget and disjoint-composition slices only).
