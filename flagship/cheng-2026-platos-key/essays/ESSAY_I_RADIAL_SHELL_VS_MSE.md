# Essay I: Radial-Shell Conservation vs Euclidean MSE (Schönemann 1966 & Hotelling 1936)

**Mirrors:** Cheng et al. (2026) Sec. 1-3 & `maps.py:296-311` · **Links:** [L0](../layers/L0_elevator.md) · [L5 Proofs](../layers/L5_primary_proofs.md)

## Attention Strip (108 words)

Vivien Cheng, Jerry Liu, Stuart H. Sul, Yasa Baig, Morris Yau, and Christopher Re (Stanford Hazy Research, Dec 21 2026) deliver an important empirical milestone with Plato's Key: live BF16 greedy factual patching across 12 base LLMs and 132 directed pairs via centering, orthogonal rotation, and RMS norm scaling. Yet auditing maps.py and map_baselines_12x12.csv through Schonemann-Carroll (1970) and Hotelling (1936) reveals a sharper mechanism: Plato's Key beats least-squares Procrustes on 131/132 pairs by sacrificing MSE (1.25x worse in our exact witness) to preserve RMSNorm shells, and applying the same norm rescaling lifts Relative-Rep, MLP, and Ridge above Plato's Key on 84 to 90 pairs.

---

## 1. Credit Where Due: Live Causal Patching Across 132 Directed Pairs

Before breaking a single assumption, we thank **Vivien Cheng, Jerry Liu, Stuart H. Sul, Yasa Baig, Morris Yau, and Christopher Ré** for doing what static representation-similarity papers never did: taking `12` frozen base LLMs spanning `8` model families (`1.5B–27B`) and testing whether a mapped donor hidden state actually steers greedy token generation across `8,800` Wikidata single-hop facts (`16` relations, `132` directed pairs). Retaining a median **`72.49%`** of within-model patching accuracy (`40.34%` raw vs `56.54%` within-model, peaking at `89.32%` cross-family on `gemma2-9b -> glm4-9b`) with five explicit negative controls (`<= 1.66%` max across 20 primary pairs) is a real scientific result.

It also lands a direct blow on Atlas's own [`Atlas3DSS/local-tangent-procrustes-hub`](https://github.com/Atlas3DSS/local-tangent-procrustes-hub): Atlas achieved `97.92%` (`141/144`) zero-shot cross-family author retrieval at `k = 64` INT4 (`2.125 KB` core), yet left live cross-family logit steering unverified (`[00]`), failed global Wikipedia Ridge collars (`0/4` gates, `0/12` blind `lm_head` injection), and has not yet matched *Plato's Key*'s open-ended factual generation bar.

## 2. The Ancestral Twist: Why `s_rms` Beats Schönemann–Carroll `s_tr` on `131/132` Pairs (`NG-REC-61`)

Equation 1 of *Plato's Key* maps donor state `z_A` to recipient `z_B` via `z_hat_B = mu_B + s R (z_A - mu_A)` where `R = U V^T` solves Schönemann's (1966) orthogonal Procrustes problem. Yet inspecting `maps.py:296-301` reveals that `PlatosKey._scale` does **not** return Schönemann & Carroll's (1970) exact least-squares scale `s_tr = Tr(S) / norm_F(X)^2` (isolated separately in `TraceProcrustes`, `maps.py:304-311`); instead it returns `s_rms = norm_F(Y) / norm_F(X)`.

On `map_baselines_12x12.csv`, that single heuristic change beats `ls_procrustes` (`s_tr`) on **`131/132` pairs** (`40.00%` vs `37.59%`, `+2.41 pp`). Why does a strictly suboptimal Euclidean MSE estimator crush the exact MSE minimizer?

Our exact `8 x 2` rational witness (`L5 Proof A`) exposes the geometry cleanly: when alignment is imperfect (`X^T Y = (12/5) I_2`, `norm_F(X)^2 = norm_F(Y)^2 = 8`), `s_tr = 3/5` achieves minimum `MSE = 16/25 = 0.64` by shrinking every projected vector's radial norm by **`40%`**, whereas `s_rms = 1` incurs **exact `5/4 = 1.25x` worse MSE (`0.80`)** to land directly on the target's `1.00` radial shell. Inside a frozen Transformer with RMSNorm and gated MLPs (`Atlas Bridge 3`, `quotient-manifold-bridges`), shrinking state norm by `30%–40%` pushes activations off-shell into dead activation basins—a striking example of M97's symmetric anti-chronocentrism, where modern silicon breaks a naive classical Euclidean MSE assumption!

## 3. Norm Rescaling Confounds Orthogonality (`Hotelling 1936`, `Kruskal 1964`)

Once we isolate radial norm preservation from orthogonality, `map_baselines_12x12.csv` flips the headline narrative:
- **Unrescaled** `ridge` (`36.00%`), `residual_mlp` (`35.95%`), and `relative_rep` (`35.60%`) all trail *Plato's Key* (`40.00%`) solely because regression-to-the-mean shrinks output norms.
- **Rescaling the exact same non-orthogonal maps** adds `+4.83..+5.83 pp`, lifting **`relative_rep_rescaled` (`41.43%`, beats PK `90/132`)**, **`residual_mlp_rescaled` (`41.16%`, beats PK `87/132`)**, and **`ridge_rescaled` (`40.83%`, beats PK `84/132`)** ALL strictly above *Plato's Key*!

Hotelling's (1936) canonical correlation analysis provides a direct mathematical parallel (`L5 Proof B`): on an exact anisotropic map `Y = X diag(10, 1)` (full-rank `X`), CCA and OLS (`lambda = 0`) achieve `SSE = 0` (`rho = (1, 1)`, positive-lambda Ridge `-> 0+`), whereas orthogonal Procrustes incurs **`81/202 = 40.10%` relative SSE** (`45.21%` under `s_rms`). Kruskal's (1964) non-metric MDS reinforces the `relative_rep_rescaled` victory: preserving ordinal/anchor structure with radial shell matching beats strict Euclidean isometry on `90/132` pairs. Orthogonality's independent causal contribution—after norm preservation is matched—remains unidentified (`U1`).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Whether orthogonal `s_rms R` still outperforms norm-rescaled Ridge under small-sample (`n <= 64`) or severe OOD domain shift awaits `U1`.
