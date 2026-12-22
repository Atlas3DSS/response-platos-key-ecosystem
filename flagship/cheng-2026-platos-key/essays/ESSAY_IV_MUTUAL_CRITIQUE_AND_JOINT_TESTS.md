# Essay IV: Mutual Critique & Pre-Registered Joint Tests U1-U5 (`PK-001`)

**Mirrors:** Mutual Critique & Stage-0 Prereg · **Links:** [L0](../layers/L0_elevator.md) · [PREREG](../prereg/PREREG_CHENG2026_PLATOS_KEY_DELTA.json)

## Attention Strip (115 words)

Applying M97 symmetrically exposes reciprocal limits in Stanford Hazy Research's Plato's Key (2026) and Atlas's public geometry and falsification repositories. Plato's Key relies on s_rms radial-shell restoration where norm-rescaled Relative-Rep, MLP, and Ridge outperform orthogonal Procrustes on 84 to 90 pairs, suffers 15.73 pp directional asymmetry and 4.44x similarity-selection collapse, decays -78.70% over four disjoint hops, and trails within-model patching by -2.69 pp on clean unseen-answer dark memories. Symmetrically, Atlas's local-tangent hub leaves live cross-family logit steering unverified ([00]), passed 0/4 global collars, drops OOD (91.0% to 65.28%), and trails global Procrustes on flat W10-11M English mazes (96.67% vs 97.92%). Five Stage-0 gates (U1-U5) settle both.

---

## 1. Symmetric Critique Summary (Zero Exemption for Moderns, Ancestors, or Atlas)

1. **Amplitude vs Angle (`NG-REC-61`).** *Plato's Key* proves RMSNorm radial-shell conservation beats Schönemann–Carroll MSE scaling on `131/132` pairs (breaking a naive classical assumption on modern silicon!), yet once rescaled, non-orthogonal baselines (`Relative-Rep`, `MLP`, `Ridge`) beat orthogonal Procrustes on `84–90/132` pairs; symmetrically, Atlas `Wall 5` adapter sums turn positive at `Qwen K=2 (+0.07489)` / `Llama K=3 (+0.07265)` and hit `K=12` `+12.62598 nats` (`Qwen`, `erank 11.807`) vs `+3.62951 nats` (`Llama`, `erank 11.927`), while `BRINE-12` loses `48.65%` rel-L2 without `+log(k)`.
2. **Global Rank vs Local Chart Variance (`NG-REC-62`).** Global PCA stalls at `16.06%` (`r = 64`), needing `r = 256..512`, and `r = 1,536` GPA beats validation-selected pairwise on only `33/132` pairs; symmetrically, Atlas's `k = 64` local hub drops `91.0% -> 65.28%` OOD (`GH3`), hits `7/12` on hybrids (`SA3`), suffers `Wall 2` rank-4 tear `0.6250` (`N_k = 128`) -> `0.2812` (`N_k = 512`), and on `W10-11M` flat English text (`N = 100` anchors, `20` mazes/`10` unseen) under-sampled `k = 20` local (`96.67%`) trails global Procrustes (`97.92%`).
3. **Sufficiency & Disjoint Holonomy (`NG-REC-63`).** `Procrustes dist` (`9.08%`) and `CKA` (`26.61%`) fail causal layer selection while disjoint 4-hop chains collapse `-78.70%`; symmetrically, Atlas's `141/144` retrieval coexists with `0/12` blind `lm_head` injection and `0/4` Wikipedia Ridge collars.
4. **Dark-Memory Controls & Live Steering (`NG-REC-64`).** Clean `unseen_answer_dark` (`9.12%`) trails within-model patching (`11.81%`, `-2.69 pp`); symmetrically, Atlas has not yet closed live cross-family logit steering (`[00]`) on open-ended generation and records `WORLD_1_ALL_FALSE` (`0/6` passed, Brier `0.4717`).

## 2. Pre-Registered Stage-0 Joint Falsification Gates (`U1-U5`)

- **`U1` (Radial-Decoupled Orthogonality Gate — `Sec. 2-3`, `maps.py:296-311` vs `Bridge 3`):** Hold evaluation facts, layer pairs, and exact `s_rms` output norm fixed; compare orthogonal `s_rms R`, norm-rescaled Ridge, and norm-rescaled Relative-Rep across `n in {32, 128, 1024}` disjoint anchors.
  - *Falsifies target if:* Norm-rescaled Ridge/Relative-Rep matches or beats orthogonal `s_rms R` on `>= 50%` of pairs across both small and large anchor budgets (orthogonality adds zero net lift once norm is matched).
  - *Falsifies Atlas if:* `s_rms`-matched global orthogonal `R` matches or beats multi-chart local tangent maps on high-curvature OOD benchmarks (`H_3 >= 1.5`) at equal anchor budgets.
- **`U2` (Itemwise Disjoint Multi-Hop Holonomy & GPA Comparator Gate — `Sec. 4.2 pp. 6-7 + App/Table 5` vs `LTPH Hub`):** Fit direct `A -> C` and 2-to-4-hop composed chains strictly on entity-disjoint anchors; audit itemwise preservation (fraction of direct-correct facts remaining correct through composition) plus model-free identity-reference hub nulls.
  - *Falsifies target if:* 4-hop disjoint retention stays `< 50%` of `k = 1`, itemwise preservation falls `< 90%`, or `r = 1,536` GPA fails to beat validation-selected pairwise on `> 50%` of pairs.
  - *Falsifies Atlas if:* Atlas `O(M)` hub fails to beat model-free identity-reference hubs on disjoint entities or drops `> 10 pp` itemwise preservation at `k = 64/128` INT4.
- **`U3` (Zero-Validation Causal Layer Selection Gate — `Sec. 4.1` vs `Fisher 1922`):** Test gradient/readout-weighted sufficiency selectors without held-out answer tuning against fixed `30%` depth (`35.63%`) and `CKA`/`Procrustes dist`.
  - *Falsifies target if:* Every geometry-only similarity metric continues to trail fixed `30%` depth (`35.63%`) or select `L_B <= 2` on `> 5%` of pairs.
  - *Falsifies Atlas if:* Fisher/readout-weighted local tangent layer selection fails to beat fixed `30%` depth on `>= 75%` of directed pairs.
- **`U4` (Clean Randomized Donor-Exclusive Dark-Memory Gate — `Sec. 4.3 pp. 7-8 + Table 6` vs `Ville 1939`):** Plant randomized counterfactual donor-only facts (never seen by recipient) on clean `different_entity_prompt` templates; require anytime Ville `M_t >= 20` against within-model self-patching, shuffled-donor, and norm-matched noise controls.
  - *Falsifies target if:* Clean `unseen_answer_dark` transfer remains `<=` within-model self-patching (`<= 11.81%`) or fails `M_t >= 20` over shuffled-donor/norm-matched noise controls.
  - *Falsifies Atlas if:* Local tangent patching fails to exceed global Procrustes or shuffled-donor controls on clean donor-exclusive facts.
- **`U5` (Live Cross-Family Logit Steering & Hybrid Architecture Gate — Atlas `[00]` Closure):** Execute blind live BF16/INT4 greedy token steering across both homogeneous Transformers and hybrid pairs (`Gemma-4-E4B` sliding `<->` `Qwen3.5-4B` GatedDeltaNet) on `8,800`-fact Wikidata and `W10-11M` mazes.
  - *Falsifies target if:* Global single-chart *Plato's Key* drops `> 20 pp` retention on sliding-attention `<->` GatedDeltaNet hybrid pairs relative to homogeneous Transformers.
  - *Falsifies Atlas if:* Atlas `local-tangent-procrustes-hub` fails to close `[00]` live cross-family logit steering (`< 40.34%` median raw or `> 1.0 pp` INT4 drop or `< 85%` OOD `emotion -> abstract` under multi-chart atlas).

## What We Cannot Say

- `certifies_zero_unknowns: false`. `U1-U5` are locked at Stage-0 (`M_0 = 1.0`); zero new Wikidata `8,800`-fact live-steering executions have been run inside this response package.
