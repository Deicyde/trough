---
declaration: theorem
origin: cited
lean: LeanPool.FourierDecayInterval.norm_integral_mul_cexp_le_of_contDiffOn, LeanPool.FourierDecayInterval.norm_integral_mul_cexp_le_of_lipschitzOn
statement: formalized
proof: formalized
---

# Fourier decay on a compact interval

> Proves two integration-by-parts decay estimates, with explicit constants, for the Fourier integral of a real-valued function h on a compact interval [a, b], at every nonzero real frequency ω. If h is Lipschitz on [a, b], the integral is O(1/|ω|). If a < b, h is C^p on [a, b], its p-th derivative within [a, b] is Lipschitz, and its derivatives within [a, b] of order below p vanish at both ends, the integral is O(|ω|^-(p+1)). The whole-line Fourier decay estimates in Mathlib and Tau Ceti require global derivatives. For p ≥ 1, the zero extension need not be C^p when the p-th derivative does not vanish at an endpoint.

*Quoted from the card [LeanPool/projects/fourier-decay-interval.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/fourier-decay-interval.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LeanPool.FourierDecayInterval.norm_integral_mul_cexp_le_of_contDiffOn`](https://leanpool.github.io/lean-pool/LeanPool/FourierDecayInterval.html#LeanPool.FourierDecayInterval.norm_integral_mul_cexp_le_of_contDiffOn) (theorem; a main declaration), declared in [LeanPool/FourierDecayInterval.lean, line 239](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/FourierDecayInterval.lean#L239): “Let a < b and let h be a real-valued function that is C^p on [a, b]. Take the derivatives of h within [a, b], so that at a and b they are one-sided. If the p-th derivative is K-Lipschitz on [a, b] and the derivatives of order below p vanish at a and b, then for every nonzero real frequency ω the integral of h(y) e^{iωy} over [a, b] has norm at most 2 (|h^(p)(a)| + |h^(p)(b)| + K (b - a)) / |ω|^(p+1).” Its source, as the card gives it: “Adapted from Katznelson, Chapter I, Section 4 (Fourier coefficients of smooth periodic functions are O(|n|^-k)), transferred to a compact interval with endpoint terms”
- [`LeanPool.FourierDecayInterval.norm_integral_mul_cexp_le_of_lipschitzOn`](https://leanpool.github.io/lean-pool/LeanPool/FourierDecayInterval.html#LeanPool.FourierDecayInterval.norm_integral_mul_cexp_le_of_lipschitzOn) (theorem; a main declaration), declared in [LeanPool/FourierDecayInterval.lean, line 136](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/FourierDecayInterval.lean#L136): “Let a ≤ b and let h be a real-valued function that is K-Lipschitz on [a, b]. Then for every nonzero real frequency ω the integral of h(y) e^{iωy} over [a, b] has norm at most 2 (|h(a)| + |h(b)| + K (b - a)) / |ω|, by one integration by parts for absolutely continuous functions.” Its source, as the card gives it: “Adapted from Katznelson, Chapter I, Section 4 (Fourier coefficients of periodic functions of bounded variation are O(1/|n|)), transferred to a compact interval with endpoint terms”

## Project

- Authors: Michel Hua.
- Source: *An Introduction to Harmonic Analysis* by Yitzhak Katznelson, [doi:10.1017/CBO9781139165372](https://doi.org/10.1017/CBO9781139165372).
- Mathematical source, as the card gives it: “Adapted from Y. Katznelson, An Introduction to Harmonic Analysis, 3rd ed., Cambridge University Press, 2004, doi:10.1017/CBO9781139165372, Chapter I, Section 4 (the order of magnitude of Fourier coefficients), where integration by parts bounds the Fourier coefficients of periodic functions on the circle: O(1/|n|) under bounded variation and O(|n|^-k) for smoother functions. The results here are adaptations to the Fourier integral over a compact interval at a real frequency, where the endpoint terms do not cancel and appear in the constants; they are not stated in the book.”
- Project repository: [mycaule/lean-pool](https://github.com/mycaule/lean-pool).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 42A38, 42A16, 26A46.
- In Lean Pool: [LeanPool/FourierDecayInterval](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/FourierDecayInterval), from the card [LeanPool/projects/fourier-decay-interval.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/fourier-decay-interval.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/fourier-decay-interval.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/fourier-decay-interval.yaml)
- [Lean Pool at 8288221d: LeanPool/FourierDecayInterval](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/FourierDecayInterval)
