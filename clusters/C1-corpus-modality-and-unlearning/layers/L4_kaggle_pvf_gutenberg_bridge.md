# L4: Kaggle T13/T14 PVF & Gutenberg Press Bridge (`PK-002`)

**Slide:** [L3 Conflict Board](L3_adversarial_conflict_board.md) <- `L4` -> [L5 Primary Proofs](L5_primary_proofs.md)

## Attention Strip (91 words)

This bridge translates Cluster C1's cross-corpus, cross-modal, and unlearning audits into zero-LLM-judge verification specimens and a practitioner card. Specimen A verifies exact two-sided paired sign-test lower bounds for Borrowing Eyes (marginal 23 to 25 of 59 images gives p >= 0.50, achieving 0.50 only in the best-case zero-loss configuration), exact shuffled-null delta accounting from W10-11D (+0.0403 NLL penalty despite -0.3726 vs pre-teach), and exact donor-bleed Ville e-processes for retain90 (7/50: M_50 = 2,681.59 > 20 vs p_0 = 2%, while non-popping M_50 = 18.59 < 20 vs p_0 = 5%).

---

## 1. Worked Exact-Rational Kaggle T13/T14 Pencil Specimen

### Specimen A (`T13` Deterministic Identifiability & Small-Sample Sign-Test Audit)
- **A1 (Exact Paired Sign-Test Lower Bound on `2612.22508` Visual Shift, `N = 59`):** Moving from `39.0%` (`23/59`) to `42.4%` (`25/59`) adds net `+2` hits; p. 3 reports marginals only. In the most favorable paired discordance table (`n_+ = 2` gains, `n_- = 0` losses, `57` ties), exact two-sided binomial sign-test probability under fair sign null `p = 1/2` is **`2 * (1/2)^2 = 1/2 = 0.5000`**, and every `n_- >= 1` yields strictly larger `p` (so **`p >= 0.5000`**, statistically unresolved, `NG-REC-66`).
- **A2 (Shuffled-Null Comparator Trap on `W10-11D` / `2612.15723` Cross-Family Extension):** On `Qwen3.5-0.8B -> DeepHermes-3-Llama-3-3B-Preview`, unpatched recipient NLL is `5.5416`, `pre_teach_patch = 6.6249`, `taught_patch = 6.2523`, and `shuffled_null = 6.2120`. Comparing `taught` vs `pre_teach` creates an illusory **`-0.3726` NLL win**, whereas comparing against `shuffled_null` exposes a **`+0.0403` NLL loss** (and `+0.7107` degradation vs unpatched baseline!).
- **A3 (Hotelling Anisotropy on Audio Codecs, `Gölge 2026`):** As proved in `PK-001 L5 Proof B`, exact linear bijection `Y = X diag(10, 1)` (full-rank `X`) yields `0%` OLS (`lambda = 0`) error (positive-lambda Ridge `-> 0+`) vs `40.10%` orthogonal Procrustes relative SSE (`81/202`), providing a direct mathematical parallel for why plain Ridge beats orthogonal Procrustes on anisotropic audio latents (`NG-REC-68`).

### Specimen B (`T14` Exact Anytime Ville E-Process Popper for `retain90` Donor Bleed, `2612.18595`)
- **Hypothesis:** Audit binary donor-bleed events `X_i in {0, 1}` on `n = 50` forget-set items evaluated on a **never-exposed twin** (`retain90`). Under null `H_0: P(X_i = 1 | F_{i-1}) <= p_0`, the nonnegative e-process uses `E_i = 1 + lambda (X_i - p_0) > 0`:
  - **Against strict `p_0 = 2%` (`1/50`) with `lambda = 5`:** hit factor `59/10`, miss factor `9/10`. Observed `7/50` (`14.0%`) yields exact **`M_50 = (59/10)^7 (9/10)^43 = 2,681.5876 > 20`**, decisively popping `H_0` at `alpha = 0.05` (`NG-REC-67`)!
  - **Honest Boundary against `p_0 = 5%` (`1/20`) with `lambda = 2`:** hit factor `29/10`, miss factor `9/10`. At the `n = 50` endpoint (`7/50`), wealth sits at **`M_50 = (29/10)^7 (9/10)^43 = 18.5872 < 20`** (whereas a single subsequent hit reaches `M_51 = 53.9029 > 20`, and without item arrival order an endpoint `< 20` cannot rule out an earlier interim crossing—e.g., three early hits already reach `M_3 = (29/10)^3 = 24.3890 > 20`).

## 2. Gutenberg Press Fat-Middle Practitioner Decision Card

For teams auditing unlearning, cross-lingual alignment, or multimodal bridges:

1. **Always include a never-exposed twin (`retain90`) in unlearning audits.** Donor-state injection can manufacture `14%` apparent "recovery" on a model that never saw the forget set (`NG-REC-67`).
2. **Always benchmark synthetic fact transfer against a shuffled-donor null, not pre-teach alone.** `W10-11D` shows an apparent `-0.3726` NLL improvement turning into a `+0.0403` loss once shuffled controls run (`NG-REC-66`).
3. **Audit reasoning-tuned and recurrent-SSM targets explicitly.** Post-trained reasoning (`Qwen3-8B`: `1.7%`) and hybrid/SSM models (`Nemotron`, `GatedDeltaNet`) can silently lose linear alignment (`NG-REC-66`, `NG-REC-68`).
4. **Drop orthogonal constraints when codecs are anisotropic.** Plain Ridge beats orthogonal Procrustes on almost every EnCodec/DAC/Mimi pair (`NG-REC-68`).
5. **Report screening survival alongside transfer accuracy.** `37.9%` on the `5.7%–6.6%` of facts passing joint recall is conditional, not population-wide (`NG-REC-65`).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Worked specimens verify exact sign-test, `W10-11D`, and Ville arithmetic only; `U1-U5` await execution.
