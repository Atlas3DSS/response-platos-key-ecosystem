# L5: Primary Mathematical Proofs & CSV Forensic Verification (`PK-001`)

**Slide:** [L4 Kaggle/Gutenberg Bridge](L4_kaggle_pvf_gutenberg_bridge.md) <- `L5` -> [Hub Root](../../../README.md)

## Attention Strip (81 words)

This file records every exact rational derivation, CSV recomputation, and PDF citation verification underlying our flagship Plato's Key audit (HazyResearch/platos-key@1e22acb7b2e479e8d43e88e0371dfec0f03f598f, flagship_platos_key.pdf 22 pp., 1,031,417 bytes). Four self-contained proofs verify: (A) the exact 1.25x MSE trade-off between s_rms and Schonemann-Carroll s_tr, (B) Hotelling CCA anisotropy versus 40.10% orthogonal Procrustes error, (C) Fisher sufficiency inversion of linear CKA (0.999999995 at zero signal), and (D) Cartan S^2 octant holonomy and exact 132-pair CSV/dark-memory tables.

---

## 1. Frozen Primary Artifacts & Verification Basis

- **Upstream Repository:** `HazyResearch/platos-key` checked out at `1e22acb7b2e479e8d43e88e0371dfec0f03f598f` (`maps.py`, `shared_space.py`, `chaining.py`, `dark_memories.py`, `layers.py`, `results/paper_summary.json`, `transfer_12x12.csv`, `map_baselines_12x12.csv`, `gpa_shared_space_12x12.csv`, `dark_memories_12x12.csv`).
- **Frozen Flagship PDF:** `flagship_platos_key.pdf` (`22` pp., `1,031,417` bytes, `sha256=2b221c4f5ed39289182657563c720a044e11de382eb2460d269fa73bdd4fb7f8`), authors exact per PDF p. `1`: Vivien Cheng, Jerry Liu, Stuart H. Sul, Yasa Baig, Morris Yau, Christopher Ré (Stanford University, December 21, 2026).
- **Exact Ancestor Verification (`flagship_platos_key.pdf`, `22` pp.: body `1–8`, refs `8–17`, App `18–22`):** `Schönemann` `3` hits (`[30]` body p. `4` -> bib p. `10`; `[128,129]` App p. `19` -> bib p. `17`); `Gower` `1` name hit (bib `[116]` p. `16`, cited `[116,117]` body p. `7`); `Hotelling`, `Cartan`, `Riemann`, `Kruskal`, `Hurwitz`, `Fisher`, `Blackwell`, `Ville` = **`0` exact hits** across all `22` pp.

## 2. Proof A — Exact `s_rms` vs Schönemann–Carroll `s_tr` MSE Trade-Off (`maps.py:296-311`, `NG-REC-61`)

1. **Exact Closed-Form Minimizer (`Schönemann & Carroll 1970`):** Given centered nonzero `n x d_A` and `n x d_B` matrices `X, Y` (`norm_F(X) > 0`), for a **fixed** semi-orthogonal `d_A x d_B` matrix `R` (`R^T R = I` when `d_A >= d_B`, `R R^T = I` when `d_A <= d_B`) with `norm_F(X R) > 0` and `Tr(S) = Tr(Y^T X R) > 0`, minimizing `L(s) = norm_F(s X R - Y)^2 = s^2 norm_F(X R)^2 - 2 s Tr(S) + norm_F(Y)^2` over `s > 0` yields unique global minimizer **`s_ls = Tr(S) / norm_F(X R)^2`**. Under equal or widening dimensions (`d_A <= d_B`), `norm_F(X R) = norm_F(X)` so `SVD(X^T Y) = U S V^T` (`R = U V^T`) minimizes unscaled residual and `s_ls = s_tr = Tr(S) / norm_F(X)^2` (`L(s_tr) = norm_F(Y)^2 - Tr(S)^2 / norm_F(X)^2`). Under width reduction (`d_A > d_B`), `s_ls` (`maps.py:298`) and `s_trace = Tr(S) / norm_F(X)^2` (`maps.py:297`) **can differ** (with equality whenever projected norm is preserved, e.g. `X = [Y, 0]`), and SVD maximizes `Tr(Y^T X R)` rather than necessarily minimizing unscaled `norm_F(X R - Y)^2`.
2. **Implemented *Plato's Key* Scale (`maps.py:296-301` vs `TraceProcrustes` `304-311`):** `PlatosKey._scale` (`maps.py:296-301`) sets **`s_rms = norm_F(Y) / norm_F(X)`** (while `TraceProcrustes` at `maps.py:304-311` returns `s_trace`), yielding strictly excess squared error under equal widths whenever `Tr(S) < norm_F(X) norm_F(Y)`:
   - `L(s_rms) - L(s_tr) = norm_F(X)^2 (s_rms - s_tr)^2 = (norm_F(Y) - Tr(S)/norm_F(X))^2 > 0`.
3. **Exact Rational `8 x 2` Witness:** Let `X` stack `[(1,0), (-1,0), (0,1), (0,-1)]` twice (`8 x 2`, mean `0`, `norm_F(X)^2 = 8`) and `Y = [(3/5,4/5), (-3/5,-4/5), (-4/5,3/5), (4/5,-3/5), (3/5,-4/5), (-3/5,4/5), (4/5,3/5), (-4/5,-3/5)]` (`8 x 2`, mean `0`, every row unit norm, `norm_F(Y)^2 = 8`). Then `X^T Y = (12/5) I_2`, unique optimal `R = I_2`, `Tr(S) = 24/5`:
   - `s_tr = (24/5)/8 = 3/5 = 0.600000`, `SSE(s_tr) = 128/25 = 5.120000`, **`MSE(s_tr) = 16/25 = 0.640000`** (`40%` radial shrinkage: every mapped vector has norm `0.60` vs target `1.00`).
   - `s_rms = sqrt(8/8) = 1`, `SSE(s_rms) = 32/5 = 6.400000`, **`MSE(s_rms) = 4/5 = 0.800000`** — **exact `5/4 = 1.250000x` higher MSE**, yet exact `1.00` radial shell preservation!
4. **Verified `paper_summary.json` Six-Place Medians & `map_baselines_12x12.csv` Win Counts (`132` Directed Pairs):**
   - `platos_key` (`s_rms`): median **`40.00%`** (`0.400001` in `paper_summary.json`).
   - `ls_procrustes` (`s_tr`): median **`37.59%`** (`0.375863` in `paper_summary.json`) — beats `platos_key` on **`1/132`** (`0` ties; `platos_key` wins `131/132`, `+2.41 pp`).
   - Norm-rescaled non-orthogonal baselines **all beat `platos_key`**:
     - `relative_rep_rescaled`: **`41.43%`** (`0.414278` in `paper_summary.json`, beats `platos_key` **`90/132`**, `3` ties; unrescaled `35.60%` -> **`+5.83 pp`** from rescaling alone!).
     - `residual_mlp_rescaled`: **`41.16%`** (`0.411552` in `paper_summary.json`, beats `platos_key` **`87/132`**, `2` ties; unrescaled `35.95%` -> **`+5.20 pp`**).
     - `ridge_rescaled`: **`40.83%`** (`0.408289` in `paper_summary.json`, beats `platos_key` **`84/132`**, `2` ties; unrescaled `36.00%` -> **`+4.83 pp`**).
   - `whitened_procrustes` `39.08%` (`34/132`), `std_ortho_rescaled` `38.55%` (`36/132`), `std_ortho` `38.50%` (`31/132`), `wasserstein` `35.33%` (`2/132`), `gromov_wasserstein` `35.06%` (`2/132`).

## 3. Proof B — Hotelling (1936) CCA Anisotropy & `132`-Pair Asymmetry / GPA Audit (`NG-REC-61`, `NG-REC-62`)

1. **Exact Anisotropy Witness:** Let centered full-rank `4 x 2` `X = [(1,0),(-1,0),(0,1),(0,-1)]` (`norm_F(X)^2 = 4`) and `Y = X diag(10, 1)` (`norm_F(Y)^2 = 202`). Exact OLS (`lambda = 0`, `W = diag(10, 1)`) and Hotelling (1936) CCA achieve exact canonical correlations `rho_1 = rho_2 = 1` and `SSE = 0` (while positive-lambda Ridge approaches `0+` as `lambda -> 0+`). Yet for orthogonal Procrustes (`Y^T X = 2 diag(10, 1)`, `R = I_2`):
   - `s_tr = 22/4 = 11/2` gives `SSE = 2((5.5 - 10)^2 + (5.5 - 1)^2) = 81`, relative SSE **`81/202 = 40.0990%`**.
   - `s_rms = sqrt(101/2) = 7.106335` gives relative SSE **`45.2085%`**.
2. **Recomputed `transfer_12x12.csv` (`132` Directed / `66` Unordered Pairs):**
   - Median raw `40.34%` (IQR `36.63%–43.26%`), within-model `56.54%`, retention `72.49%`; cross-family median `40.25%` (`72.83%` retention).
   - Best retention: `llama3.1-8b -> llama3.2-3b` (`92.42%`, `43.60%` raw — pruned/distilled parent-child), `gemma2-9b -> gemma2-27b` (`90.41%`), best cross-family `gemma2-9b -> glm4-9b` (`89.32%`, `48.27%` raw).
   - Worst `5` retention pairs: `gemma2-27b -> qwen2.5-1.5b` (`56.63%`), `llama3.2-3b -> qwen2.5-1.5b` (`57.27%`), `granite3.1-2b -> qwen2.5-7b` (`57.92%`), `llama3.1-8b -> qwen2.5-1.5b` (`58.13%`), `qwen2.5-14b -> qwen2.5-1.5b` (`58.24%`) — `4/5` target `qwen2.5-1.5b` (`d = 1,536`).
   - Directional asymmetry (`66` pairs): median `|raw_AB - raw_BA| = 4.0750 pp`, max **`15.73 pp`** (`gemma2-27b <-> granite3.1-2b`: `24.61%` vs `40.34%`); median `|ret_AB - ret_BA| = 6.8350 pp`, max **`22.87 pp`** (`granite3.1-2b <-> qwen2.5-14b`: `59.42%` vs `82.29%`).
3. **Recomputed `gpa_shared_space_12x12.csv` & Low-Rank PCA (`paper_summary.json`):**
   - Low-rank PCA (`132` pairs): `r=16` `1.81%` (`4.81%`), `r=32` `6.97%` (`17.60%`), `r=64` `16.06%` (`41.02%`), `r=128` `27.58%` (`69.69%`), `r=256` `35.27%` (`88.59%`), `r=512` `39.27%` (`97.19%`), `r=1024` `41.01%` (`100.75%`).
   - 12-model GPA (`r = 1,536`, fixed per-model layer): median `37.77%` matches or beats fixed-layer direct (`36.05%`) on `101/132` pairs (`94` strict wins, `7` ties), yet strictly beats validation-selected pairwise (`40.34%`) on only **`33/132` pairs**.

## 4. Proof C — Fisher (1922) Sufficiency vs Linear CKA Collapse & Layer Selection (`NG-REC-63`)

1. **Exact Sufficiency Counterexample:** On `4` samples with binary label `y = (+1, -1, +1, -1)`, let centered `A = [(100,1),(100,-1),(-100,1),(-100,-1)]` (col 0 = `100x` orthogonal nuisance, col 1 = exact label), `B = [(100,0),(100,0),(-100,0),(-100,0)]` (pure nuisance, `I(Y; B) = 0`), and `C = [(0,1),(0,-1),(0,1),(0,-1)]` (exact minimal sufficient statistic, `I(Y; C) = 1 bit`). Computing Gram matrices `K_M = M M^T` gives exact Frobenius inner products `<K_A, K_B> = 16 * 100^4`, `norm_F(K_A)^2 = 16(100^4 + 1)`, `norm_F(K_B)^2 = 16 * 100^4`, `norm_F(K_C)^2 = 16`:
   - **`Linear CKA(A, B) = 100^4 / sqrt(100^4(100^4 + 1)) = 1 / sqrt(1 + 10^-8) = 0.9999999950`**, yet Bayes-optimal task accuracy from `B` is **`50%` (chance)**!
   - **`Linear CKA(A, C) = 1 / sqrt(10^8 + 1) = 0.0001000000`**, yet exact readout from `C` achieves **`100%` accuracy**!
2. **Empirical Layer-Selection Collapse (`paper_summary.json`, `132` Pairs):** Validation-selected `40.34%` (`0` pairs `<= L2`) vs fixed `30%` depth `35.63%` (`0` `<= L2`) vs `cka_debiased` `28.36%` (`19` `<= L2`), `mknn_nullcal` `26.92%` (`44` `<= L2`), `cka_nullcal` `26.90%` (`31` `<= L2`), `cka` `26.61%` (`39` `<= L2`), and **`procrustes_dist` `9.08%`** (`4.44x` drop, `36` `<= L2`).

## 5. Proof D — Cartan (1923) Holonomy, Multi-Hop Decay & Dark-Memory Control Gap (`NG-REC-63`, `NG-REC-64`)

1. **Exact `S^2` Octant Holonomy & Multi-Hop Attenuation:** Parallel transport of orthonormal frame `(e_1, e_2)` around the `S^2` octant triangle `(0,0,1) -> (1,0,0) -> (0,1,0) -> (0,0,1)` (geodesic area `Omega = pi/2`) rotates the tangent frame by exact `pi/2`: `Q_cycle = [[0, -1], [1, 0]]`, yielding exact normalized holonomy error `norm_F(Q_cycle - I_2) / sqrt(2) = sqrt(4/2) = sqrt(2) = 1.414214`. Empirically (`paper_summary.json`):
   - `1,320` full triples: `41.63%` vs `42.60%` direct (`97.85%` retention); `143` entity-disjoint triples: `26.77%` vs `36.87%` (`73.33%` retention).
   - `12` multi-hop paths: overlapping chains decay slowly `34.88%` (`k=1`) -> `27.98%` (`k=11`), whereas **entity-disjoint chains collapse `-78.70%` in 4 hops**: `k=1` `34.88%` -> `k=2` `25.17%` (`0.7215x`) -> `k=3` `14.40%` (`0.5722x`) -> `k=4` `7.43%` (`0.5159x`, overall `21.30%` of `k=1`), reflecting combined curvature holonomy and finite-sample estimation error.
2. **Exact Dark-Memory Audit (`paper_summary.json`, `19,715` Recipient Misses: `9,399` Dark = `47.67%`, `10,316` Other):**
   - **`failing_prompt`:** `all_dark` `24.49%` vs `best_control` (`relation_mean`) `9.16%` (`unrotated 8.78%`, `random_rot 8.56%`, net **`+15.33 pp`**); `all_other_failures` `15.86%` vs `best_control 3.08%` (net **`+12.78 pp`**, only `2.55 pp` differential net lift!); `unseen_answer_dark` (`n=3,091`) `19.67%` vs `best_control 7.47%` (net `+12.20 pp`).
   - **`different_entity_prompt` (clean controls `<= 0.62%`):** `all_dark` `15.49%` vs `within_model 15.10%` (`+0.39 pp`); **`unseen_answer_dark` (`n=3,091`) `9.12%` vs `within_model 11.81%` (`-2.69 pp` BELOW within-model!)**; `unseen_answer_other` (`n=3,968`) `2.17%` vs `within 1.64%`.

## What We Cannot Say

- `certifies_zero_unknowns: false`. Proofs A–D verify exact linear algebra, CSV recomputations, and frozen PDF counts; separating curvature from finite-sample estimation noise on new multi-hop LLM pairs awaits `U2`.
