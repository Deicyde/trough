---
declaration: theorem
origin: cited
lean: FourExponentials.four_exponentials_trdeg_one, FourExponentials.Transcendence.exp_e_or_exp_e_sq_transcendental, FourExponentials.two_algebraically_independent_of_exp_column
statement: formalized
proof: formalized
---

# The four exponentials theorem in transcendence degree one

> Proves the four exponentials theorem in transcendence degree one, due to Waldschmidt (1973) and Brownawell (1974): if λ₁₁, λ₁₂, λ₂₁, λ₂₂ are non-zero complex numbers whose exponentials are algebraic, with λ₁₁ λ₂₂ = λ₁₂ λ₂₁, and the field they generate has transcendence degree at most one over ℚ, then the rows or the columns of the matrix (λᵢⱼ) are linearly dependent over ℚ. Without the hypothesis on the transcendence degree this is the open four exponentials conjecture. The project also solves Schneider's eighth problem, showing that at least one of e^e and e^{e²} is transcendental, and proves Waldschmidt's column theorem: if (x₁, x₂) and (y₁, y₂) are each linearly independent over ℚ and exp(x₁ y₂) and exp(x₂ y₂) are algebraic, two of the eight numbers xᵢ, yⱼ, exp(xᵢ yⱼ) are algebraically independent. The proof is Waldschmidt's of 1973 with the tools of his 1971 paper: Siegel's lemma gives an auxiliary function Σ c(i, j, h) zⁱ e^{(j x₁ + h x₂) z} with many zeros, an extrapolation and a zero count for exponential polynomials show that one of its derivatives does not vanish on the grid, norms down to ℚ(ω) give integer polynomials that are too small at a transcendental ω, and Gel'fond's transcendence criterion, in Waldschmidt's form, makes ω algebraic. Hermite–Lindemann and Schwarz's lemma with prescribed zeros are taken from Tau Ceti.

*Quoted from the card [LeanPool/projects/four-exponentials-trdeg-one.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/four-exponentials-trdeg-one.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`FourExponentials.four_exponentials_trdeg_one`](https://leanpool.github.io/lean-pool/LeanPool/FourExponentials/FourExponentialsTrdegOne.html#FourExponentials.four_exponentials_trdeg_one) (theorem; a main declaration), declared in [LeanPool/FourExponentials/FourExponentialsTrdegOne.lean, line 59](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/FourExponentials/FourExponentialsTrdegOne.lean#L59): “If λ₁₁, λ₁₂, λ₂₁, λ₂₂ are non-zero complex numbers with algebraic exponentials, λ₁₁ λ₂₂ = λ₁₂ λ₂₁, and ℚ[λ₁₁, λ₁₂, λ₂₁, λ₂₂] has transcendence degree at most one over ℚ, then the rows or the columns of the matrix (λᵢⱼ) are linearly dependent over ℚ.” Its source, as the card gives it: “Waldschmidt 1973; Brownawell 1974”
- [`FourExponentials.Transcendence.exp_e_or_exp_e_sq_transcendental`](https://leanpool.github.io/lean-pool/LeanPool/FourExponentials/ExpEOrExpESqTranscendental.html#FourExponentials.Transcendence.exp_e_or_exp_e_sq_transcendental) (theorem; a main declaration), declared in [LeanPool/FourExponentials/ExpEOrExpESqTranscendental.lean, line 95](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/FourExponentials/ExpEOrExpESqTranscendental.lean#L95): “At least one of e^e and e^{e²} is transcendental (Schneider's eighth problem).” Its source, as the card gives it: “Waldschmidt 1973; Brownawell 1974”
- [`FourExponentials.two_algebraically_independent_of_exp_column`](https://leanpool.github.io/lean-pool/LeanPool/FourExponentials/TwoAlgebraicallyIndependentOfExpColumn.html#FourExponentials.two_algebraically_independent_of_exp_column) (theorem; a main declaration), declared in [LeanPool/FourExponentials/TwoAlgebraicallyIndependentOfExpColumn.lean, line 48](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/FourExponentials/TwoAlgebraicallyIndependentOfExpColumn.lean#L48): “If x₁, x₂ and y₁, y₂ are each linearly independent over ℚ and exp(x₁ y₂), exp(x₂ y₂) are algebraic, then two of the eight numbers xᵢ, yⱼ, exp(xᵢ yⱼ) are algebraically independent over ℚ.” Its source, as the card gives it: “Waldschmidt 1973; Brownawell 1974”

## Project

- Authors: Carlo Perassi.
- Source: *Solution du huitième problème de Schneider* by Michel Waldschmidt, M. Waldschmidt, Solution du huitième problème de Schneider, J. Number Theory 5 (1973), 191–202; W. D. Brownawell, The algebraic independence of certain numbers related by the exponential function, J. Number Theory 6 (1974), 22–31; M. Waldschmidt, Indépendance algébrique des valeurs de la fonction exponentielle, Bull. Soc. Math. France 99 (1971), 285–304..
- Project repository: [carlok/four-exponentials-palomar](https://github.com/carlok/four-exponentials-palomar), at commit [54998b27](https://github.com/carlok/four-exponentials-palomar/tree/54998b27ea7a0a385e7e2ba1ee647dde429aacc2).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 11J81, 11J85, 68V20.
- In Lean Pool: [LeanPool/FourExponentials](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/FourExponentials), from the card [LeanPool/projects/four-exponentials-trdeg-one.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/four-exponentials-trdeg-one.yaml).

## Sources

- [Lean Pool at babbe95b: LeanPool/projects/four-exponentials-trdeg-one.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/four-exponentials-trdeg-one.yaml)
- [Lean Pool at babbe95b: LeanPool/FourExponentials](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/FourExponentials)
