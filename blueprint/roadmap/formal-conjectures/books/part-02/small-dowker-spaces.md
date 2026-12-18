---
declaration: theorem
origin: cited
lean: OpenProblemsInTopologyII.Chapter27.problem_487, OpenProblemsInTopologyII.Chapter27.problem_488, OpenProblemsInTopologyII.Chapter27.problem_489, OpenProblemsInTopologyII.Chapter27.problem_490, OpenProblemsInTopologyII.Chapter27.problem_491, OpenProblemsInTopologyII.Chapter27.problem_492, OpenProblemsInTopologyII.Chapter27.problem_493, OpenProblemsInTopologyII.Chapter27.problem_498, OpenProblemsInTopologyII.Chapter27.problem_499, OpenProblemsInTopologyII.Chapter27.problem_500, OpenProblemsInTopologyII.Chapter27.problem_501, OpenProblemsInTopologyII.Chapter27.problem_502, OpenProblemsInTopologyII.Chapter27.problem_505
statement: formalized
---

# Small Dowker spaces

> *Reference:* Paul J. Szeptycki, *Small Dowker spaces*, in E. Pearl (ed.),
> *Open Problems in Topology II*, Elsevier, 2007, Chapter 27, pp. 233–240.
>
> These are the questions in the book without extra set-theoretic assumptions,
> except for Problem 499, which explicitly assumes the continuum hypothesis.
> In particular, an example under CH alone would not settle Problem 490 in ZFC.

*Quoted from [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 13 research or textbook statements: 13 open.

## `OpenProblemsInTopologyII.Chapter27.problem_487`

Open: stated without proof.

> Problem 487. Is there a Dowker space of cardinality $\aleph_1$?

```lean
theorem problem_487 :
    ∃ (X : Type) (_ : TopologicalSpace X), Dowker X ∧ #X = ℵ₁
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean#L48).

## `OpenProblemsInTopologyII.Chapter27.problem_488`

Open: stated without proof.

> Problem 488. Is there a first countable Dowker space?

```lean
theorem problem_488 :
    ∃ (X : Type) (_ : TopologicalSpace X), Dowker X ∧ FirstCountableTopology X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean#L54).

## `OpenProblemsInTopologyII.Chapter27.problem_489`

Open: stated without proof.

> Problem 489. Is there a separable Dowker space?

```lean
theorem problem_489 :
    ∃ (X : Type) (_ : TopologicalSpace X), Dowker X ∧ SeparableSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean, line 60](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean#L60).

## `OpenProblemsInTopologyII.Chapter27.problem_490`

Open: stated without proof.

> Problem 490. Is there a locally compact Dowker space?

```lean
theorem problem_490 :
    ∃ (X : Type) (_ : TopologicalSpace X), Dowker X ∧ LocallyCompactSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean#L66).

## `OpenProblemsInTopologyII.Chapter27.problem_491`

Open: stated without proof.

> Problem 491. Is there a locally countable Dowker space?

```lean
theorem problem_491 :
    ∃ (X : Type) (_ : TopologicalSpace X), Dowker X ∧ LocallyCountable X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean#L72).

## `OpenProblemsInTopologyII.Chapter27.problem_492`

Open: stated without proof.

> Problem 492. Is there a submetrizable Dowker space? A continuous injection
> into a metric space gives a coarser metrizable topology by pullback.

```lean
theorem problem_492 :
    ∃ (X : Type) (_ : TopologicalSpace X), Dowker X ∧
      ∃ (Y : Type) (_ : MetricSpace Y) (f : X → Y), Continuous f ∧ Function.Injective f
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean, line 79](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean#L79).

## `OpenProblemsInTopologyII.Chapter27.problem_493`

Open: stated without proof.

> Problem 493. Is there a locally compact, locally countable, separable Dowker
> space of cardinality $\aleph_1$?

```lean
theorem problem_493 :
    ∃ (X : Type) (_ : TopologicalSpace X), Dowker X ∧ #X = ℵ₁ ∧
      LocallyCompactSpace X ∧ LocallyCountable X ∧ SeparableSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean, line 87](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean#L87).

## `OpenProblemsInTopologyII.Chapter27.problem_498`

Open: stated without proof.

> Problem 498. Is there a Dowker space of cardinality at most $\mathfrak p$?
> We compare its size with that of every family with the strong finite intersection
> property and no infinite pseudointersection.

```lean
theorem problem_498 :
    ∃ (X : Type) (_ : TopologicalSpace X), Dowker X ∧
      ∀ F : Set (Set ℕ), (∀ G ⊆ F, G.Finite → (⋂₀ G).Infinite) →
        (¬ ∃ A : Set ℕ, A.Infinite ∧ ∀ B ∈ F, (A \ B).Finite) → #X ≤ #F
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean#L96).

## `OpenProblemsInTopologyII.Chapter27.problem_499`

Open: stated without proof.

> Problem 499 (Balogh and Nyikos). Does CH imply that there is a locally
> compact Dowker space?

```lean
theorem problem_499 :
    (𝔠 : Cardinal.{0}) = ℵ₁ →
      ∃ (X : Type) (_ : TopologicalSpace X), Dowker X ∧ LocallyCompactSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean, line 105](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean#L105).

## `OpenProblemsInTopologyII.Chapter27.problem_500`

Open: stated without proof.

> Problem 500. Does some Dowker space have a $\sigma$-disjoint basis?

```lean
theorem problem_500 :
    ∃ (X : Type) (_ : TopologicalSpace X), Dowker X ∧
      ∃ B : ℕ → Set (Set X), IsTopologicalBasis (⋃ n, B n) ∧
        ∀ n, (B n).PairwiseDisjoint id
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean, line 112](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean#L112).

## `OpenProblemsInTopologyII.Chapter27.problem_501`

Open: stated without proof.

> Problem 501 (Reed). Is every normal Hausdorff space covered by countably
> many open metrizable subspaces metrizable?

```lean
theorem problem_501 :
    ∀ (X : Type) (_ : TopologicalSpace X), T4Space X →
      (∃ U : ℕ → Set X, (⋃ n, U n) = univ ∧ ∀ n, IsOpen (U n) ∧ MetrizableSpace (U n)) →
      MetrizableSpace X
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean, line 121](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean#L121).

## `OpenProblemsInTopologyII.Chapter27.problem_502`

Open: stated without proof.

> Problem 502 (Tall and Watson). Does some Dowker space have a locally countable
> open refinement of every open cover?

```lean
theorem problem_502 :
    ∃ (X : Type) (_ : TopologicalSpace X), Dowker X ∧
      ∀ U : Set (Set X), (∀ u ∈ U, IsOpen u) → ⋃₀ U = univ →
        ∃ V : Set (Set X), (∀ v ∈ V, IsOpen v ∧ ∃ u ∈ U, v ⊆ u) ∧ ⋃₀ V = univ ∧
          ∀ x : X, ∃ W : Set X, IsOpen W ∧ x ∈ W ∧ {v ∈ V | (v ∩ W).Nonempty}.Countable
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean, line 130](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean#L130).

## `OpenProblemsInTopologyII.Chapter27.problem_505`

Open: stated without proof.

> Problem 505 (Davis). Does some Dowker space admit a symmetric distance determining
> its open sets? No triangle inequality is required, and the balls need not be open.

```lean
theorem problem_505 :
    ∃ (X : Type) (_ : TopologicalSpace X), Dowker X ∧
      ∃ d : X → X → ℝ, (∀ x y, 0 ≤ d x y) ∧ (∀ x y, d x y = 0 ↔ x = y) ∧
        (∀ x y, d x y = d y x) ∧
        ∀ U : Set X, IsOpen U ↔ ∀ x ∈ U, ∃ ε : ℝ, 0 < ε ∧ ∀ y, d x y < ε → y ∈ U
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean, line 140](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean#L140).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter27.lean)
