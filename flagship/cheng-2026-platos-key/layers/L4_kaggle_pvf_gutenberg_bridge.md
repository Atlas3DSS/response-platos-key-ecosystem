# L4: Kaggle T13/T14 PVF & Gutenberg Press Bridge (`PK-001`)

**Slide:** [L3 Conflict Board](L3_adversarial_conflict_board.md) <- `L4` -> [L5 Primary Proofs](L5_primary_proofs.md)

## Attention Strip (77 words)

This bridge converts the flagship Plato's Key versus Atlas audit into two zero-LLM-judge assets: (1) exact-rational Kaggle T13/T14 verification specimens proving the 1.25x s_rms-versus-s_tr MSE trade-off, Hotelling CCA anisotropy (40.10% Procrustes error), Fisher-sufficiency CKA inversion (0.999999995 at zero signal), Cartan S^2 holonomy (sqrt(2)), and an anytime Ville e-process for clean dark-memory superiority; and (2) a Gutenberg Press practitioner card guiding engineers choosing between global Procrustes, rescaled Ridge, and local tangent charts.

---

## 1. Worked Exact-Rational Kaggle T13/T14 Pencil Specimen

### Specimen A (`T13` Exact Algebraic Quotient Fidelity — Zero-Judge Deterministic Witnesses)
- **A1 (`s_rms` vs `s_tr` Radial-Shell Trade-Off, `NG-REC-61`):** Centered `8 x 2` rational `X` (`(+-1,0),(0,+-1)` repeated twice, `norm_F(X)^2 = 8`) and `Y` (`(+-3/5, +-4/5), (-+4/5, +-3/5)`, `norm_F(Y)^2 = 8`) yield `X^T Y = (12/5) I_2`, unique `R = I_2`, `Tr(S) = 24/5`:
  - Schönemann–Carroll least-squares scale: **`s_tr = 3/5`**, exact `MSE = 16/25 = 0.6400`, radial norm shrunk **`40%`** (`0.60`).
  - *Plato's Key* RMS scale (`maps.py:296-301`): **`s_rms = 1`**, exact `MSE = 4/5 = 0.8000` (**exact `5/4 = 1.2500x` worse MSE!**), radial norm **`1.00`** conserved.
- **A2 (Hotelling 1936 CCA vs Orthogonal Procrustes Anisotropy, `NG-REC-61`):** Centered full-rank `4 x 2` `X = [(+-1,0),(0,+-1)]`, `Y = X diag(10, 1)` gives exact `CCA rho = (1, 1)` and exact OLS (`lambda = 0`) `SSE = 0` (positive-lambda Ridge `SSE -> 0+` as `lambda -> 0+`), whereas Orthogonal Procrustes (`R = I_2`) incurs **`81/202 = 40.10%`** relative SSE under `s_tr = 11/2` (`45.21%` under `s_rms = sqrt(101/2)`).
- **A3 (Fisher 1922 Sufficiency vs Linear CKA Inversion, `NG-REC-63`):** On `4` samples with labels `y = (+1,-1,+1,-1)`, `A = [(100,1),(100,-1),(-100,1),(-100,-1)]`, nuisance-only `B = [(100,0),(100,0),(-100,0),(-100,0)]`, and sufficient `C = [(0,1),(0,-1),(0,1),(0,-1)]`:
  - `Linear CKA(A, B) = 1 / sqrt(1 + 10^{-8}) = 0.9999999950` with `I(Y; B) = 0` (`50%` chance)!
  - `Linear CKA(A, C) = 1 / sqrt(10^8 + 1) = 0.0001000000` with `I(Y; C) = 1 bit` (`100%` accuracy)!
- **A4 (Cartan 1923 `S^2` Octant Holonomy, `NG-REC-63`):** Geodesic loop `(0,0,1) -> (1,0,0) -> (0,1,0) -> (0,0,1)` yields exact holonomy `Q_cycle = [[0,-1],[1,0]]` (`pi/2` twist), exact `norm_F(Q_cycle - I_2) / sqrt(2) = sqrt(2) = 1.414214`.
- **Anti-Strawman Gate:** Any deterministic verifier MUST reject claims equating Euclidean MSE minimization with RMSNorm shell stability or equating high CKA/Procrustes similarity with causal transfer sufficiency.

### Specimen B (`T14` Anytime Ville E-Process Popper for Clean Donor-vs-Control Superiority)
- **Hypothesis:** Across `t = 1, 2, ...` disjoint evaluation blocks, let `Z_t in {0, 1}` indicate whether donor patching strictly beats matched control (or within-model baseline on clean `different_entity_prompt`). Under conditional tie null `H_0: P(Z_t = 1 | F_{t-1}) <= 1/2`, the nonnegative test supermartingale uses factor `E_t = 1 + (1/2)(2 Z_t - 1) in {1/2, 3/2}` (`E[E_t | F_{t-1}] <= 1`).
- **Worked Rejection:** Under `8` consecutive synthetic block wins (`Z_t = 1`), wealth reaches `M_7 = (3/2)^7 = 2,187/128 = 17.0859 < 20` and **`M_8 = (3/2)^8 = 6,561/256 = 25.6289 > 20`**, popping `H_0` at anytime `alpha = 0.05` (whereas `W10-11M` empirical runs reach `M_t = 93.72..404.27 >= 20` across all `12` pairs).

## 2. Gutenberg Press Fat-Middle Practitioner Decision Card

For engineers deciding how to align frozen hidden states across model families:

1. **Always decouple radial norm from angular fit.** Unrescaled Ridge/MLP lose `~5 pp` purely from norm shrinkage; test `s_rms`-rescaled Ridge against orthogonal Procrustes before assuming orthogonality is required (`NG-REC-61`).
2. **Never select patching layers via CKA, mKNN, or Procrustes distance.** Static similarity drops accuracy up to `4.44x` (`9.08%` vs `40.34%`); use a small causal validation probe or default `~30%` depth (`35.63%`, `NG-REC-63`).
3. **Match chart locality to sample count `N` and curvature `H_3`.** When anchor count is small (`N <= 100`) and domain curvature is low, global Procrustes (`97.92%` on `W10-11M`) avoids small-`k` local variance; switch to multi-chart local tangent maps when `H_3` rises (`H_3 = 2.6131`: `100%` vs `40%`) or cross-domain OOD curvature dominates (`NG-REC-62`).
4. **Never claim dark-memory elicitation on failing prompts alone.** Always report clean `different_entity_prompt` unseen-answer accuracy against within-model self-patching (`NG-REC-64`).
5. **Audit composition on entity-disjoint anchors.** Overlapping calibration triples flatter multi-hop hubs (`97.85%` vs `73.33%` disjoint, `-78.70%` at `k=4`, `U2`).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Worked rational specimens verify algebra and anytime martingale bounds only; live Stage-0 execution of `U1-U5` remains pending.
