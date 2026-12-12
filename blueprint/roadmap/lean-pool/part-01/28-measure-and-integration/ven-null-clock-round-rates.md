---
declaration: theorem
origin: cited
lean: VenRateUpper.matching_round_class_rates, VenRateUpper.smooth_round_common_profile_error, VenSplit.split_certificate, VenSplit.split_integral, VenSplit.reading_error, VenMask.sphere_local_masking
statement: formalized
proof: formalized
---

# Matching masking rates for two-layer scans on normalized round area

> Proves matching logarithmic-order bounds for the two-layer observation gap on normalized round area, together with a smooth common-profile upper witness. The rate fixes two positive control strengths and a positive separation scale at most one. The broad class permits two independently chosen profiles with individual integral budgets. The smooth witness uses one ambient-smooth profile at a fixed nonaligned angle, with a pointwise floor and cap. Also proves a calibrated three-read certificate under a supplied projection-moment law and exact finite-menu matching near a nonaligned reference angle.

*Quoted from the card [LeanPool/projects/ven-null-clock-round-rates.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/ven-null-clock-round-rates.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 6 main results, each with its informal statement quoted from the card. The scan finds 6 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`VenRateUpper.matching_round_class_rates`](https://leanpool.github.io/lean-pool/LeanPool/VenNullClockRoundRates/VenRateUpperRoundRates.html#VenRateUpper.matching_round_class_rates) (theorem; a main declaration), declared in [LeanPool/VenNullClockRoundRates/VenRateUpperRoundRates.lean, line 42](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/VenNullClockRoundRates/VenRateUpperRoundRates.lean#L42): “With fixed positive control strengths and separation scale 0 < d ≤ 1, the broad and ambient-smooth class gaps on normalized round area have the same two-sided exp(−Θ(log M log log M)) rate for sufficiently large budget M. The class gap uses the maximum of two absolute layer discrepancies on the full read interval.” Its source, as the card gives it: “C196 v0.3, §5, p. 5, Eqs. (33)–(34)”
- [`VenRateUpper.smooth_round_common_profile_error`](https://leanpool.github.io/lean-pool/LeanPool/VenNullClockRoundRates/VenRateUpperRoundRates.html#VenRateUpper.smooth_round_common_profile_error) (theorem; a main declaration), declared in [LeanPool/VenNullClockRoundRates/VenRateUpperRoundRates.lean, line 23](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/VenNullClockRoundRates/VenRateUpperRoundRates.lean#L23): “At fixed positive control strengths and any fixed nonaligned angle, every sufficiently large budget M admits one smooth profile for both hypotheses, satisfying 2 ≤ w_M ≤ M everywhere and giving error at most exp(−c log M log log M).” Its source, as the card gives it: “C196 v0.3, §5, p. 5, Proposition 5, Eq. (31)”
- [`VenSplit.split_certificate`](https://leanpool.github.io/lean-pool/LeanPool/VenNullClockRoundRates/ThreeRead.html#VenSplit.split_certificate) (theorem; a main declaration), declared in [LeanPool/VenNullClockRoundRates/ThreeRead.lean, line 173](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/VenNullClockRoundRates/ThreeRead.lean#L173): “For a probability measure with the supplied projection-moment law, c² ≤ 1 and t > 0, use one profile w ≥ 1 and integrable reads at (2t, 0), (t, t), and (0, 2t). The theorem proves the explicit split margin, alignment equivalence, and 4ε/8ε decision implications.” Its source, as the card gives it: “C196 v0.3, Theorem 4, p. 4, Eqs. (24)–(28)”
- [`VenSplit.split_integral`](https://leanpool.github.io/lean-pool/LeanPool/VenNullClockRoundRates/ThreeRead.html#VenSplit.split_integral) (theorem; a main declaration), declared in [LeanPool/VenNullClockRoundRates/ThreeRead.lean, line 197](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/VenNullClockRoundRates/ThreeRead.lean#L197): “Under the stated three-read integrability conditions, represents the calibrated split as the shared-profile-weighted integral of the squared difference of the exponential factors.” Its source, as the card gives it: “C196 v0.3, Theorem 4, p. 4, Eq. (27)”
- [`VenSplit.reading_error`](https://leanpool.github.io/lean-pool/LeanPool/VenNullClockRoundRates/ThreeRead.html#VenSplit.reading_error) (theorem; a main declaration), declared in [LeanPool/VenNullClockRoundRates/ThreeRead.lean, line 165](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/VenNullClockRoundRates/ThreeRead.lean#L165): “Three errors bounded in absolute value by ε give split error at most 4ε.” Its source, as the card gives it: “C196 v0.3, Theorem 4, p. 4, Eq. (28)”
- [`VenMask.sphere_local_masking`](https://leanpool.github.io/lean-pool/LeanPool/VenNullClockRoundRates/LocalMask.html#VenMask.sphere_local_masking) (theorem; a main declaration), declared in [LeanPool/VenNullClockRoundRates/LocalMask.lean, line 76](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/VenNullClockRoundRates/LocalMask.lean#L76): “For a finite open-positive measure on the unit sphere, a fixed nonaligned reference angle, a constant reference profile above one, and distinct controls, every sufficiently nearby angle admits an explicit exponential-sum profile above one with all menu reads exactly matched.” Its source, as the card gives it: “C196 v0.3, Proposition 7, p. 6, Eq. (35)”

## Project

- Authors: Mark Gladden.
- Source: [https://github.com/VanGogh7777/c196-lean/blob/4f45e33dc5376b362e13601adee77a0a76358387/paper/C196_v0.3.pdf](https://github.com/VanGogh7777/c196-lean/blob/4f45e33dc5376b362e13601adee77a0a76358387/paper/C196_v0.3.pdf).
- Project repository: [VanGogh7777/c196-lean](https://github.com/VanGogh7777/c196-lean), at commit [f14c11cc](https://github.com/VanGogh7777/c196-lean/tree/f14c11cca549acba4a3fcf832e7af005d2afd8ee).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 28A25, 44A10.
- In Lean Pool: [LeanPool/VenNullClockRoundRates](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/VenNullClockRoundRates), from the card [LeanPool/projects/ven-null-clock-round-rates.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/ven-null-clock-round-rates.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/ven-null-clock-round-rates.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/ven-null-clock-round-rates.yaml)
- [Lean Pool at 96955412: LeanPool/VenNullClockRoundRates](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/VenNullClockRoundRates)
