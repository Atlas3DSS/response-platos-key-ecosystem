# Essay III: Similarity Collapse, Cartan Holonomy & Dark-Memory Controls (Fisher 1922 & Cartan 1923)

**Mirrors:** Cheng et al. (2026) Sec. 4.1-4.3 & `dark_memories_12x12.csv` · **Links:** [L0](../layers/L0_elevator.md) · [L5 Proofs](../layers/L5_primary_proofs.md)

## Attention Strip (118 words)

Three deeper breaks emerge in Section 4 (pp. 5-8) and Appendices (pp. 18-22) of Plato's Key when audited through Fisher (1922), Cartan (1923), and Hurwitz (1898). First, unsupervised geometric layer selection collapses up to 4.44x (Procrustes distance 9.08%, CKA 26.61% vs 40.34% validation), matching our exact Fisher-sufficiency counterexample where linear CKA hits 0.999999995 at zero task signal. Second, entity-disjoint multi-hop chains decay -78.70% in four hops (34.88% to 7.43%), exposing path-dependent holonomy and estimation error masked by overlapping triples. Third, headline 24.49% dark-memory recovery relies on failing prompts with 9.16% control baselines, whereas clean unseen-answer dark recovery (9.12%) trails within-model self-patching (11.81%) by -2.69 pp.

---

## 1. Why Geometric Similarity Fails Layer Selection (`Fisher 1922`, `NG-REC-63`)

Cheng et al. report an extraordinary diagnostic result in `layer_selection_132_pairs`: choosing `(L_A, L_B)` by maximizing representational similarity catastrophically degrades causal factual transfer:
- Validation-selected layers: **`40.34%`** (`0` pairs picking `L_B <= 2`).
- Fixed `30%` depth: **`35.63%`** (`0` pairs `<= L2`).
- Debiased CKA: **`28.36%`** (`19` pairs `<= L2`); null-calibrated mKNN: **`26.92%`** (`44` pairs `<= L2`); CKA: **`26.61%`** (`39` pairs `<= L2`).
- **Procrustes distance:** **`9.08%`** (`4.44x` below validation, `36` pairs `<= L2`)!

Fisher's (1922) sufficiency criterion (`I(Y; R | Z) = 0`) provides an exact mathematical parallel (`L5 Proof C`). Linear CKA and Frobenius Procrustes distance weight directions by squared activation variance, not causal readout leverage. Adding a `100x`-norm orthogonal nuisance subspace yields **`Linear CKA = 0.9999999950`** between a task-carrying layer and a pure-nuisance layer (`50%` chance accuracy), while giving **`CKA = 0.0001000000`** against the exact rank-1 sufficient readout (`100%` accuracy). This directly cuts both ways: it refutes unsupervised similarity selection in *Plato's Key* AND proves Atlas's offline representation retrieval (`141/144`) cannot certify causal logit steering (`[00]`).

## 2. Disjoint Multi-Hop Collapse & Cartan Holonomy (`Cartan 1923`, `Hurwitz 1898`, `NG-REC-63`)

Composing pairwise maps `R_{CB} R_{BA}` across `1,320` overlapping triples retains `97.85%` of direct accuracy (`41.63%` vs `42.60%`, §4.2 pp. `6–7` + Table 5). Yet once calibration entities are held disjoint from evaluation entities (`143` triples), retention drops to **`73.33%`** (`26.77%` vs `36.87%`), and across `12` disjoint multi-hop paths accuracy collapses **`-78.70%` in just four hops**: `k=1` `34.88%` -> `k=2` `25.17%` -> `k=3` `14.40%` -> `k=4` `7.43%`.

Two classical truths frame this decay as structural analogies: Hurwitz (1898) notes normed division algebras end at `d = 8` and `O(d)` is generally non-abelian for `d >= 3`, and Cartan (1923) proves parallel transport around a curved loop produces nonzero holonomy (`S^2` octant `Q_cycle = [[0,-1],[1,0]]`, `norm_F(Q - I_2)/sqrt(2) = sqrt(2)`). Even if every local step fits well, chaining maps across models of different widths `d_B` compounds finite-sample rotation error and intrinsic manifold holonomy. Symmetrically, Atlas's `97.1%` hub retention (`H_3 = 0.480`) suffers the same shared-support confound (`C1`) and correctness-substitution risk (`C2`) until tested on itemwise disjoint triples (`U2`).

## 3. Dark Memories Under Tight Controls (`NG-REC-64`)

Cheng et al. deserve real credit for publishing both `failing_prompt` and `different_entity_prompt` tables across all `19,715` recipient misses (`9,399` dark memories = `47.67%`, `10,316` other failures). Reading those tables side by side sharpens the claim substantially:
- **On `failing_prompt`:** *Plato's Key* recovers `24.49%` of dark memories, yet `best_control` (`relation_mean_state`) already recovers `9.16%` (`unrotated` `8.78%`, `random_rotation` `8.56%`), leaving a net lift of **`+15.33 pp`**. Meanwhile `all_other_failures` (`n = 10,316`) jump to `15.86%` vs `3.08%` control — a net lift of **`+12.78 pp`**, only **`2.55 pp`** below dark memories!
- **On clean `different_entity_prompt` (`controls <= 0.62%`):** `all_dark_memories` drop to `15.49%` (merely `+0.39 pp` above within-model `15.10%`), and on **`unseen_answer_dark_memories` (`n = 3,091`)**, *Plato's Key* scores **`9.12%`** — **`-2.69 pp` BELOW within-model self-patching (`11.81%`)**!

Selective cross-model recovery of recipient-owned, otherwise inaccessible knowledge is therefore not yet established over prompt-perturbation elicitation and within-model baselines (`U4`), converging independently with Claire Wang's Sciscape norm-matched noise knockouts (`PK-004`).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Disentangling intrinsic Cartan curvature from finite-sample SVD estimation variance on disjoint 4-hop chains, and testing randomized donor-exclusive facts on clean prompts, remain unexecuted at Stage-0 (`U2`, `U4`).
