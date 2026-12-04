---
declaration: theorem
origin: cited
lean: ExpAlpha.theoremA, ExpAlpha.theoremA_cor, ExpAlpha.theoremA_trace_zero, ExpAlpha.theoremA_even, ExpAlpha.nA_eq_of_trace_ne_zero, ExpAlpha.nA_eq_finrank_Ekfun
statement: formalized
proof: formalized
---

# Rational approximations to exponentials of algebraic numbers

> Formalizes the norm-form argument bounding how well the exponential of a nonzero real algebraic number is approximated by rationals. The bound uses the rank of the conjugate subset-sum count vectors and improves in the trace-zero and even-minimal-polynomial cases. The proof develops Wronskian zero estimates for exponential polynomials and a graded approximation argument over the ring of integers of a number field.

*Quoted from the card [LeanPool/projects/exp-alpha-irrationality.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/exp-alpha-irrationality.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 6 main results, each with its informal statement quoted from the card. The scan finds 6 of their declarations in the project's files at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`ExpAlpha.theoremA`](https://leanpool.github.io/lean-pool/LeanPool/ExpAlpha/ThmA5b.html#ExpAlpha.theoremA) (theorem; a main declaration), declared in [LeanPool/ExpAlpha/ThmA5b.lean, line 277](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/ExpAlpha/ThmA5b.lean#L277): “If α is a nonzero real algebraic number of degree d and ε is positive, the error of approximating exp(α) by p/q is bounded below by a positive constant times q to the power −(d nA(α) + ε), uniformly in the integer numerator and positive denominator.” Its source, as the card gives it: “Theorem A, ClaudeLean/ThmA5b.lean at the pinned upstream revision.”
- [`ExpAlpha.theoremA_cor`](https://leanpool.github.io/lean-pool/LeanPool/ExpAlpha/ThmA5b.html#ExpAlpha.theoremA_cor) (theorem; a main declaration), declared in [LeanPool/ExpAlpha/ThmA5b.lean, line 438](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/ExpAlpha/ThmA5b.lean#L438): “The same bound holds with d(d+1) in place of d nA(α).” Its source, as the card gives it: “Corollary to Theorem A, ClaudeLean/ThmA5b.lean at the pinned upstream revision.”
- [`ExpAlpha.theoremA_trace_zero`](https://leanpool.github.io/lean-pool/LeanPool/ExpAlpha/ThmB1.html#ExpAlpha.theoremA_trace_zero) (theorem; a main declaration), declared in [LeanPool/ExpAlpha/ThmB1.lean, line 104](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/ExpAlpha/ThmB1.lean#L104): “When the trace coefficient of the minimal polynomial vanishes, the bound improves to d².” Its source, as the card gives it: “ClaudeLean/ThmB1.lean at the pinned upstream revision.”
- [`ExpAlpha.theoremA_even`](https://leanpool.github.io/lean-pool/LeanPool/ExpAlpha/ThmB3.html#ExpAlpha.theoremA_even) (theorem; a main declaration), declared in [LeanPool/ExpAlpha/ThmB3.lean, line 203](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/ExpAlpha/ThmB3.lean#L203): “When the minimal polynomial is even, the bound improves to d(floor(d/2)+1).” Its source, as the card gives it: “ClaudeLean/ThmB3.lean at the pinned upstream revision.”
- [`ExpAlpha.nA_eq_of_trace_ne_zero`](https://leanpool.github.io/lean-pool/LeanPool/ExpAlpha/ThmB2.html#ExpAlpha.nA_eq_of_trace_ne_zero) (theorem; a main declaration), declared in [LeanPool/ExpAlpha/ThmB2.lean, line 120](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/ExpAlpha/ThmB2.lean#L120): “The conjugate subset-sum count vectors have rank d+1 when the trace coefficient is nonzero.” Its source, as the card gives it: “ClaudeLean/ThmB2.lean at the pinned upstream revision.”
- [`ExpAlpha.nA_eq_finrank_Ekfun`](https://leanpool.github.io/lean-pool/LeanPool/ExpAlpha/ThmB4.html#ExpAlpha.nA_eq_finrank_Ekfun) (theorem; a main declaration), declared in [LeanPool/ExpAlpha/ThmB4.lean, line 200](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/ExpAlpha/ThmB4.lean#L200): “The rational rank of the count vectors equals the complex dimension of the span of the elementary symmetric functions of the exponentiated conjugates, viewed as functions.” Its source, as the card gives it: “ClaudeLean/ThmB4.lean at the pinned upstream revision.”

## Project

- Authors: G. V. Chudnovsky.
- Source: *Rational approximations to e^α, α algebraic: the norm-form method revisited*.
- Project repository: [gvconly/efunctions-lean](https://github.com/gvconly/efunctions-lean), at commit [fb06aa41](https://github.com/gvconly/efunctions-lean/tree/fb06aa4171459cd7ba8cc5e76a6dcaf610cffa09).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 11J82, 11J91.
- In Lean Pool: [LeanPool/ExpAlpha](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/ExpAlpha), from the card [LeanPool/projects/exp-alpha-irrationality.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/exp-alpha-irrationality.yaml).

## Sources

- [Lean Pool at babbe95b: LeanPool/projects/exp-alpha-irrationality.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/exp-alpha-irrationality.yaml)
- [Lean Pool at babbe95b: LeanPool/ExpAlpha](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/ExpAlpha)
