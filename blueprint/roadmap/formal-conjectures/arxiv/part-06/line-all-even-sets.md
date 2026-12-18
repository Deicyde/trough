---
declaration: theorem
origin: cited
lean: Arxiv.«2612.11566».no_all_even_set_in_R3, Arxiv.«2612.11566».smallest_non_planar_line_all_even
statement: formalized
---

# Line-all-even sets

> A finite nonempty set $S \subset \mathbb{R}^d$ is *all-even* if, in every direction, an even
> number of parallel hyperplanes meet $S$. It is *line-all-even* if, in every direction, an even
> number of parallel lines meet $S$. In the plane the two notions agree, and in $\mathbb{R}^3$ every
> all-even set is line-all-even.
>
> Seoane-Sepúlveda asked whether every nonempty finite set in $\mathbb{R}^3$ has a
> one-dimensional projection of odd cardinality, that is, whether no all-even set exists in
> $\mathbb{R}^3$. Kalmanovich and Nivasch construct line-all-even sets that span $\mathbb{R}^d$ for
> every $d \ge 3$, of size $8 \cdot 5^{d-2}$, and leave the all-even question open. They also ask for
> the smallest non-planar line-all-even set in $\mathbb{R}^3$: the smallest known has $40$ points,
> and a spanning one needs at least $10$.
>
> *Reference:* [arxiv/2612.11566](https://arxiv.org/abs/2612.11566)
> **Line-all-even sets in all dimensions**
> by *Daniel Kalmanovich and Gabriel Nivasch*

*Quoted from [FormalConjectures/Arxiv/2612.11566/LineAllEvenSets.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2612.11566/LineAllEvenSets.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2612.11566».no_all_even_set_in_R3`

Open: stated without proof.

> Does every nonempty finite set in $\mathbb{R}^3$ have a one-dimensional projection of odd
> cardinality? Equivalently, is there no all-even set in $\mathbb{R}^3$? (Seoane-Sepúlveda.)

```lean
theorem no_all_even_set_in_R3 :
    ∀ S : Set (EuclideanSpace ℝ (Fin 3)), S.Finite → S.Nonempty →
      ∃ u, u ≠ 0 ∧ Odd (hyperplaneCount S u)
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/2612.11566/LineAllEvenSets.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2612.11566/LineAllEvenSets.lean#L70).

## `Arxiv.«2612.11566».smallest_non_planar_line_all_even`

Open: stated without proof.

> What is the smallest cardinality of a non-planar line-all-even set in $\mathbb{R}^3$
> (Problem 5.1)? A set of $40$ points is known, and at least $10$ are needed.

```lean
theorem smallest_non_planar_line_all_even :
    IsLeast {n : ℕ | ∃ S : Set (EuclideanSpace ℝ (Fin 3)),
      IsLineAllEven S ∧ affineSpan ℝ S = ⊤ ∧ S.ncard = n}
      smallest_non_planar_line_all_even.answer
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/2612.11566/LineAllEvenSets.lean, line 82](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2612.11566/LineAllEvenSets.lean#L82).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2612.11566/LineAllEvenSets.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2612.11566/LineAllEvenSets.lean)
- [arxiv/2612.11566](https://arxiv.org/abs/2612.11566)
