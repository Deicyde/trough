---
declaration: theorem
origin: cited
lean: OpenProblemsInTopologyII.Chapter23.problem_433, OpenProblemsInTopologyII.Chapter23.problem_437
statement: formalized
---

# The metrization problem for Fréchet groups

> *References:*
> * J. T. Moore and S. Todorčević, *The metrization problem for Fréchet groups*, in
>   E. Pearl (ed.), *Open Problems in Topology II*, Elsevier, 2007, Chapter 23, pp. 201–206.
> * J. Brendle and M. Hrušák, *Countable Fréchet Boolean groups: an independence result*,
>   Journal of Symbolic Logic 74 (2009), 1061–1068, §1.
> * M. Hrušák and U. A. Ramos-García, *Malykhin's problem*, Advances in Mathematics 262
>   (2014), 193–212.
>
> All groups in the chapter are Hausdorff. The independence results below are recorded
> in prose. The Lean statements concern topological spaces and groups in the ambient universe.

*Quoted from [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter23.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter23.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `OpenProblemsInTopologyII.Chapter23.problem_433`

Open: stated without proof.

> Question 2 (433). If a nonmetrizable separable Fréchet–Urysohn group exists, can one
> take the group to be $([\mathbb N]^{\lt \omega},\triangle)$?

```lean
theorem problem_433 :
    (∃ (G : Type) (_ : Group G) (_ : TopologicalSpace G), IsTopologicalGroup G ∧ T2Space G ∧
      SeparableSpace G ∧ FrechetUrysohnSpace G ∧ ¬ MetrizableSpace G) → HasBooleanExample
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [22 Topological groups, Lie groups](../../by-subject/part-01/22-topological-groups-lie-groups/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter23.lean, line 60](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter23.lean#L60).

## `OpenProblemsInTopologyII.Chapter23.problem_437`

Open: stated without proof.

> Question 6 (437, Hrušák). Assume OCA and that each $\omega$-splitting family contains an
> $\omega$-splitting subfamily of size $\aleph_1$. Is every separable Fréchet–Urysohn group
> metrizable? Question 5 (436) separately asks about the consistency of the two hypotheses.

```lean
theorem problem_437 :
    OpenColoringAxiom →
      (∀ F : Set (Set ℕ), IsOmegaSplitting F → ∃ H ⊆ F, #H = ℵ₁ ∧ IsOmegaSplitting H) →
      ∀ (G : Type) (_ : Group G) (_ : TopologicalSpace G), IsTopologicalGroup G → T2Space G →
        SeparableSpace G → FrechetUrysohnSpace G → MetrizableSpace G
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [22 Topological groups, Lie groups](../../by-subject/part-01/22-topological-groups-lie-groups/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter23.lean, line 87](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter23.lean#L87).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter23.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter23.lean)
