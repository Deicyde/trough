---
declaration: theorem
origin: cited
lean: Mathoverflow479710.mathoverflow_479710
statement: formalized
---

# Mathoverflow 479710: Existence of the density of ones in the Ehrenfeucht–Mycielski sequence

> The Ehrenfeucht–Mycielski sequence starts with $0$. Each subsequent bit is obtained by finding
> the longest suffix of the current word that occurs earlier in the word (allowing the empty
> suffix), and taking the complement of the bit following the most recent such occurrence.
> It is conjectured that the density of ones is $\frac{1}{2}$. This file asks the weaker question
> of whether the density exists.
>
> *References:*
> - [mathoverflow/479710](https://mathoverflow.net/questions/479710).
> - [OEIS A038219](https://oeis.org/A038219).
> - [Wikipedia](https://en.wikipedia.org/wiki/Ehrenfeucht%E2%80%93Mycielski_sequence).
> - A. Ehrenfeucht and J. Mycielski, *A pseudorandom sequence: how random is it?*,
>   Amer. Math. Monthly 99 (1992), 373–375.
> - Asked by [*Dominic van der Zypen*](https://mathoverflow.net/users/8628/dominic-van-der-zypen).

*Quoted from [FormalConjectures/Mathoverflow/479710.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/479710.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow479710.mathoverflow_479710`

Open: stated without proof.

> Do the limit inferior and limit superior of the proportion of ones in the
> Ehrenfeucht–Mycielski sequence agree?

```lean
theorem mathoverflow_479710 :
    Filter.liminf oneDensity Filter.atTop = Filter.limsup oneDensity Filter.atTop
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/479710.lean, line 83](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/479710.lean#L83).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/479710.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/479710.lean)
- [mathoverflow/479710](https://mathoverflow.net/questions/479710)
