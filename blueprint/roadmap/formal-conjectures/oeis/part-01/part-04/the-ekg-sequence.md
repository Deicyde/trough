---
declaration: theorem
origin: cited
lean: OeisA64413.above_diagonal_density
statement: formalized
---

# The EKG sequence

> The EKG sequence starts with $1,2$. Each subsequent term is the least unused positive integer
> sharing a factor greater than one with the preceding term. We use the official indexing from
> one and extend the sequence by $a(0)=0$.
>
> *References:*
> - [OEIS A064413](https://oeis.org/A064413)
> - J. C. Lagarias, E. M. Rains and N. J. A. Sloane,
>   [The EKG Sequence](https://arxiv.org/abs/math/0204011)
> - [Official initial terms](https://oeis.org/A064413/b064413.txt)

*Quoted from [FormalConjectures/OEIS/64413.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/64413.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 12 test statements and 4 API statements, counted here but not shown.

## `OeisA64413.above_diagonal_density`

Open: stated without proof.

> OEIS quotes Thomas Ordowski's conjecture:
> "Conjecture: lim #(a_n > n) / n = 1, i.e., #(a_n > n) ~ n."
> Thus $\#\{1\le k\le n : a(k)>k\}/n \to 1$.

```lean
theorem above_diagonal_density :
    Filter.Tendsto (fun n : ℕ => (aboveDiagonalCount n : ℝ) / (n : ℝ))
      Filter.atTop (nhds 1)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/64413.lean, line 167](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/64413.lean#L167).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/64413.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/64413.lean)
- [OEIS A064413](https://oeis.org/A064413)
