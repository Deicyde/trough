---
declaration: theorem
origin: cited
lean: Mathoverflow346842.mathoverflow_346842
statement: formalized
---

# Mathoverflow 346842

> Is every finite-order matrix in $\mathrm{GL}(n,\mathbb{Z})$ conjugate in
> $\mathrm{GL}(n,\mathbb{Z})$ to a matrix whose entries all lie in $\{-1,0,1\}$?
>
> The answer is affirmative for $n \le 4$.
>
> *References:*
> - [mathoverflow/346842](https://mathoverflow.net/questions/346842), asked by user
>   [*Qfwfq*](https://mathoverflow.net/users/4721/qfwfq).
> - Qingjie Yang, *Conjugacy classes of torsion in $\mathrm{GL}_N(\mathbb{Z})$*,
>   Electron. J. Linear Algebra 30 (2015), 478–493.

*Quoted from [FormalConjectures/Mathoverflow/346842.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/346842.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow346842.mathoverflow_346842`

Open: stated without proof.

> For every $n \ge 1$ and every $A \in \mathrm{GL}(n,\mathbb{Z})$ with $A^k = 1$ for some
> $k \ge 1$, is $A$ conjugate in $\mathrm{GL}(n,\mathbb{Z})$ to a matrix with entries in
> $\{-1,0,1\}$?

```lean
theorem mathoverflow_346842 :
    ∀ n : ℕ, 0 < n → ∀ A : Matrix.GeneralLinearGroup (Fin n) ℤ,
      (∃ k : ℕ, 0 < k ∧ A ^ k = 1) →
        ∃ g : Matrix.GeneralLinearGroup (Fin n) ℤ,
          ∀ i j : Fin n,
            ((g * A * g⁻¹ : Matrix.GeneralLinearGroup (Fin n) ℤ) :
              Matrix (Fin n) (Fin n) ℤ) i j ∈ ({-1, 0, 1} : Set ℤ)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Mathoverflow/346842.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/346842.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/346842.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/346842.lean)
- [mathoverflow/346842](https://mathoverflow.net/questions/346842)
