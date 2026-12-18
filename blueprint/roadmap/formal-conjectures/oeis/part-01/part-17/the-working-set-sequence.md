---
declaration: theorem
origin: cited
lean: OeisA268755.consecutive_pairs
statement: formalized
---

# The working set sequence

> Start with $a(1)=0$. If $a(n)$ has appeared before, let $m\lt n$ be its most recent previous
> index. Then $a(n+1)$ counts the distinct values among $a(m),\ldots,a(n)$. A first occurrence
> gives $a(n+1)=0$. We extend the sequence by $a(0)=0$.
>
> *References:*
> - [A268755](https://oeis.org/A268755)
> - [A181391](https://oeis.org/A181391) gives the original Van Eck sequence.

*Quoted from [FormalConjectures/OEIS/268755.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/268755.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 11 test statements and 2 API statements, counted here but not shown.

## `OeisA268755.consecutive_pairs`

Open: stated without proof.

> "Conjecture: every pair of nonnegative integers (x,y) other than (1,1) appear as consecutive
> entries (a(i) = x, a(i+1) = y, for some i)."
> — László Kozma, August 9, 2016, [A268755](https://oeis.org/A268755).

```lean
theorem consecutive_pairs :
    ∀ x y : ℕ, (x, y) ≠ (1, 1) → ∃ i ≥ 1, a i = x ∧ a (i + 1) = y
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/268755.lean, line 112](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/268755.lean#L112).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/268755.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/268755.lean)
- [A268755](https://oeis.org/A268755)
