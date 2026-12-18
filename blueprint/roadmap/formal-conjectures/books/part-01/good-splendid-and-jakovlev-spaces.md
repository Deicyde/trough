---
declaration: theorem
origin: cited
lean: OpenProblemsInTopologyII.Chapter20.problem_415, OpenProblemsInTopologyII.Chapter20.problem_416, OpenProblemsInTopologyII.Chapter20.problem_417, OpenProblemsInTopologyII.Chapter20.problem_418, OpenProblemsInTopologyII.Chapter20.problem_419, OpenProblemsInTopologyII.Chapter20.problem_420, OpenProblemsInTopologyII.Chapter20.problem_421, OpenProblemsInTopologyII.Chapter20.problem_421_succ, OpenProblemsInTopologyII.Chapter20.problem_422, OpenProblemsInTopologyII.Chapter20.problem_423
statement: formalized
---

# Good, splendid and Jakovlev spaces

> *References:*
> - I. Juhász and W. A. R. Weiss, *Good, splendid and Jakovlev*, in E. Pearl (ed.),
>   *Open Problems in Topology II*, Elsevier, 2007, Chapter 20, pp. 185–188.
> - S. Clontz and A. Dow, [Almost compatible functions and infinite length games](
>   https://webpages.charlotte.edu/adow/InfiniteGames.pdf), Lemma 13 and Question 15.
>
> The question numbers refer to the margins. We use the chapter's definition of a
> Jakovlev space. Questions about examples in ZFC are stated without extra hypotheses.

*Quoted from [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 10 research or textbook statements: 10 open.

## `OpenProblemsInTopologyII.Chapter20.problem_415`

Open: stated without proof.

> Problem 415 (van Douwen). Is there a good space of size continuum?

```lean
theorem problem_415 :
    ∃ (X : Type) (_ : TopologicalSpace X), Good X ∧ #X = 𝔠
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean#L51).

## `OpenProblemsInTopologyII.Chapter20.problem_416`

Open: stated without proof.

> Problem 416 (van Douwen). Do good spaces have arbitrarily large cardinality?

```lean
theorem problem_416 :
    ∀ κ : Cardinal.{0}, ∃ (X : Type) (_ : TopologicalSpace X), Good X ∧ κ ≤ #X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean#L57).

## `OpenProblemsInTopologyII.Chapter20.problem_417`

Open: stated without proof.

> Problem 417. Is there a good space of size $\operatorname{cf}([\aleph_\omega]^\omega,
> \subseteq)$? We express cofinality as the least size of a cofinal family of
> countably infinite subsets of a set of size $\aleph_\omega$.

```lean
theorem problem_417 :
    ∃ (X : Type) (_ : TopologicalSpace X) (Y : Type), Good X ∧ #Y = ℵ_ ω ∧
      IsLeast {κ | ∃ F : Set (Set Y), #F = κ ∧ (∀ s ∈ F, #s = ℵ₀) ∧
        ∀ a : Set Y, #a = ℵ₀ → ∃ s ∈ F, a ⊆ s} (#X)
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean#L65).

## `OpenProblemsInTopologyII.Chapter20.problem_418`

Open: stated without proof.

> Problem 418. Is there a good space that is not splendid?

```lean
theorem problem_418 :
    ∃ (X : Type) (_ : TopologicalSpace X), Good X ∧ ¬ Splendid X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean#L73).

## `OpenProblemsInTopologyII.Chapter20.problem_419`

Open: stated without proof.

> Problem 419. Is the existence of a splendid space of cardinality $\kappa$
> equivalent to that of a cofinal Kurepa family on a set of size $\kappa$?
> Here the family may have finite members, as in Chapter 20. The cardinality
> constraint concerns the underlying set.

```lean
theorem problem_419 :
    ∀ κ : Cardinal.{0}, ℵ₀ ≤ κ →
      ((∃ (X : Type) (_ : TopologicalSpace X), Splendid X ∧ #X = κ) ↔
        ∃ (Y : Type) (F : Set (Set Y)), #Y = κ ∧ (∀ s ∈ F, s.Countable) ∧
          ∀ a : Set Y, a.Countable →
            (∃ s ∈ F, a ⊆ s) ∧ ((fun s ↦ a ∩ s) '' F).Countable)
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean, line 82](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean#L82).

## `OpenProblemsInTopologyII.Chapter20.problem_420`

Open: stated without proof.

> Problem 420. Does a Jakovlev space exist?

```lean
theorem problem_420 : ∃ κ, J κ
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean, line 105](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean#L105).

## `OpenProblemsInTopologyII.Chapter20.problem_421`

Open: stated without proof.

> Problem 421. Is there a Jakovlev space of size continuum?

```lean
theorem problem_421 : J 𝔠
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean, line 110](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean#L110).

## `OpenProblemsInTopologyII.Chapter20.problem_421_succ`

Open: stated without proof.

> Problem 421, successor case. Is there a Jakovlev space of size $\mathfrak c^+$?

```lean
theorem problem_421_succ : J (Order.succ 𝔠)
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean, line 115](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean#L115).

## `OpenProblemsInTopologyII.Chapter20.problem_422`

Open: stated without proof.

> Problem 422. Does $J(\mathfrak c)$ imply $J(\mathfrak c^+)$?

```lean
theorem problem_422 : J 𝔠 → J (Order.succ 𝔠)
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean, line 120](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean#L120).

## `OpenProblemsInTopologyII.Chapter20.problem_423`

Open: stated without proof.

> Problem 423. Do Jakovlev spaces have arbitrarily large cardinality?

```lean
theorem problem_423 : ∀ κ : Cardinal.{0}, ∃ μ : Cardinal.{0}, κ ≤ μ ∧ J μ
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean, line 125](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean#L125).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter20.lean)
- [https://webpages.charlotte.edu/adow/InfiniteGames.pdf](https://webpages.charlotte.edu/adow/InfiniteGames.pdf)
