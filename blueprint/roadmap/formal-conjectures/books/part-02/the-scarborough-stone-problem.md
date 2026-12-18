---
declaration: theorem
origin: cited
lean: OpenProblemsInTopologyII.Chapter29.problem_518, OpenProblemsInTopologyII.Chapter29.problem_519
statement: formalized
---

# The Scarborough–Stone problem

> *Reference:* J. E. Vaughan, *The Scarborough–Stone problem*, in E. Pearl (ed.),
> *Open Problems in Topology II*, Elsevier, 2007, Chapter 29, pp. 249–256.
>
> Vaughan assumes that all spaces are Hausdorff. The products below have the product topology
> and the index sets are arbitrary. Problem 1.2 asks for a construction in ZFC, so the
> existence statement has no additional set-theoretic hypotheses.

*Quoted from [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter29.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter29.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `OpenProblemsInTopologyII.Chapter29.problem_518`

Open: stated without proof.

> Problem 1.2 (518). Is there a family of sequentially compact Tychonoff spaces
> whose product fails to be countably compact?

```lean
theorem problem_518 :
    ∃ (ι : Type) (X : ι → Type) (_ : ∀ i, TopologicalSpace (X i)),
      (∀ i, T35Space (X i)) ∧ (∀ i, SeqCompactSpace (X i)) ∧
        ¬ CountablyCompactSpace (∀ i, X i)
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter29.lean, line 38](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter29.lean#L38).

## `OpenProblemsInTopologyII.Chapter29.problem_519`

Open: stated without proof.

> Problem 6.1 (519). Is every product of sequentially compact Hausdorff topological
> groups countably compact?

```lean
theorem problem_519 :
    ∀ (ι : Type) (G : ι → Type) (_ : ∀ i, Group (G i)) (_ : ∀ i, TopologicalSpace (G i)),
      (∀ i, IsTopologicalGroup (G i)) → (∀ i, T2Space (G i)) →
        (∀ i, SeqCompactSpace (G i)) → CountablyCompactSpace (∀ i, G i)
```

Category `research open`; AMS [22 Topological groups, Lie groups](../../by-subject/part-01/22-topological-groups-lie-groups/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter29.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter29.lean#L47).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter29.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter29.lean)
