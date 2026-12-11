---
declaration: theorem
origin: cited
lean: Hadamard.HadamardConjecture, Hadamard.HadamardConjecture.variants.first_cases, Hadamard.HadamardConjecture.variants.«167»
statement: formalized
---

# Hadamard's conjecture

> *References:*
>  - [Wikipedia](https://en.wikipedia.org/wiki/Hadamard_matrix#Hadamard_conjecture)
>  - [Tao's optimization constant 23a](https://teorth.github.io/optimizationproblems/constants/23a.html)
>  - [Résolution d'une question relative aux déterminants](https://gallica.bnf.fr/ark:/12148/bpt6k486252g/f400.image.r) by *Jacques Hadamard*,  Bull. des sciences math., p.245, 1893

*Quoted from [FormalConjectures/Wikipedia/Hadamard.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Hadamard.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open and 2 solved. It also has 3 test statements, counted here but not shown.

## `Hadamard.HadamardConjecture`

Open: stated without proof.

> There exists a Hadamard matrix for all $n = 4k$.

```lean
theorem HadamardConjecture (k : ℕ) : ∃ M, IsHadamard (n := 4 * k) M
```

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Wikipedia/Hadamard.lean, line 153](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Hadamard.lean#L153).

## `Hadamard.HadamardConjecture.variants.first_cases`

Solved: stated here without proof.

> For all $k ≤ 166$, it is known there that there is a Hadamard matrix of size $4 * k$.
> So `hadamardConstant` is at least $668$.

```lean
theorem HadamardConjecture.variants.first_cases : 668 ≤ hadamardConstant
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Wikipedia/Hadamard.lean, line 204](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Hadamard.lean#L204).

## `Hadamard.HadamardConjecture.variants.«167»`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-08-17-000002&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-08-17-000002&version=1).

> There exists a Hadamard matrix of order $668 = 4 * 167$, so `hadamardConstant` is larger
> than $668$.
>
> See the [order-668 construction](https://x.com/__alpoge__/status/2087504785952182273)
> by Levent Alpöge et al. (2026).

```lean
theorem HadamardConjecture.variants.«167» : 668 < hadamardConstant
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Wikipedia/Hadamard.lean, line 216](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Hadamard.lean#L216).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/Hadamard.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Hadamard.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Hadamard_matrix#Hadamard_conjecture)
