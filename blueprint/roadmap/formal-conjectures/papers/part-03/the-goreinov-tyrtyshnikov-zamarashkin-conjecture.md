---
declaration: theorem
origin: cited
lean: GoreinovTyrtyshnikovZamarashkin.submatrix_inverse_bound, GoreinovTyrtyshnikovZamarashkin.one_column
statement: formalized
---

# The Goreinov–Tyrtyshnikov–Zamarashkin conjecture

> S. A. Goreinov, E. E. Tyrtyshnikov and N. L. Zamarashkin,
> [*A theory of pseudoskeleton approximations*](https://doi.org/10.1016/S0024-3795(96)00301-1).
> The authors also state the conjecture on [page 2 of *Pseudo-Skeleton Approximations*](https://www.inm.ras.ru/wp-content/uploads/library/Comp-Tech/psa-dan.pdf#page=2).

*Quoted from [FormalConjectures/Paper/GoreinovTyrtyshnikovZamarashkin.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/GoreinovTyrtyshnikovZamarashkin.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 textbook result.

## `GoreinovTyrtyshnikovZamarashkin.submatrix_inverse_bound`

Open: stated without proof.

> Every real $n \times r$ matrix with orthonormal columns, $1 \le r < n$, has an
> invertible $r \times r$ row submatrix whose inverse has spectral norm at most $\sqrt n$.

```lean
theorem submatrix_inverse_bound {n r : ℕ} (hr : 0 < r) (hrn : r < n)
    (U : Matrix (Fin n) (Fin r) ℝ) (hU : U.transpose * U = 1) :
    HasSubmatrixWithBoundedInverse U
```

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [65 Numerical analysis](../../by-subject/part-02/65-numerical-analysis/README.md). Declared in [FormalConjectures/Paper/GoreinovTyrtyshnikovZamarashkin.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/GoreinovTyrtyshnikovZamarashkin.lean#L44).

## `GoreinovTyrtyshnikovZamarashkin.one_column`

Textbook result, proved here.

> For a single unit column, some entry has absolute value at least $1/\sqrt n$.

```lean
theorem one_column {n : ℕ} (hn : 0 < n) (U : Matrix (Fin n) (Fin 1) ℝ)
    (hU : U.transpose * U = 1) : HasSubmatrixWithBoundedInverse U
```

Category `textbook`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Paper/GoreinovTyrtyshnikovZamarashkin.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/GoreinovTyrtyshnikovZamarashkin.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/GoreinovTyrtyshnikovZamarashkin.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/GoreinovTyrtyshnikovZamarashkin.lean)
