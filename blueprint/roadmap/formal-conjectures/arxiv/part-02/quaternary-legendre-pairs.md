---
declaration: theorem
origin: cited
lean: Arxiv.«2212.10953».quaternary_legendre_conjecture
statement: formalized
---

# Quaternary Legendre pairs

> Two words over $\{1,-1,i,-i\}$ form a quaternary Legendre pair if their periodic
> autocorrelations sum to $-2$ at each nonzero cyclic shift. Kotsireas and Winterhof
> conjecture that such a pair exists at every positive even length.
>
> *References:*
> - I. S. Kotsireas and A. Winterhof,
>   [Quaternary Legendre Pairs](https://arxiv.org/abs/2212.10953), pp. 1–3.
> - J. Jedwab and T. Pender,
>   [Two Constructions of Quaternary Legendre Pairs of Even Length](https://arxiv.org/abs/2408.08472),
>   Conjecture 1.

*Quoted from [FormalConjectures/Arxiv/2212.10953/QuaternaryLegendrePairs.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2212.10953/QuaternaryLegendrePairs.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 4 test statements, counted here but not shown.

## `Arxiv.«2212.10953».quaternary_legendre_conjecture`

Open: stated without proof.

> Kotsireas and Winterhof conjecture that every positive even length admits a
> quaternary Legendre pair. See also Conjecture 1 of Jedwab and Pender.

```lean
theorem quaternary_legendre_conjecture (N : ℕ) (hN : 1 ≤ N) :
    ∃ a b : Fin (2 * N) → ℂ, IsQuaternaryLegendrePair a b
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Arxiv/2212.10953/QuaternaryLegendrePairs.lean, line 99](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2212.10953/QuaternaryLegendrePairs.lean#L99).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2212.10953/QuaternaryLegendrePairs.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2212.10953/QuaternaryLegendrePairs.lean)
- [Quaternary Legendre Pairs](https://arxiv.org/abs/2212.10953)
