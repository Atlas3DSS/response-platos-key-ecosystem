# L3: Blind Adversarial Conflict Board (`PK-001`, 4-State Belnap)

**Slide:** [L2 Literature](L2_literature_crosswalk.md) <- `L3` -> [L4 Kaggle/Gutenberg Bridge](L4_kaggle_pvf_gutenberg_bridge.md)

## Attention Strip (72 words)

Six mutually blind cross-provider panels (four opposite-polarity mirror-twin fleas plus two blind orthogonal external critics split 3 antigravity + 3 codex) audited Cheng et al.'s Plato's Key (2026) and Atlas's public geometry and falsification repos from sterile packets. This board routes their converged findings into Belnap's four audit states—[10] target break, [01] Atlas break, [11] symmetric collision, and [00] missing 1-bit observables—keeping Stage-0 Ville e-values neutral at M_0 = 1.0.

---

## 4-State Belnap Routing Matrix (`6` Blind Panels Converged)

| State | Conflict ID | Verified Claim / Failure Surface | Evidence Anchor (CSV/PDF / Atlas Ledger) | Resolution Gate |
|---|---|---|---|---|
| **`[10]` Target Break** | `C-PK1-01` | **Norm-rescaling confounds orthogonal optimality (`s_rms` vs `s_tr`).** | `map_baselines_12x12.csv`: `s_rms` beats `ls_procrustes` `131/132` (`40.00%` vs `37.59%`), yet norm-rescaled Relative-Rep (`41.43%`, `90/132`), MLP (`41.16%`, `87/132`), and Ridge (`40.83%`, `84/132`) all beat *Plato's Key*! Exact witness: `s_rms` pays `1.25x` MSE (`NG-REC-61`). | `L5 Proof A-B`; `U1`. |
| **`[10]` Target Break** | `C-PK1-02` | **Directional asymmetry, width bottleneck & GPA comparator shift.** | `transfer_12x12.csv`: median `4.08 pp` raw asymmetry (max `15.73 pp`), max `22.87 pp` retention asymmetry; `qwen2.5-1.5b` (`d=1536`) fills `4/5` worst pairs; `r=1,536` GPA beats validation-selected pairwise on only `33/132` pairs (`NG-REC-62`). | `U2`. |
| **`[10]` Target Break** | `C-PK1-03` | **Similarity layer collapse & `-78.70%` disjoint 4-hop decay.** | `Procrustes dist` drops `40.34% -> 9.08%` (`4.44x`), `CKA` `26.61%`, picking `<= L2` on `19-44` pairs; `143` disjoint triples drop `97.85% -> 73.33%` and `12` disjoint multi-hop paths fall `34.88% -> 7.43%` (`NG-REC-63`). | `L5 Proof C-D`; `U2`, `U3`. |
| **`[10]` Target Break** | `C-PK1-04` | **Dark-memory control gap & clean unseen-answer inversion.** | Headline `24.49%` (`failing_prompt`) has `9.16%` best control (`+15.33 pp` net) vs `other_failures` `+12.78 pp` (`2.55 pp` gap); on clean `different_entity_prompt`, `unseen_answer_dark` (`9.12%`, `n=3,091`) falls **`-2.69 pp` below** within-model (`11.81%`, `NG-REC-64`). | `U4`. |
| **`[01]` Atlas Break** | `C-PK1-05` | **Unverified `[00]` live steering, `0/4` collars & `r=64` starvation.** | *Plato's Key* proves live BF16 greedy generation on `8,800` facts (`r=64` hits only `16.06%`, needing `r=512`), whereas Atlas `local-tangent-procrustes-hub` leaves live cross-family logit steering `[00]`, passed `0/4` Wikipedia Ridge collars (`0/12` `lm_head`), and drops `91.0% -> 65.28%` OOD (`GH3`). | `U5`. |
| **`[01]` Atlas Break** | `C-PK1-06` | **Local-chart sample variance, SVD tearing & adapter blow-up.** | On `W10-11M` (`N=100` anchors, `20` mazes/`10` unseen, `12x20` decisions), global Procrustes (`97.92% / 82.50% / 96.67%`) beats `k=20` local (`96.67% / 73.33% / 95.21%`) except Llama-bound (`95.00%` vs `91.67%` mean); `Wall 2` tears `0.6250` (`128`) -> `0.2812` (`512`) and `Wall 5` hits `K=12` `+12.62598` Qwen / `+3.62951` Llama (`WORLD_1_ALL_FALSE` `0/6`, Brier `0.4717`). | `U1`, `U5`. |
| **`[11]` Symmetric Collision** | `C-PK1-07` | **Support overlap vs curvature & correctness substitution.** | Hazy's `97.85% -> 73.33%` drop and Atlas's `91.0% -> 65.28%` drop both entangle anchor coverage with manifold curvature; aggregate retention (`97.85%` / `97.1%`) permits newly right items to mask erased memories (blind critic `C1`/`C2`). | `U2` (itemwise disjoint preservation). |
| **`[11]` Symmetric Collision** | `C-PK1-08` | **Amplitude vs angle & finite-precision silicon cliffs.** | Both stacks show amplitude is an independent causal variable (`+4.8..+5.8 pp` rescaling in Hazy; `Wall 5` first positive `K=2/3` `+0.07489/+0.07265`, `K=12` `+12.62598` Qwen / `+3.62951` Llama & `48.65%` `BRINE-12` in Atlas) that classical Euclidean MSE (`s_tr`) breaks on RMSNorm silicon. | `U1` (radial-decoupled ablation). |
| **`[00]` Missing 1-Bit** | `C-PK1-09` | **Five binary Stage-0 observables unmeasured.** | (1) Norm-matched orthogonal vs Ridge/Relative-Rep on disjoint anchors (`U1`); (2) disjoint-support multi-hop holonomy `k=1..4` with itemwise preservation & identity-hub nulls (`U2`); (3) zero-validation causal layer selector beating fixed `30%` depth (`U3`); (4) randomized donor-only dark-memory causality on clean prompts (`U4`); (5) Atlas live cross-family logit steering (`[00]`) across heterogeneous hybrid architectures (`U5`). | Locked in `PREREG` `U1-U5`. |

## Seam Propagation Map (Blind Orthogonal Critics)

- **`Angle <-> Radius` (`G1/S1`):** Fixing squared error via `s_tr` collapses RMSNorm shells (`131/132` losses); conversely, unnormalized local adapter sums diverge (`Wall 5`: first positive `Qwen K=2 +0.07489`, `Llama K=3 +0.07265`; `K=12` `Qwen +12.62598` `erank 11.807` vs `Llama +3.62951` `erank 11.927`).
- **`Global Flat <-> Local Chart` (`S1/S2`):** Single global maps fail high curvature (separate curved gauge fixture in `maze-nogood-boundary-transfer@6e4d21d92825`, `H_3 = 2.6131`: `40%` vs `100%`) and narrow recipients (`qwen2.5-1.5b`), whereas on flat English domains (`W10-11M`, `N=100` anchors, `20` mazes/`10` unseen) local `k=20` charts (`96.67%`) trail global Procrustes (`97.92%`) — consistent with an untested finite-sample bias-variance hypothesis.
- **`Geometry <-> Causality` (`G4/G5`):** Static similarity (`Procrustes dist` `9.08%`, `CKA` `26.61%`) and offline author retrieval (`141/144`) both fail to certify causal token steering (`0/12` `lm_head`; `-2.69 pp` clean unseen-answer dark gap).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Belnap labels classify logical, mathematical, and published-data collisions only (`NG-REC-03`); Stage-0 Ville e-values remain `M_0 = 1.0` until `U1-U5` execute.
