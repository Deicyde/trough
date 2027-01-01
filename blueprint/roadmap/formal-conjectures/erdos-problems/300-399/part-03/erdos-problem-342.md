---
declaration: theorem
origin: cited
lean: Erdos342.erdos_342.parts.i, Erdos342.erdos_342.parts.ii, Erdos342.erdos_342.parts.iii, Erdos342.erdos_342.parts.iii.variants.positive_density
statement: formalized
---

# Erdős Problem 342

> Ulam introduced this sequence in 1964. The conjecture that it has zero density is attributed to
> Ulam in OEIS, but the cited Ulam source only asks for the density without proposing a value;
> see [Wikipedia, note 3](https://en.wikipedia.org/wiki/Ulam_number#cite_note-3). Numerical evidence
> suggests that the sequence has positive natural density around $0.07398$.
>
> *References:*
> - [erdosproblems.com/342](https://www.erdosproblems.com/342)
> - [Ben Green's Open Problem 7](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.7)
> - [OEIS A002858](https://oeis.org/A002858)
> - [Gu04] Guy, Richard K., *Unsolved problems in number theory* (2004), xviii+437.
> - [Wikipedia - Ulam number](https://en.wikipedia.org/wiki/Ulam_number)
> - S. M. Ulam, *Problems in Modern Mathematics*, Interscience, 1964.

*Quoted from [FormalConjectures/ErdosProblems/342.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/342.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/342](https://www.erdosproblems.com/342).

The file states 4 research or textbook statements: 4 open. It also has 4 test statements, counted here but not shown.

## `Erdos342.erdos_342.parts.i`

Open: stated without proof.

> Do infinitely many pairs $(a, a+2)$ occur in Ulam's sequence?

```lean
theorem erdos_342.parts.i :
    ∀ a : ℕ → ℕ, IsUlamSequence a →
      Set.Infinite {n : ℕ | ∃ m, a m = a n + 2}
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [40 Sequences, series, summability](../../../by-subject/part-02/40-sequences-series-summability/README.md). Declared in [FormalConjectures/ErdosProblems/342.lean, line 122](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/342.lean#L122).

## `Erdos342.erdos_342.parts.ii`

Open: stated without proof.

> Does Ulam's sequence eventually have periodic differences? That is, is $a(n+1) - a(n)$ eventually periodic?

```lean
theorem erdos_342.parts.ii :
    ∀ a : ℕ → ℕ, IsUlamSequence a →
      let d (n : ℕ) : ℤ := a (n + 1) - a n
      ∃ p > 0, ∀ᶠ m in atTop, d (m + p) = d m
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [40 Sequences, series, summability](../../../by-subject/part-02/40-sequences-series-summability/README.md). Declared in [FormalConjectures/ErdosProblems/342.lean, line 131](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/342.lean#L131).

## `Erdos342.erdos_342.parts.iii`

Open: stated without proof.

> Part (iii), is the density of the sequence 0?

```lean
theorem erdos_342.parts.iii :
    ∀ a : ℕ → ℕ, IsUlamSequence a →
      Set.upperDensity (Set.range a) = 0
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [40 Sequences, series, summability](../../../by-subject/part-02/40-sequences-series-summability/README.md). Declared in [FormalConjectures/ErdosProblems/342.lean, line 141](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/342.lean#L141).

## `Erdos342.erdos_342.parts.iii.variants.positive_density`

Open: stated without proof.

> Does Ulam's sequence have a positive natural density? That is, does its natural density exist
> and is it positive?
> See [Wikipedia](https://en.wikipedia.org/wiki/Ulam_number).

```lean
theorem erdos_342.parts.iii.variants.positive_density :
    ∀ a : ℕ → ℕ, IsUlamSequence a →
      (Set.range a).HasPosDensity
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [40 Sequences, series, summability](../../../by-subject/part-02/40-sequences-series-summability/README.md). Declared in [FormalConjectures/ErdosProblems/342.lean, line 152](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/342.lean#L152).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/342.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/342.lean)
- [erdosproblems.com/342](https://www.erdosproblems.com/342)
