# 60-Second Digest (`PK-001`: Cheng et al. 2026 — *Plato's Key*)

**Slide:** [Main Hub](../../../README.md) <- `L0` -> [L1 Slide Box](L1_platos_key_slide_box.md)

Vivien Cheng, Jerry Liu, Stuart H. Sul, Yasa Baig, Morris Yau, and Christopher Ré (Stanford Hazy Research, Dec 21 2026) show live BF16 factual patching across `12` LLMs (`1.5B–27B`, `8` families, `132` pairs, `8,800` facts): centering, orthogonal `R`, and RMS scale `s_rms` retain median `72.49%` within-model accuracy (`40.34%` vs `56.54%`).

Auditing `HazyResearch/platos-key@1e22acb7b2e4` (`22` pp.) exposes four boundaries:
1. **`s_rms` vs baselines (`NG-REC-61`):** `s_rms` beats least-squares `s_tr` (`131/132`, `40.00%` vs `37.59%`) while paying `1.25x` MSE on our `8x2` witness; norm-rescaling lifts Relative-Rep (`41.43%`, `90/132`), MLP (`41.16%`, `87/132`), and Ridge (`40.83%`, `84/132`) above *Plato's Key*.
2. **Asymmetry & GPA (`NG-REC-62`):** Median pair asymmetry is `4.08 pp` (max `15.73 pp`; retention `22.87 pp`), `qwen2.5-1.5b` fills `4/5` worst pairs, PCA needs `r=256..512`, and `r=1,536` GPA beats validation pairwise on only `33/132` pairs.
3. **Selection & holonomy (`NG-REC-63`):** `Procrustes dist` collapses `4.44x` to `9.08%` (`CKA` `26.61%`), matching Fisher `CKA=0.999999995` at zero signal; disjoint 4-hop chains fall `-78.70%` (`34.88% -> 7.43%`).
4. **Dark controls (`NG-REC-64`):** `failing_prompt` `24.49%` has `9.16%` control (`2.55 pp` above `other_failures` net lift); clean `different_entity_prompt` `unseen_answer_dark` (`9.12%`) trails within-model (`11.81%`).

Symmetrically, Atlas's `k=64` hub leaves steering `[00]`, passed `0/4` Wikipedia collars, drops OOD (`91.0% -> 65.28%`), and trails global Procrustes (`96.67%` vs `97.92%`) on `W10-11M` flat English mazes.

## What We Cannot Say

`certifies_zero_unknowns: false`. Stage-0 `U1-U5` remain unexecuted.
