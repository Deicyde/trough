---
declaration: theorem
origin: cited
lean: SoS.Derives.neg_le_apply, SoS.exists_ne_zero_isSumSq_mul_self_mul, SoS.Derives.putinar
statement: formalized
proof: formalized
---

# Degree- and size-bounded sum-of-squares proofs

> Develops a calculus of sum-of-squares proofs over real multivariate polynomials, with degree, width, and size bounds and exact and approximate soundness for pseudo-expectations. Includes applications to polynomial inequalities, real algebra, analysis of Boolean functions, and probability.

*Quoted from the card [LeanPool/projects/sum-of-squares.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/sum-of-squares.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`SoS.Derives.neg_le_apply`](https://leanpool.github.io/lean-pool/LeanPool/SumOfSquares/Soundness.html#SoS.Derives.neg_le_apply) (theorem; a main declaration), declared in [LeanPool/SumOfSquares/Soundness.lean, line 156](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/SumOfSquares/Soundness.lean#L156): “For η ≥ 0, a degree-ℓ pseudo-expectation gives a value at least −ηZ to a polynomial with a certificate of degree at most ℓ and size at most Z from the same constraint system. For every sum of squares times a product of distinct inequality constraints whose factor degrees sum to at most ℓ, the pseudo-expectation must give a value at least −η times the product of the factors' coefficient ℓ₂ norms. For every polynomial times an equality constraint whose factor degrees sum to at most ℓ, η times the product of the two coefficient ℓ₂ norms must bound the absolute value.” Its source, as the card gives it: “Sum of Squares in Lean, Pseudo-expectations, Soundness.”
- [`SoS.exists_ne_zero_isSumSq_mul_self_mul`](https://leanpool.github.io/lean-pool/LeanPool/SumOfSquares/Toolkit/Nonnegativity/Artin.html#SoS.exists_ne_zero_isSumSq_mul_self_mul) (theorem; a main declaration), declared in [LeanPool/SumOfSquares/Toolkit/Nonnegativity/Artin.lean, line 134](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/SumOfSquares/Toolkit/Nonnegativity/Artin.lean#L134): “A real polynomial in finitely many variables that is nonnegative at every real input becomes a sum of squares after multiplication by the square of a nonzero polynomial.” Its source, as the card gives it: “Sum of Squares in Lean, Positivstellensätze, Artin's theorem.”
- [`SoS.Derives.putinar`](https://leanpool.github.io/lean-pool/LeanPool/SumOfSquares/Toolkit/Nonnegativity/Putinar.html#SoS.Derives.putinar) (theorem; a main declaration), declared in [LeanPool/SumOfSquares/Toolkit/Nonnegativity/Putinar.lean, line 61](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/SumOfSquares/Toolkit/Nonnegativity/Putinar.lean#L61): “For a real system in finitely many variables with a width-one ball certificate, a polynomial strictly positive on the feasible set admits a width-one sum-of-squares certificate of some degree and size.” Its source, as the card gives it: “Sum of Squares in Lean, Positivstellensätze, Putinar's Positivstellensatz.”

## Project

- Authors: Rares Buhai.
- Source: *Sum of Squares in Lean: A Reference*, [https://github.com/raresbuhai/sos-lean/blob/13b34721bc0969efa46f814a7f72c2f7605da988/docs/reference.pdf](https://github.com/raresbuhai/sos-lean/blob/13b34721bc0969efa46f814a7f72c2f7605da988/docs/reference.pdf).
- Project repository: [raresbuhai/sos-lean](https://github.com/raresbuhai/sos-lean), at commit [13b34721](https://github.com/raresbuhai/sos-lean/tree/13b34721bc0969efa46f814a7f72c2f7605da988).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 14P10, 90C22, 12D15.
- In Lean Pool: [LeanPool/SumOfSquares](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/SumOfSquares), from the card [LeanPool/projects/sum-of-squares.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/sum-of-squares.yaml).

## Sources

- [Lean Pool at babbe95b: LeanPool/projects/sum-of-squares.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/sum-of-squares.yaml)
- [Lean Pool at babbe95b: LeanPool/SumOfSquares](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/SumOfSquares)
