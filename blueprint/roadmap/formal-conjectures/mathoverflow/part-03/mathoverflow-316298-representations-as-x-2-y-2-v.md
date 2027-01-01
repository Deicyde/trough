---
declaration: theorem
origin: cited
lean: Mathoverflow316298.mathoverflow_316298, Mathoverflow316298.mathoverflow_316298.variants.prime
statement: formalized
---

# Mathoverflow 316298: Representations as $x^2+y^2+\varphi(z^2)$

> Let $\varphi$ be Euler's totient function. Zhi-Wei Sun asked whether every positive integer
> $n$ can be written as $x^2+y^2+\varphi(z^2)$ with nonnegative integers $x,y$ and a positive
> integer $z$. He also conjectured a stronger version in which $x\le y$ and at least one of
> $y$ and $z$ is prime, for every $n>1$.
>
> *References:*
> - [mathoverflow/316298](https://mathoverflow.net/questions/316298).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [OEIS A262311](https://oeis.org/A262311).

*Quoted from [FormalConjectures/Mathoverflow/316298.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/316298.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow316298.mathoverflow_316298`

Open: stated without proof.

> Can every positive integer $n$ be written as $x^2+y^2+\varphi(z^2)$ with
> $x,y\ge 0$ and $z>0$?

```lean
theorem mathoverflow_316298 :
    ∀ n : ℕ, 0 < n → ∃ x y z : ℕ, 0 < z ∧
      n = x ^ 2 + y ^ 2 + Nat.totient (z ^ 2)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/316298.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/316298.lean#L42).

## `Mathoverflow316298.mathoverflow_316298.variants.prime`

Open: stated without proof.

> Every integer $n>1$ can be written as $x^2+y^2+\varphi(z^2)$ with $0\le x\le y$,
> $z>0$, and $y$ or $z$ prime.

```lean
theorem mathoverflow_316298.variants.prime :
    ∀ n : ℕ, 1 < n → ∃ x y z : ℕ, x ≤ y ∧ 0 < z ∧ (y.Prime ∨ z.Prime) ∧
      n = x ^ 2 + y ^ 2 + Nat.totient (z ^ 2)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/316298.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/316298.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/316298.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/316298.lean)
- [mathoverflow/316298](https://mathoverflow.net/questions/316298)
