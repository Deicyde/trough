---
declaration: theorem
origin: cited
lean: OpenProblemsInTopologyII.Chapter21.problem_425, OpenProblemsInTopologyII.Chapter21.problem_426
statement: formalized
---

# Homogeneous compacta

> *Reference:* Jan van Mill, *Homogeneous compacta*, in E. Pearl (ed.),
> *Open Problems in Topology II*, Elsevier, 2007, Chapter 21, pp. 189–195.
>
> Problems 424 and 427 are already stated as
> `Homogeneous.homogeneousSpace_exists_inj_tendsto` and
> `Homogeneous.homogeneousSpace_exists_surjective`, respectively.

*Quoted from [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter21.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter21.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `OpenProblemsInTopologyII.Chapter21.problem_425`

Open: stated without proof.

> Problem 425 (Problem 2, van Douwen). Is there a homogeneous compact Hausdorff space
> with cellularity greater than $\mathfrak c$?
>
> The cellularity exceeds $\mathfrak c$ precisely when some family of pairwise disjoint
> nonempty open sets has cardinality greater than $\mathfrak c$.

```lean
theorem problem_425 :
    ∃ (X : Type) (_ : TopologicalSpace X), T2Space X ∧ CompactSpace X ∧ HomogeneousSpace X ∧
      ∃ U : Set (Set X), 𝔠 < #U ∧ U.PairwiseDisjoint id ∧ ∀ u ∈ U, IsOpen u ∧ u.Nonempty
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter21.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter21.lean#L46).

## `OpenProblemsInTopologyII.Chapter21.problem_426`

Open: stated without proof.

> Problem 426 (Problem 3, Arhangel'skiĭ). Is every homogeneous compact Hausdorff space
> of countable tightness first countable?
>
> Countable tightness means that each point of the closure of a set $A$ lies in the
> closure of some countable subset of $A$.

```lean
theorem problem_426 :
    ∀ (X : Type) (_ : TopologicalSpace X), T2Space X → CompactSpace X → HomogeneousSpace X →
      (∀ (A : Set X) (x : X), x ∈ closure A → ∃ B ⊆ A, B.Countable ∧ x ∈ closure B) →
        FirstCountableTopology X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter21.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter21.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter21.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter21.lean)
