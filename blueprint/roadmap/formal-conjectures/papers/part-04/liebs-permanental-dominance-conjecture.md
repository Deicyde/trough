---
declaration: theorem
origin: cited
lean: LiebPermanentalDominance.permanental_dominance
statement: formalized
---

# Lieb's permanental dominance conjecture

> Elliott H. Lieb proposed Conjecture α in 1966. For matrices of order four, Zeng proved
> the inequality for every subgroup and every irreducible character.
>
> *References:*
> * [E. H. Lieb, *Proofs of some Conjectures on Permanents*, p. 127](https://iumj.s3-us-west-2.amazonaws.com/abstracts/16008_abs.pdf)
> * [I. M. Wanless, *Lieb's permanental dominance conjecture*, Conjecture 1](https://arxiv.org/abs/2202.01867)
> * [S. Zeng, *The General Subgroup Permanental-Dominance Conjecture in Order Four*, Theorem 1.1](https://arxiv.org/abs/2608.21749)
> * [Open Problems in Numerical Linear Algebra, MI-11](https://github.com/ajt60gaibb/OpenProblemsInNLA/tree/main/matrix-inequalities-and-norms/MI-11)

*Quoted from [FormalConjectures/Paper/LiebPermanentalDominance.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/LiebPermanentalDominance.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 API statement, counted here but not shown.

## `LiebPermanentalDominance.permanental_dominance`

Open: stated without proof.

> Lieb conjectured that the permanent of a Hermitian positive semidefinite matrix dominates
> the normalized generalized matrix function for every subgroup and every nonzero representation.
> Both sides are real on these matrices.

```lean
theorem permanental_dominance (n : ℕ) (hn : 0 < n) (A : Matrix (Fin n) (Fin n) ℂ)
    (hA : A.PosSemidef) (G : Subgroup (Equiv.Perm (Fin n))) (V : FDRep ℂ G) [Nontrivial V] :
    A.generalizedMatrixFunction V.character / V.character 1 ≤ A.permanent
```

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Paper/LiebPermanentalDominance.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/LiebPermanentalDominance.lean#L55).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/LiebPermanentalDominance.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/LiebPermanentalDominance.lean)
- [E. H. Lieb, *Proofs of some Conjectures on Permanents*, p. 127](https://iumj.s3-us-west-2.amazonaws.com/abstracts/16008_abs.pdf)
