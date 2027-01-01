---
declaration: theorem
origin: cited
lean: HarlevJohnsonLim.boundary_conjecture
statement: formalized
---

# The boundary conjecture for doubly stochastic matrices

> A. Harlev, C. R. Johnson and D. Lim, *The Doubly Stochastic Single Eigenvalue Problem:
> A Computational Approach*, [Conjecture 2.7](https://arxiv.org/pdf/1908.03647#page=4).

*Quoted from [FormalConjectures/Arxiv/1908.03647/BoundaryConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1908.03647/BoundaryConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `HarlevJohnsonLim.boundary_conjecture`

Open: stated without proof.

> Every boundary point of $DS_n$ is an eigenvalue of a convex combination of at most two
> permutation matrices of order $n$.

```lean
theorem boundary_conjecture (n : ℕ) (hn : 0 < n) {z : ℂ} (hz : z ∈ frontier (eigenvalueRegion n)) :
    ∃ (σ τ : Equiv.Perm (Fin n)) (t : ℝ), t ∈ Set.Icc 0 1 ∧
      z ∈ spectrum ℂ (t • σ.permMatrix ℂ + (1 - t) • τ.permMatrix ℂ)
```

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Arxiv/1908.03647/BoundaryConjecture.lean, line 38](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1908.03647/BoundaryConjecture.lean#L38).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/1908.03647/BoundaryConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1908.03647/BoundaryConjecture.lean)
