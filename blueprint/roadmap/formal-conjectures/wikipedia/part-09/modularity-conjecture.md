---
declaration: theorem
origin: cited
lean: ModularityConjecture.modularity_conjecture
statement: formalized
---

# Modularity conjecture

> The **Modularity conjecture** states that every elliptic curve $E$ over $\mathbb{Q}$ has
> the same $L$-series as a normalised cuspidal eigenform of weight $2$ on $\Gamma_0(N)$
> for some positive integer $N$.
>
> We compare coefficients at every positive index. Mathlib defines `E.LFunction` by an Euler
> product using local minimal Weierstrass equations, including at primes of bad reduction.
> The classical theorem gives a newform of level equal to the conductor of $E$. Here we leave
> the level existential.
>
> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Modularity_theorem)
> - [F. Diamond and J. Shurman, *A First Course in Modular Forms*](https://doi.org/10.1007/978-0-387-27226-9)

*Quoted from [FormalConjectures/Wikipedia/ModularityConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/ModularityConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 1 test statement, counted here but not shown.

## `ModularityConjecture.modularity_conjecture`

Solved: stated here without proof.

> The Modularity Theorem (formerly Shimura-Taniyama-Weil conjecture): every elliptic curve
> over $\mathbb{Q}$ is modular.

```lean
theorem modularity_conjecture (E : WeierstrassCurve ℚ) [E.IsElliptic] : modularityConjecture E
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/ModularityConjecture.lean, line 101](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/ModularityConjecture.lean#L101).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/ModularityConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/ModularityConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Modularity_theorem)
