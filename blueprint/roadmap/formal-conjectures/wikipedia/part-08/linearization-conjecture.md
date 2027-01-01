---
declaration: theorem
origin: cited
lean: LinearizationConjecture.linearization_conjecture, LinearizationConjecture.linearization_conjecture.variants.dim_two, LinearizationConjecture.linearization_conjecture.variants.dim_three
statement: formalized
---

# Linearization conjecture

> The linearization conjecture in dimension $n$ says that every algebraic action of $\mathbb{C}^*$
> on the complex affine space $\mathbb{A}^n$ is linear in some algebraic coordinates on
> $\mathbb{A}^n$. Here a linear action is one of the form
> $t \cdot (x_1, \ldots, x_n) = (t^{a_1} x_1, \ldots, t^{a_n} x_n)$ with $a_i \in \mathbb{Z}$.
>
> The conjecture is known for $n \le 3$ and open for $n \ge 4$. The case $n = 2$ is due to
> Gutwirth [Gu62]. The case $n = 3$ is due to Koras and Russell, and Kaliman and Makar-Limanov
> [KKMR97]. Every connected reductive group other than a torus has an algebraic action on some
> affine space that is not linearizable (Schwarz, Knop; see [LP24]).
>
> *References:*
> - [Wikipedia: Koras–Russell cubic threefold](https://en.wikipedia.org/wiki/Koras%E2%80%93Russell_cubic_threefold)
> - [MathOverflow answer](https://mathoverflow.net/a/80448), which states the conjecture and that
>   it is open for $n > 3$.
> - [Gu62] A. Gutwirth, *The action of an algebraic torus on the affine plane*, Trans. Amer. Math.
>   Soc. 105 (1962), 407–414.
> - [KKMR97] S. Kaliman, M. Koras, L. Makar-Limanov and P. Russell, *$\mathbb{C}^*$-actions on
>   $\mathbb{C}^3$ are linearizable*, Electron. Res. Announc. Amer. Math. Soc. 3 (1997), 63–71.
> - [LP24] A. Liendo and C. Petitjean, *Codimension two torus actions on the affine space*,
>   [arXiv:2411.14645](https://arxiv.org/abs/2411.14645)

*Quoted from [FormalConjectures/Wikipedia/LinearizationConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LinearizationConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open and 2 solved.

## `LinearizationConjecture.linearization_conjecture`

Open: stated without proof.

> **Linearization conjecture.** Every algebraic action of $\mathbb{C}^*$ on $\mathbb{C}^n$ is
> linear in some coordinates of $\mathbb{C}^n$.
>
> The statement uses the graded form `LinearizationProp`. It is known for $n \le 3$ and open for
> $n \ge 4$.

```lean
theorem linearization_conjecture : ∀ n : ℕ, LinearizationProp n
```

Category `research open`; AMS [14 Algebraic geometry](../../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Wikipedia/LinearizationConjecture.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LinearizationConjecture.lean#L74).

## `LinearizationConjecture.linearization_conjecture.variants.dim_two`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000167](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000167).

> The linearization conjecture holds for $n = 2$ [Gu62].

```lean
theorem linearization_conjecture.variants.dim_two : LinearizationProp 2
```

Category `research solved`; AMS [14 Algebraic geometry](../../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Wikipedia/LinearizationConjecture.lean, line 80](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LinearizationConjecture.lean#L80).

## `LinearizationConjecture.linearization_conjecture.variants.dim_three`

Solved: stated here without proof.

> The linearization conjecture holds for $n = 3$ [KKMR97].

```lean
theorem linearization_conjecture.variants.dim_three : LinearizationProp 3
```

Category `research solved`; AMS [14 Algebraic geometry](../../by-subject/part-01/14-algebraic-geometry/README.md). Declared in [FormalConjectures/Wikipedia/LinearizationConjecture.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LinearizationConjecture.lean#L85).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/LinearizationConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LinearizationConjecture.lean)
- [Wikipedia: Koras–Russell cubic threefold](https://en.wikipedia.org/wiki/Koras%E2%80%93Russell_cubic_threefold)
