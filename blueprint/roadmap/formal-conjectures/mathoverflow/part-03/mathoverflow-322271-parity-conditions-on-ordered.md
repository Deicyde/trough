---
declaration: theorem
origin: cited
lean: Mathoverflow322271.mathoverflow_322271, Mathoverflow322271.mathoverflow_322271.variants.middle, Mathoverflow322271.mathoverflow_322271.variants.largest
statement: formalized
---

# Mathoverflow 322271: Parity conditions on ordered representations as sums of three squares

> Zhi-Wei Sun conjectured in 2009 that every sufficiently large integer congruent to $1$ or $2$
> modulo $4$ is a sum of three squares whose ordered nonnegative roots have a prescribed one of
> the same parity as the integer.
>
> *References:*
> - [mathoverflow/322271](https://mathoverflow.net/questions/322271).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).

*Quoted from [FormalConjectures/Mathoverflow/322271.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/322271.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 open.

## `Mathoverflow322271.mathoverflow_322271`

Open: stated without proof.

> Every integer $n>14617$ with $n\equiv 1,2\pmod 4$ can be written as
> $n=x_1^2+x_2^2+x_3^2$ with natural numbers $x_1\le x_2\le x_3$ and $x_1\equiv n\pmod 2$.

```lean
theorem mathoverflow_322271 :
    ∀ n : ℕ, 14617 < n → (n % 4 = 1 ∨ n % 4 = 2) →
      ∃ x₁ x₂ x₃ : ℕ, x₁ ≤ x₂ ∧ x₂ ≤ x₃ ∧ n = x₁ ^ 2 + x₂ ^ 2 + x₃ ^ 2 ∧
        x₁ % 2 = n % 2
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/322271.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/322271.lean#L40).

## `Mathoverflow322271.mathoverflow_322271.variants.middle`

Open: stated without proof.

> Every integer $n>15618$ with $n\equiv 1,2\pmod 4$ can be written as
> $n=x_1^2+x_2^2+x_3^2$ with natural numbers $x_1\le x_2\le x_3$ and $x_2\equiv n\pmod 2$.

```lean
theorem mathoverflow_322271.variants.middle :
    ∀ n : ℕ, 15618 < n → (n % 4 = 1 ∨ n % 4 = 2) →
      ∃ x₁ x₂ x₃ : ℕ, x₁ ≤ x₂ ∧ x₂ ≤ x₃ ∧ n = x₁ ^ 2 + x₂ ^ 2 + x₃ ^ 2 ∧
        x₂ % 2 = n % 2
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/322271.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/322271.lean#L49).

## `Mathoverflow322271.mathoverflow_322271.variants.largest`

Open: stated without proof.

> Every integer $n>25582$ with $n\equiv 1,2\pmod 4$ can be written as
> $n=x_1^2+x_2^2+x_3^2$ with natural numbers $x_1\le x_2\le x_3$ and $x_3\equiv n\pmod 2$.

```lean
theorem mathoverflow_322271.variants.largest :
    ∀ n : ℕ, 25582 < n → (n % 4 = 1 ∨ n % 4 = 2) →
      ∃ x₁ x₂ x₃ : ℕ, x₁ ≤ x₂ ∧ x₂ ≤ x₃ ∧ n = x₁ ^ 2 + x₂ ^ 2 + x₃ ^ 2 ∧
        x₃ % 2 = n % 2
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/322271.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/322271.lean#L58).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/322271.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/322271.lean)
- [mathoverflow/322271](https://mathoverflow.net/questions/322271)
