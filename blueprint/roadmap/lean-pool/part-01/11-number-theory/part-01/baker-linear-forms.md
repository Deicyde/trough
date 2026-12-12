---
declaration: theorem
origin: cited
lean: BakerLinearForms.baker_linear_forms_in_logarithms_theorem, BakerLinearForms.Transcendence.baker_number_field_basis, BakerLinearForms.Transcendence.schneider_lang_cartesian
statement: formalized
proof: formalized
---

# Baker's theorem on linear forms in logarithms

> Proves Baker's theorem on linear forms in logarithms (Baker 1967, Part III) in its qualitative form with a constant term: if λ₁, …, λₙ are complex numbers whose exponentials are algebraic, linearly independent over ℚ, and β₀, β₁, …, βₙ are algebraic numbers, not all zero, then β₀ + β₁λ₁ + ⋯ + βₙλₙ ≠ 0; that is, 1, λ₁, …, λₙ are linearly independent over the field of algebraic numbers. No lower bound for the linear form is stated. The proof is not Baker's: it follows the route of Bertrand and Masser (1980) as Waldschmidt writes it in Chapter 4 of Diophantine Approximation on Linear Algebraic Groups (2000), with no zero estimate. The criterion of Schneider–Lang for ℂ^{d₀} × (ℂ^×)^{d₁} with d₀ ≤ 1 and a Cartesian set of points (Corollary 4.2) is proved directly as in §4.6: Siegel's lemma gives an auxiliary function with small values (Proposition 4.10). Cauchy's upper estimate and Liouville's lower estimate force initial grid vanishing. The Cartesian Schwarz estimate (Proposition 4.7), followed by Cauchy's inequality, then bounds the first nonvanishing derivative from above, contradicting Liouville's lower estimate. Applied to the conjugates of a linear form whose coefficients are a basis of a number field, the criterion gives Theorem 4.5, from which Baker's theorem follows as in §4.2.5. Thue–Siegel's lemma, the linear independence of exponential monomials, Hermite interpolation and the ℚ-space of logarithms of algebraic numbers are taken from Tau Ceti. The closest pooled result is LeanPool.StrongSix.M2.waldschmidtTheorem1. This project proves the Cartesian criterion directly by auxiliary-function estimates.

*Quoted from the card [LeanPool/projects/baker-linear-forms.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/baker-linear-forms.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`BakerLinearForms.baker_linear_forms_in_logarithms_theorem`](https://leanpool.github.io/lean-pool/LeanPool/BakerLinearForms/BakerLinearFormsInLogarithms.html#BakerLinearForms.baker_linear_forms_in_logarithms_theorem) (theorem; a main declaration), declared in [LeanPool/BakerLinearForms/BakerLinearFormsInLogarithms.lean, line 40](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/BakerLinearForms/BakerLinearFormsInLogarithms.lean#L40): “If λ₁, …, λₙ are complex numbers whose exponentials are algebraic, linearly independent over ℚ, and β₀, β₁, …, βₙ are algebraic numbers, not all zero, then β₀ + β₁λ₁ + ⋯ + βₙλₙ ≠ 0.” Its source, as the card gives it: “Baker 1967, Part III (doi:10.1112/S0025579300003843); Baker 1975, Theorem 2.1; Waldschmidt 2000, Theorem 1.6”
- [`BakerLinearForms.Transcendence.baker_number_field_basis`](https://leanpool.github.io/lean-pool/LeanPool/BakerLinearForms/BakerNumberFieldBasis.html#BakerLinearForms.Transcendence.baker_number_field_basis) (theorem; a main declaration), declared in [LeanPool/BakerLinearForms/BakerNumberFieldBasis.lean, line 125](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/BakerLinearForms/BakerNumberFieldBasis.lean#L125): “If (βₖ) is a basis over ℚ of a number field K ⊂ ℂ and ℓₖ are complex numbers whose exponentials are algebraic, with ∑ βₖℓₖ algebraic, then every ℓₖ is zero.” Its source, as the card gives it: “Waldschmidt 2000, Theorem 4.5”
- [`BakerLinearForms.Transcendence.schneider_lang_cartesian`](https://leanpool.github.io/lean-pool/LeanPool/BakerLinearForms/SchneiderLangCartesian.html#BakerLinearForms.Transcendence.schneider_lang_cartesian) (theorem; a main declaration), declared in [LeanPool/BakerLinearForms/SchneiderLangCartesian.lean, line 55](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/BakerLinearForms/SchneiderLangCartesian.lean#L55): “Let x₁, …, x\_{d₁} ∈ ℂⁿ have algebraic coordinates and be linearly independent over ℚ, let y₁, …, yₙ be a basis of ℂⁿ, and let d₀ ≤ 1, with the k₀-th coordinate of every yⱼ algebraic when d₀ = 1. If every exp⟨xᵢ, yⱼ⟩ is algebraic, then n ≥ d₀ + d₁ (the criterion of Schneider–Lang for a Cartesian set of points, stated as a contradiction with n < d₀ + d₁).” Its source, as the card gives it: “Waldschmidt 2000, Corollary 4.2 and §4.6”

## Project

- Authors: Carlo Perassi.
- Source: *Linear forms in the logarithms of algebraic numbers I–IV* by Alan Baker, A. Baker, Linear forms in the logarithms of algebraic numbers I–IV, Mathematika 13 (1966), 204–216; 14 (1967), 102–107 and 220–228; 15 (1968), 204–216; A. Baker, Transcendental Number Theory, Cambridge University Press, 1975, Theorem 2.1; M. Waldschmidt, Diophantine Approximation on Linear Algebraic Groups, Grundlehren 326, Springer, 2000, Theorem 1.6 and Chapter 4; D. Bertrand and D. W. Masser, Linear forms in elliptic integrals, Invent. Math. 58 (1980), 283–288..
- Project repository: [carlok/baker-linear-forms-lean](https://github.com/carlok/baker-linear-forms-lean), at commit [8b890437](https://github.com/carlok/baker-linear-forms-lean/tree/8b890437adc97506b57bc3a221251dd6a25a57bc).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 11J86, 11J81, 68V20.
- In Lean Pool: [LeanPool/BakerLinearForms](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/BakerLinearForms), from the card [LeanPool/projects/baker-linear-forms.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/baker-linear-forms.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/baker-linear-forms.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/baker-linear-forms.yaml)
- [Lean Pool at 96955412: LeanPool/BakerLinearForms](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/BakerLinearForms)
