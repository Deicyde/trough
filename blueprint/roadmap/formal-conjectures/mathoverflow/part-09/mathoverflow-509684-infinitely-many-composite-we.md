---
declaration: theorem
origin: cited
lean: Mathoverflow509684.mathoverflow_509684
statement: formalized
---

# Mathoverflow 509684: Infinitely many composite Weiming numbers

> Let $f(n)$ be the number of integers $k$ with $0\le k\le n$ such that $n$ divides
> $\binom{n}{k}$. A positive integer $m$ is a Weiming number if $f(t)\lt f(m)$ for every positive
> integer $t\lt m$. The problem, proposed by zxt, asks to prove that there are infinitely many
> composite Weiming numbers.
>
> *References:*
> - [mathoverflow/509684](https://mathoverflow.net/questions/509684).
> - Asked by [*Lasting Howling*](https://mathoverflow.net/users/151440/lasting-howling).
> - [OEIS A020475](https://oeis.org/A020475).

*Quoted from [FormalConjectures/Mathoverflow/509684.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/509684.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow509684.mathoverflow_509684`

Open: stated without proof.

> There are infinitely many composite Weiming numbers.

```lean
theorem mathoverflow_509684 :
    {m : ℕ | Nat.Composite m ∧ IsWeiming m}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/509684.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/509684.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/509684.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/509684.lean)
- [mathoverflow/509684](https://mathoverflow.net/questions/509684)
