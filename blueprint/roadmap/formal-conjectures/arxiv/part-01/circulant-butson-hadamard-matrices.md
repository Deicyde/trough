---
declaration: theorem
origin: cited
lean: Arxiv.«1903.07334».circulant_butson_conjecture
statement: formalized
---

# Circulant Butson Hadamard matrices

> A circulant Butson Hadamard matrix of order $n$ has entries among the complex $h$th roots
> of unity and mutually orthogonal rows, each obtained by cyclically shifting the preceding
> row. Do Duc conjectures that such matrices exist exactly when $n\mid h^2$ and $4\mid h$
> whenever $n\equiv 2\pmod 4$.
>
> *Reference:* T. Do Duc,
> [Necessary Conditions for the Existence of Group-Invariant Butson Hadamard Matrices
> and a New Family of Perfect Arrays](https://arxiv.org/abs/1903.07334), Conjecture 3.1.

*Quoted from [FormalConjectures/Arxiv/1903.07334/CirculantButson.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/1903.07334/CirculantButson.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 4 test statements and 1 API statement, counted here but not shown.

## `Arxiv.«1903.07334».circulant_butson_conjecture`

Open: stated without proof.

> Conjecture 3.1. For positive $n,h$, a circulant Butson Hadamard matrix of order $n$
> over the $h$th roots of unity exists if and only if the two divisibility conditions hold.

```lean
theorem circulant_butson_conjecture (n h : ℕ) (hn : 0 < n) (hh : 0 < h) :
    (∃ v : Fin n → ℂ, IsButsonHadamard h (Matrix.circulant v)) ↔ Admissible n h
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Arxiv/1903.07334/CirculantButson.lean, line 101](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/1903.07334/CirculantButson.lean#L101).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/1903.07334/CirculantButson.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/1903.07334/CirculantButson.lean)
- [Necessary Conditions for the Existence of Group-Invariant Butson Hadamard Matrices
and a New Family of Perfect Arrays](https://arxiv.org/abs/1903.07334)
