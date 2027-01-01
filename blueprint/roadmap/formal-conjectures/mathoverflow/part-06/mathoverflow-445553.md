---
declaration: theorem
origin: cited
lean: Mathoverflow445553.mathoverflow_445553
statement: formalized
---

# Mathoverflow 445553

> For a positive integer $n=\prod_i p_i^{n_i}$, define
>
> $$F(n)=\prod_i n_i p_i,$$
>
> where the product runs over the distinct prime factors of $n$. Thus $F(1)=1$.
> Consider triples of positive integers $(a,b,c)$ with $\gcd(a,b)=1$, $a+b=c$, and
>
> $$c>F(abc).$$
>
> Since $F(n)\ge\operatorname{rad}(n)$, these form a subset of the $abc$ triples.
> Are there infinitely many such triples?
>
> *References:*
> - [mathoverflow/445553](https://mathoverflow.net/questions/445553), asked by user
>   [*Olivier Rozier*](https://mathoverflow.net/users/71250/olivier-rozier).

*Quoted from [FormalConjectures/Mathoverflow/445553.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/445553.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow445553.mathoverflow_445553`

Open: stated without proof.

> Are there infinitely many triples of coprime positive integers $(a,b,c)$ with $a+b=c$ and
> $c>F(abc)$?

```lean
theorem mathoverflow_445553 :
    {t : ℕ × ℕ × ℕ | 0 < t.1 ∧ 0 < t.2.1 ∧ 0 < t.2.2 ∧ Nat.Coprime t.1 t.2.1 ∧
      t.1 + t.2.1 = t.2.2 ∧ F (t.1 * t.2.1 * t.2.2) < t.2.2}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/445553.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/445553.lean#L47).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/445553.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/445553.lean)
- [mathoverflow/445553](https://mathoverflow.net/questions/445553)
