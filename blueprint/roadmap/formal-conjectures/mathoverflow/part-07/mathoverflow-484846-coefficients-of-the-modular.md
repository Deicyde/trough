---
declaration: theorem
origin: cited
lean: Mathoverflow484846.mathoverflow_484846, Mathoverflow484846.mathoverflow_484846.variants.squares
statement: formalized
---

# Mathoverflow 484846: Coefficients of the modular $j$-function as perfect powers

> Write $j(q)=q^{-1}+\sum_{n\ge 0}c(n)q^n$ for the modular $j$-function. Equivalently,
> $q\,j(q)=E_4(q)^3/\prod_{n\ge 1}(1-q^n)^{24}$, where
> $E_4(q)=1+240\sum_{n\ge 1}\sigma_3(n)q^n$. Zhi-Wei Sun conjectured that no coefficient $c(n)$ is a
> perfect power. The log-concavity and related inequalities in the same question are not included.
>
> *References:*
> - [mathoverflow/484846](https://mathoverflow.net/questions/484846).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [OEIS A000521](https://oeis.org/A000521).
> - [Z. Li, Inequalities for coefficients of $j$](https://arxiv.org/abs/2506.19292).

*Quoted from [FormalConjectures/Mathoverflow/484846.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/484846.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow484846.mathoverflow_484846`

Open: stated without proof.

> Conjecture 1: for every $n\ge 0$, $c(n)$ is not a perfect power $k^e$ with integers
> $k,e\ge 2$.

```lean
theorem mathoverflow_484846 :
    ∀ n : ℕ, ¬ ∃ k e : ℕ, 2 ≤ k ∧ 2 ≤ e ∧ c n = (k : ℤ) ^ e
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/484846.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/484846.lean#L58).

## `Mathoverflow484846.mathoverflow_484846.variants.squares`

Open: stated without proof.

> Question 1: is $c(n)$ never a square, for $n\ge 0$?

```lean
theorem mathoverflow_484846.variants.squares :
    ∀ n : ℕ, ¬ ∃ k : ℤ, c n = k ^ 2
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/484846.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/484846.lean#L64).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/484846.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/484846.lean)
- [mathoverflow/484846](https://mathoverflow.net/questions/484846)
