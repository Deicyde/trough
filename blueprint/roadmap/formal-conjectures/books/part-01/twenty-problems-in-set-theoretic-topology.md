---
declaration: theorem
origin: cited
lean: OpenProblemsInTopologyII.Chapter10.problem_2, OpenProblemsInTopologyII.Chapter10.problem_330, OpenProblemsInTopologyII.Chapter10.problem_10, OpenProblemsInTopologyII.Chapter10.problem_347, OpenProblemsInTopologyII.Chapter10.problem_17, OpenProblemsInTopologyII.Chapter10.problem_20
statement: formalized
---

# Twenty problems in set-theoretic topology

> *References:*
> - M. Hrušák and J. T. Moore, *Introduction: Twenty problems in set-theoretic topology*,
>   in E. Pearl (ed.), *Open Problems in Topology II*, Elsevier, 2007, Chapter 10, pp. 111–113.
> - A. Dow, *Sequential order*, ibid., Chapter 12, pp. 125–127.
> - I. Farah, *The fourth head of $\beta\mathbb N$*, ibid., Chapter 14, pp. 135–142.
> - J. T. Moore, [Some of the combinatorics related to Michael's problem](
>   https://pi.math.cornell.edu/~justin/Ftp/MichaelProblem.pdf), §1.
>
> This introductory list has its own numbering. For questions repeated later, we use
> the later chapter's marginal numbers where available. The statements concern the
> spaces themselves, without additional set-theoretic assumptions.

*Quoted from [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter10.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter10.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 6 research or textbook statements: 6 open.

## `OpenProblemsInTopologyII.Chapter10.problem_2`

Open: stated without proof.

> Problem 2 (Arhangel'skiĭ and Franklin). Is there a single finite bound on
> the sequential orders of all compact Hausdorff sequential spaces? In a sequential
> space this asks whether iterated sequential closure reaches closure by that stage
> for every subset. Under CH there are examples of order $\omega_1$ (Chapter 12).

```lean
theorem problem_2 :
    ∃ n : ℕ, ∀ (X : Type) (_ : TopologicalSpace X), CompactSpace X → T2Space X →
      SequentialSpace X → ∀ A : Set X, seqClosure^[n] A = closure A
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter10.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter10.lean#L47).

## `OpenProblemsInTopologyII.Chapter10.problem_330`

Open: stated without proof.

> Chapter 12, Question 1 (330). Is there a compact Hausdorff sequential space
> whose sequential order exceeds two? It suffices to test whether some set has a
> second sequential closure which is not sequentially closed.

```lean
theorem problem_330 :
    ∃ (X : Type) (_ : TopologicalSpace X), CompactSpace X ∧ T2Space X ∧
      SequentialSpace X ∧ ∃ A : Set X, ¬ IsSeqClosed (seqClosure (seqClosure A))
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter10.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter10.lean#L56).

## `OpenProblemsInTopologyII.Chapter10.problem_10`

Open: stated without proof.

> Problem 10 (Arhangel'skiĭ). Is there a nondiscrete extremally disconnected
> Hausdorff topological group? The group need not be countable.

```lean
theorem problem_10 :
    ∃ (G : Type) (_ : Group G) (_ : TopologicalSpace G), IsTopologicalGroup G ∧
      T2Space G ∧ ExtremallyDisconnected G ∧ ¬ DiscreteTopology G
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [22 Topological groups, Lie groups](../../by-subject/part-01/22-topological-groups-lie-groups/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter10.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter10.lean#L64).

## `OpenProblemsInTopologyII.Chapter10.problem_347`

Open: stated without proof.

> Problem 11 (Dow), also Chapter 14, Question 2 (347) in counterexample form.
> Is every extremally disconnected Hausdorff continuous image of the Stone–Čech
> remainder of the discrete natural numbers separable?

```lean
theorem problem_347 :
    ∀ (X : Type) (_ : TopologicalSpace X), T2Space X → ExtremallyDisconnected X →
      (∃ f : {x : StoneCech ℕ // x ∉ range (stoneCechUnit : ℕ → StoneCech ℕ)} → X,
        Continuous f ∧ Function.Surjective f) → SeparableSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter10.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter10.lean#L73).

## `OpenProblemsInTopologyII.Chapter10.problem_17`

Open: stated without proof.

> Problem 17 (Hušek). Is every compact Hausdorff space with a small diagonal
> metrizable? For each uncountable subset of the square off the diagonal there must
> be an open neighborhood of the diagonal missing uncountably many of its points.

```lean
theorem problem_17 :
    ∀ (X : Type) (_ : TopologicalSpace X), T2Space X → CompactSpace X →
      (∀ A : Set (X × X), ¬ A.Countable → (∀ p ∈ A, p.1 ≠ p.2) →
        ∃ U : Set (X × X), IsOpen U ∧ (∀ x, (x, x) ∈ U) ∧ ¬ (A \ U).Countable) →
      MetrizableSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter10.lean, line 83](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter10.lean#L83).

## `OpenProblemsInTopologyII.Chapter10.problem_20`

Open: stated without proof.

> Problem 20 (Michael). Does a regular Lindelöf space exist whose product with
> the irrationals is not Lindelöf? We use the regularity convention of Moore's paper.

```lean
theorem problem_20 :
    ∃ (X : Type) (_ : TopologicalSpace X), T3Space X ∧ LindelofSpace X ∧
      ¬ LindelofSpace (X × {x : ℝ // Irrational x})
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter10.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter10.lean#L93).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter10.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter10.lean)
- [https://pi.math.cornell.edu/~justin/Ftp/MichaelProblem.pdf](https://pi.math.cornell.edu/~justin/Ftp/MichaelProblem.pdf)
