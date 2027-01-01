---
declaration: theorem
origin: cited
lean: Exponentials.four_exponentials_conjecture, Exponentials.two_pow_three_pow_transcendental, Exponentials.sharp_five_exponentials_conjecture
statement: formalized
---

# Exponentials conjectures and theorems

> *Reference:* [Wikipedia](https://en.wikipedia.org/wiki/Four_exponentials_conjecture)
>
> ## Sharp five exponentials conjecture
>
> *References:*
> - M. Waldschmidt, *On the transcendence methods of Gel'fond and Schneider in several variables*,
>   in *New Advances in Transcendence Theory* (Durham, 1986), Cambridge Univ. Press, 1988,
>   pp. 375–398.
> - [Wikipedia: Six exponentials theorem § Sharp six exponentials theorem](https://en.wikipedia.org/wiki/Six_exponentials_theorem#Sharp_six_exponentials_theorem)

*Quoted from [FormalConjectures/Wikipedia/Exponentials.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Exponentials.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 open. It also has 5 test statements, counted here but not shown.

## `Exponentials.four_exponentials_conjecture`

Open: stated without proof.

> **Four exponentials conjecture**
> Let $x_0, x_1$ and $y_0, y_1$ be $\mathbb Q$-linearly independent pairs of complex numbers,
> then some $e^{x_i y_j}$ is transcendental.

```lean
theorem four_exponentials_conjecture (x : Fin 2 → ℂ) (y : Fin 2 → ℂ)
    (h1 : LinearIndependent ℚ x) (h2 : LinearIndependent ℚ y) :
    ∃ i j : Fin 2, Transcendental ℚ (exp (x i * y j))
```

Category `research open`; AMS [33 Special functions](../../by-subject/part-02/33-special-functions/README.md). Declared in [FormalConjectures/Wikipedia/Exponentials.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Exponentials.lean#L46).

## `Exponentials.two_pow_three_pow_transcendental`

Open: stated without proof.

> The four exponential conjecture would imply that for any irrational number $t$,
> at least one of the numbers $2^t$ and $3^t$ is transcendental.

```lean
theorem two_pow_three_pow_transcendental (t : ℝ) (h : Irrational t) :
    Transcendental ℚ (2 ^ t : ℝ) ∨ Transcendental ℚ (3 ^ t : ℝ)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/Exponentials.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Exponentials.lean#L56).

## `Exponentials.sharp_five_exponentials_conjecture`

Open: stated without proof.

> **Sharp five exponentials conjecture** (Waldschmidt, 1988).
>
> Let $x_0, x_1 \in \mathbb{C}$ and $y_0, y_1 \in \mathbb{C}$ be two pairs of complex numbers,
> each linearly independent over $\mathbb{Q}$, and let
> $\alpha, \beta_{00}, \beta_{01}, \beta_{10}, \beta_{11}, \gamma \in \mathbb{C}$ be algebraic
> numbers over $\mathbb{Q}$ with $\gamma \neq 0$. If the five numbers
>
> $$e^{x_i y_j - \beta_{ij}} \quad (i, j \in \{0, 1\}) \qquad\text{and}\qquad e^{\gamma x_1 / x_0 - \alpha}$$
>
> are all algebraic over $\mathbb{Q}$, then $x_i y_j = \beta_{ij}$ for all $i, j \in \{0, 1\}$ and
> $\gamma x_1 = \alpha x_0$.

```lean
theorem sharp_five_exponentials_conjecture
    (x y : Fin 2 → ℂ) (β : Fin 2 → Fin 2 → ℂ) (α γ : ℂ)
    (hx : LinearIndependent ℚ x) (hy : LinearIndependent ℚ y)
    (hβ : ∀ i j, IsAlgebraic ℚ (β i j))
    (hα : IsAlgebraic ℚ α) (hγ : IsAlgebraic ℚ γ) (hγ0 : γ ≠ 0)
    (hexp : ∀ i j, IsAlgebraic ℚ (exp (x i * y j - β i j)))
    (hexp5 : IsAlgebraic ℚ (exp (γ * x 1 / x 0 - α))) :
    (∀ i j, x i * y j = β i j) ∧ γ * x 1 = α * x 0
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [33 Special functions](../../by-subject/part-02/33-special-functions/README.md). Declared in [FormalConjectures/Wikipedia/Exponentials.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Exponentials.lean#L74).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/Exponentials.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Exponentials.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Four_exponentials_conjecture)
