---
declaration: theorem
origin: cited
lean: OpenProblemsInTopologyII.Chapter15.problem_353, OpenProblemsInTopologyII.Chapter15.problem_354, OpenProblemsInTopologyII.Chapter15.problem_355, OpenProblemsInTopologyII.Chapter15.problem_356, OpenProblemsInTopologyII.Chapter15.problem_356_perfect, OpenProblemsInTopologyII.Chapter15.problem_357, OpenProblemsInTopologyII.Chapter15.problem_357_closed, OpenProblemsInTopologyII.Chapter15.problem_358, OpenProblemsInTopologyII.Chapter15.problem_359, OpenProblemsInTopologyII.Chapter15.problem_359_separable, OpenProblemsInTopologyII.Chapter15.problem_361
statement: formalized
---

# Stratifiable spaces and the $M_1$ problem

> *References:*
> - G. Gruenhage, [Are stratifiable spaces $M_1$?](https://doi.org/10.1016/B978-044452208-5/50015-6),
>   in E. Pearl (ed.), *Open Problems in Topology II*, Elsevier, 2007, Chapter 15, pp. 143–150.
> - K. Tamano, [A base, a quasi-base, and a monotone normality operator for $C_k(P)$](
>   https://topology.nipissingu.ca/tp/reprints/v32/tp32023.pdf), Topology Proc. 32 (2008),
>   277–290, Theorem 1.
> - E. Reznichenko, [Stratifiability of $C_k(X)$ for a class of separable metrizable $X$](
>   https://doi.org/10.1016/j.topol.2007.04.030), Topology Appl. 155 (2008), 2060–2062.
>
> We use the book's marginal numbers. The function spaces have the compact-open topology.

*Quoted from [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 11 research or textbook statements: 11 open.

## `OpenProblemsInTopologyII.Chapter15.problem_353`

Open: stated without proof.

> Problem 353 (Ceder). Is every stratifiable space an $M_1$-space?

```lean
theorem problem_353 :
    ∀ (X : Type) (_ : TopologicalSpace X), Stratifiable X → IsM1 X
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean#L65).

## `OpenProblemsInTopologyII.Chapter15.problem_354`

Open: stated without proof.

> Problem 354. Is every stratifiable space a $\mu$-space?

```lean
theorem problem_354 :
    ∀ (X : Type) (_ : TopologicalSpace X), Stratifiable X → IsMuSpace X
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean, line 79](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean#L79).

## `OpenProblemsInTopologyII.Chapter15.problem_355`

Open: stated without proof.

> Problem 355. Does a perfect surjection preserve the class of $\mu$-spaces?

```lean
theorem problem_355 :
    ∀ (X Y : Type) (_ : TopologicalSpace X) (_ : TopologicalSpace Y), T2Space Y →
      IsMuSpace X → ∀ f : X → Y, IsProperMap f → f.Surjective → IsMuSpace Y
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean#L85).

## `OpenProblemsInTopologyII.Chapter15.problem_356`

Open: stated without proof.

> Problem 356 (4.1). Is every strongly zero-dimensional $M_1$-space an $M_0$-space?
> For normal spaces strong zero-dimensionality is covering dimension at most zero.

```lean
theorem problem_356 :
    ∀ (X : Type) (_ : TopologicalSpace X), HasLebesgueCoveringDimensionLE X 0 →
      IsM1 X → IsM0 X
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean#L93).

## `OpenProblemsInTopologyII.Chapter15.problem_356_perfect`

Open: stated without proof.

> Problem 356 (4.1), second question. What if the space is a perfect image
> of an $M_0$-space?

```lean
theorem problem_356_perfect :
    ∀ (X Y : Type) (_ : TopologicalSpace X) (_ : TopologicalSpace Y), T2Space X →
      HasLebesgueCoveringDimensionLE X 0 → IsM0 Y →
      ∀ f : Y → X, IsProperMap f → f.Surjective → IsM0 X
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean, line 101](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean#L101).

## `OpenProblemsInTopologyII.Chapter15.problem_357`

Open: stated without proof.

> Problem 357 (4.2). Is every $M_1$-space a perfect image of a strongly
> zero-dimensional $M_1$-space?

```lean
theorem problem_357 :
    ∀ (X : Type) (_ : TopologicalSpace X), IsM1 X →
      ∃ (Y : Type) (_ : TopologicalSpace Y), IsM1 Y ∧ HasLebesgueCoveringDimensionLE Y 0 ∧
        ∃ f : Y → X, IsProperMap f ∧ f.Surjective
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean, line 110](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean#L110).

## `OpenProblemsInTopologyII.Chapter15.problem_357_closed`

Open: stated without proof.

> Problem 357 (4.2), closed map variant. Can one use a closed continuous
> surjection from a strongly zero-dimensional $M_1$-space?

```lean
theorem problem_357_closed :
    ∀ (X : Type) (_ : TopologicalSpace X), IsM1 X →
      ∃ (Y : Type) (_ : TopologicalSpace Y), IsM1 Y ∧ HasLebesgueCoveringDimensionLE Y 0 ∧
        ∃ f : Y → X, Continuous f ∧ IsClosedMap f ∧ f.Surjective
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean, line 119](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean#L119).

## `OpenProblemsInTopologyII.Chapter15.problem_358`

Open: stated without proof.

> Problem 358 (4.3). In an $M_1$-space, is $\operatorname{Ind} X \le n$ equivalent
> to having a $\sigma$-closure-preserving basis with boundaries of large inductive
> dimension at most $n-1$?

```lean
theorem problem_358 :
    ∀ (X : Type) (_ : TopologicalSpace X), IsM1 X → ∀ n : ℕ,
      (indLT (n + 1) X ↔ HasCPBasis X (fun U ↦ indLT n (frontier U)))
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean, line 136](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean#L136).

## `OpenProblemsInTopologyII.Chapter15.problem_359`

Open: stated without proof.

> Problem 359 (4.4). Do covering dimension and large inductive dimension agree
> on stratifiable spaces? Equality is tested at all finite upper bounds.

```lean
theorem problem_359 :
    ∀ (X : Type) (_ : TopologicalSpace X), Stratifiable X → ∀ n : ℕ,
      (HasLebesgueCoveringDimensionLE X n ↔ indLT (n + 1) X)
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean, line 144](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean#L144).

## `OpenProblemsInTopologyII.Chapter15.problem_359_separable`

Open: stated without proof.

> Problem 359 (4.4), separable case. Do the two dimensions agree for separable
> stratifiable spaces?

```lean
theorem problem_359_separable :
    ∀ (X : Type) (_ : TopologicalSpace X), SeparableSpace X → Stratifiable X → ∀ n : ℕ,
      (HasLebesgueCoveringDimensionLE X n ↔ indLT (n + 1) X)
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean, line 152](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean#L152).

## `OpenProblemsInTopologyII.Chapter15.problem_361`

Open: stated without proof.

> Problem 361. Does $C_k(X)$ have weak approximation by points for every Polish $X$?
> For every nonclosed set $A$, some subset of $A$ must have exactly one closure point
> outside $A$.

```lean
theorem problem_361 :
    ∀ (X : Type) (_ : TopologicalSpace X), PolishSpace X →
      ∀ A : Set C(X, ℝ), ¬ IsClosed A → ∃ B ⊆ A, ∃ f, closure B \ A = {f}
```

Category `research open`; AMS [46 Functional analysis](../../by-subject/part-02/46-functional-analysis/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean, line 161](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean#L161).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter15.lean)
- [Are stratifiable spaces $M_1$?](https://doi.org/10.1016/B978-044452208-5/50015-6)
