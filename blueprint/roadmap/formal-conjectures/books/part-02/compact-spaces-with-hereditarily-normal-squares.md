---
declaration: theorem
origin: cited
lean: OpenProblemsInTopologyII.Chapter22.problem_428, OpenProblemsInTopologyII.Chapter22.problem_429, OpenProblemsInTopologyII.Chapter22.problem_430
statement: formalized
---

# Compact spaces with hereditarily normal squares

> *Reference:* Justin Tatch Moore, *Compact spaces with hereditarily normal squares*,
> in E. Pearl (ed.), *Open Problems in Topology II*, Elsevier, 2007, Chapter 22, pp. 197–200.
> The three questions appear on p. 198.
>
> We use `CompletelyNormalSpace` for hereditary normality, by
> `completelyNormalSpace_iff_forall_normalSpace`.

*Quoted from [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter22.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter22.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 open.

## `OpenProblemsInTopologyII.Chapter22.problem_428`

Open: stated without proof.

> Problem 428 (Question 1). Must a compact Hausdorff space whose square is
> hereditarily normal be separable?

```lean
theorem problem_428 :
    ∀ (X : Type) (_ : TopologicalSpace X), T2Space X → CompactSpace X →
      CompletelyNormalSpace (X × X) → SeparableSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter22.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter22.lean#L46).

## `OpenProblemsInTopologyII.Chapter22.problem_429`

Open: stated without proof.

> Problem 429 (Question 2). Must a compact Hausdorff space whose square is
> hereditarily normal be premetric of degree at most two?

```lean
theorem problem_429 :
    ∀ (X : Type) (_ : TopologicalSpace X), T2Space X → CompactSpace X →
      CompletelyNormalSpace (X × X) → PremetricOfDegreeAtMostTwo X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter22.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter22.lean#L54).

## `OpenProblemsInTopologyII.Chapter22.problem_430`

Open: stated without proof.

> Problem 430 (Question 3). Suppose a nonmetrizable compact Hausdorff space is premetric
> of degree at most two and has a hereditarily normal square. Must there be a $Q$-set
> or a Luzin set?
>
> Both are uncountable sets of reals. Every subset of a $Q$-set is relatively $G_\delta$.
> A Luzin set meets each meagre subset of $\mathbb R$ in a countable set.

```lean
theorem problem_430 :
    (∃ (X : Type) (_ : TopologicalSpace X), T2Space X ∧ CompactSpace X ∧
      ¬ MetrizableSpace X ∧ PremetricOfDegreeAtMostTwo X ∧ CompletelyNormalSpace (X × X)) →
    ∃ s : Set ℝ, ¬ s.Countable ∧
      ((∀ t : Set s, IsGδ t) ∨ (∀ t : Set ℝ, IsMeagre t → (s ∩ t).Countable))
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter22.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter22.lean#L68).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter22.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter22.lean)
