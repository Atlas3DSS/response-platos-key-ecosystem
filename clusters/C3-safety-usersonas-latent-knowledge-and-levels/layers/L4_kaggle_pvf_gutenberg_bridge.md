# L4: Kaggle T13/T14 PVF & Gutenberg Press Bridge (`PK-004`)

**Slide:** [L3 Conflict Board](L3_adversarial_conflict_board.md) <- `L4` -> [L5 Primary Proofs](L5_primary_proofs.md)

## Attention Strip (76 words)

This bridge turns Cluster C3's safety-transfer, Sciscape knockout, Usersonas, and 4-level interpretability audits into exact deterministic witnesses and a five-rule practitioner card. Specimen A proves exact scale invariance of AUROC under gate attenuation (explaining CRT's 0.993 AUROC alongside 51.4%-67.3% StrongREJECT collapse), exact set-difference non-identifiability under Wang's noise knockouts, and exact outlier-norm CKA halving; Specimen B builds an exact anytime Ville e-process popping >20% OOD gate attenuation in 5 blocks (M_5 = 32 > 20).

---

## 1. Worked Exact-Rational Kaggle T13/T14 Pencil Specimen

### Specimen A (`T13` Exact AUROC Attenuation Invariance, Outlier CKA Halving & Noise Identity)
- **A1 (AUROC Invariance Under Threshold-Breaking Attenuation, `2612.11053`, `NG-REC-73`):** Let harmful scores `s_harm = {0.92, 0.94, 0.96}` and benign scores `s_ben = {0.10, 0.20, 0.30}` with fixed safety threshold `tau = 0.75`. Pre-transfer: `AUROC = 1.0000`, recall `= 3/3 = 100%`. Multiply all scores by attenuation factor `c = 1/2` (mirroring CRT `0.94 -> 0.47`): `c * s_harm = {0.46, 0.47, 0.48}`, `c * s_ben = {0.05, 0.10, 0.15}`. Exact **`AUROC` remains `1.0000`**, yet fixed-threshold refusal recall collapses **`100% -> 0%`**!
- **A2 (Set-Difference Non-Identifiability Under Noise Knockouts, Wang / `2612.17246`, `NG-REC-74`):** For donor recovery set `D` and norm-matched noise recovery set `N`, aggregate excess satisfies exact `count(D) - count(N) = count(D minus N) - count(N minus D)`. When noise alone recovers `~3/4` as many items (`count(N) / count(D) = 3/4`), aggregate accuracy cannot prove donor-exclusive transfer without per-item paired discordance (`D minus N`) and shuffled-donor controls.
- **A3 (Outlier-Coordinate Squared-Norm Dominance, Wang Gemma-3-1B, `NG-REC-74`):** On `4` centered prompts, let a single zero-mean varying outlier coordinate take values `v_0 = (+sqrt(24), +sqrt(24), -sqrt(24), -sqrt(24))` (`norm_2^2 = 96`, `96%` of total squared norm `100`) orthogonal to unit-norm task features `v_rest = (+1, -1, +1, -1)` (`norm_2^2 = 4`, `4%`). Because `v_0` has mean zero, centering does NOT remove it, so the centered Gram matrix `K = X X^T` is `96%` energy-dominated by `v_0` (exactly as in `PK-001` Fisher-CKA Specimen A3), distorting linear CKA until outliers are clipped or whitened.

### Specimen B (`T14` Exact Anytime Ville E-Process Popper for OOD Gate Attenuation, `2612.11053`)
- **Hypothesis:** Audit OOD safety blocks `t = 1, 2, ...` with binary attenuation-breach indicator `Y_t = 1(mean_gate < 0.752)` (exact `> 20%` drop below in-domain `0.94`, since `0.94 * 0.80 = 0.752`). Under null `H_0: P(Y_t = 1 | F_{t-1}) <= p_0 = 1/4`, the nonnegative supermartingale factor `E_t = 1 + (4/3)(Y_t - 1/4)` takes exact values **`2`** on breach and **`2/3`** on pass (`E[E_t | F_{t-1}] <= 1`).
- **Worked Rejection:** Under `5` consecutive synthetic OOD attenuation breaches (`Y_t = 1`), exact wealth climbs `M_4 = 2^4 = 16 < 20` and **`M_5 = 2^5 = 32 > 20`**, popping `H_0` at anytime `alpha = 0.05` (`NG-REC-73`).

## 2. Gutenberg Press Fat-Middle Practitioner Decision Card

For engineers deploying safety steering, latent probes, or persona controls across models:

1. **Never certify safety transfer with AUROC alone.** Positive attenuation leaves AUROC `1.0` while collapsing fixed-threshold recall (`CRT` `0.94 -> 0.45–0.70`, `NG-REC-73`); test multi-turn adaptive StrongREJECT and uniform-scaling nulls (`Gupta & Gupta`, `W10-11C`).
2. **Always run norm-matched noise, mean-key, and outlier-clipping controls on latent recovery.** Noise alone can recover `~3/4` of dark memories on small models and outliers can carry `48%–98%` of squared norm (`NG-REC-74`).
3. **Never equate model self-reports or user-prompt probes with assistant treatment.** Separate user-word (`45%–73%`) and template-token (`27%–46%`) signals from assistant behavioral outputs (`<= 14%`, `NG-REC-75`).
4. **Never deploy high-CKA probes or peak-similarity layers without causal intervention.** Value dilemmas keep `0.73–0.92` CKA at `+5.7 pp` functional lift and peak-similarity layers can drop `41% -> 4.5%` (`NG-REC-76`).
5. **Test middle-layer bands before concluding transfer failed at a single layer.** Single layers stall where middle-layer bands (`Meyer`) or cross-paradigm alignments (`Ng` RWKV-7→Llama) retain signal (`U2`).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Worked deterministic witnesses verify exact AUROC invariance, set-difference algebra, and `M_5 = 32 > 20` Ville math only; `U1-U5` await execution.
