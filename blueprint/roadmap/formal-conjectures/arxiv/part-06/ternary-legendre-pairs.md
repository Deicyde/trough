---
declaration: theorem
origin: cited
lean: Arxiv.«2611.31067».ternary_legendre_conjecture
statement: formalized
---

# Ternary Legendre pairs

> A ternary Legendre pair consists of two words over the complex cube roots of unity whose
> periodic autocorrelations sum to $-2$ at each nonzero shift. Kotsireas, Liu and Winterhof
> conjecture that such pairs exist at every length $\ell\equiv -1\pmod 3$.
>
> *Reference:* I. S. Kotsireas, H. Liu and A. Winterhof,
> [$k$-ary Legendre pairs](https://arxiv.org/abs/2611.31067), equation (1) and Conjecture 10.

*Quoted from [FormalConjectures/Arxiv/2611.31067/TernaryLegendre.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.31067/TernaryLegendre.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 3 test statements and 1 API statement, counted here but not shown.

## `Arxiv.«2611.31067».ternary_legendre_conjecture`

Open: stated without proof.

> Conjecture 10. Ternary Legendre pairs exist at every length $\ell\equiv -1\pmod 3$.

```lean
theorem ternary_legendre_conjecture (ℓ : ℕ) (hℓ : ℓ % 3 = 2) :
    ∃ a b : Fin ℓ → ℂ, IsTernaryLegendrePair a b
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Arxiv/2611.31067/TernaryLegendre.lean, line 99](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.31067/TernaryLegendre.lean#L99).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2611.31067/TernaryLegendre.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.31067/TernaryLegendre.lean)
- [$k$-ary Legendre pairs](https://arxiv.org/abs/2611.31067)
