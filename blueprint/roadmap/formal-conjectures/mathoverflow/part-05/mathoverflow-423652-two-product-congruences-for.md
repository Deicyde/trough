---
declaration: theorem
origin: cited
lean: Mathoverflow423652.mathoverflow_423652, Mathoverflow423652.mathoverflow_423652.variants.second
statement: formalized
---

# Mathoverflow 423652: Two product congruences for primes congruent to one modulo eight

> Zhi-Wei Sun posed two conjectures for primes $p\equiv 1\pmod 8$. For integers $a,b,c$, let
> $T_p(a,b,c)$ be the product of $ai^2+bij+cj^2$ over all $1\le i,j\le(p-1)/2$ for which
> $p$ does not divide this value.
>
> The first conjecture states that $T_p(1,6,1)\equiv T_p(1,-6,1)\equiv -2^{(p-1)/4}\pmod p$.
> The second states that if $p=x^2+2y^2$ with $x,y\in\mathbb Z$ and $x\equiv 1\pmod 4$, then
> $T_p(1,4,2)\equiv T_p(1,-4,2)\equiv (-1)^{(x+3)/4}2^{(p-1)/4}\pmod p$.
>
> *References:*
> - [mathoverflow/423652](https://mathoverflow.net/questions/423652).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).

*Quoted from [FormalConjectures/Mathoverflow/423652.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/423652.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow423652.mathoverflow_423652`

Open: stated without proof.

> Sun's conjecture: for every prime $p\equiv 1\pmod 8$, both products for
> $i^2\pm 6ij+j^2$ are congruent to $-2^{(p-1)/4}$ modulo $p$.

```lean
theorem mathoverflow_423652 :
    ∀ p : ℕ, p.Prime → p % 8 = 1 →
      Int.ModEq p (product p 1 6 1) (-(2 ^ ((p - 1) / 4))) ∧
      Int.ModEq p (product p 1 (-6) 1) (-(2 ^ ((p - 1) / 4)))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/423652.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/423652.lean#L51).

## `Mathoverflow423652.mathoverflow_423652.variants.second`

Open: stated without proof.

> Sun's second conjecture: for every prime $p=x^2+2y^2$ with $p\equiv 1\pmod 8$ and
> $x\equiv 1\pmod 4$, both products for $i^2\pm 4ij+2j^2$ are congruent to
> $(-1)^{(x+3)/4}2^{(p-1)/4}$ modulo $p$.

```lean
theorem mathoverflow_423652.variants.second :
    ∀ p : ℕ, p.Prime → p % 8 = 1 →
      ∀ x y : ℤ, (p : ℤ) = x ^ 2 + 2 * y ^ 2 → Int.ModEq 4 x 1 →
        let rhs : ℤ := (-1) ^ ((x + 3) / 4).natAbs * 2 ^ ((p - 1) / 4)
        Int.ModEq p (product p 1 4 2) rhs ∧ Int.ModEq p (product p 1 (-4) 2) rhs
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/423652.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/423652.lean#L61).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/423652.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/423652.lean)
- [mathoverflow/423652](https://mathoverflow.net/questions/423652)
