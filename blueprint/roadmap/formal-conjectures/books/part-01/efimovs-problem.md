---
declaration: theorem
origin: cited
lean: OpenProblemsInTopologyII.Chapter18.problem_397
statement: formalized
---

# Efimov's problem

> *References:*
> - [Ha07] Klaas Pieter Hart, *Efimov's problem*, in E. Pearl (ed.),
>   *Open Problems in Topology II*, Elsevier, 2007, Chapter 18, pp. 171–177.
>   Problem numbers refer to the printed edition.
> - [DS13] Alan Dow and Saharon Shelah, [An Efimov space from Martin's Axiom](
>   https://webpages.charlotte.edu/~adow/F1095finB.pdf), Houston J. Math. 39 (2013), 1423–1435.
> - [BD22] Will Brian and Alan Dow, [Small cardinals and small Efimov spaces](
>   https://doi.org/10.1016/j.apal.2021.103043), Ann. Pure Appl. Logic 173 (2022), 103043, §6.
>
> All spaces in these questions are infinite. A nontrivial convergent sequence can be
> taken injective, since in a Hausdorff space a convergent sequence that is not eventually
> constant has infinite range and hence has an injective subsequence.

*Quoted from [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter18.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter18.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `OpenProblemsInTopologyII.Chapter18.problem_397`

Open: stated without proof.

> Problem 397 (Efimov). Does every infinite compact Hausdorff space contain a nontrivial
> convergent sequence or a homeomorphic copy of $\beta\mathbb{N}$?
>
> A negative answer is consistent with ZFC. Whether a counterexample can be constructed
> in ZFC is open [BD22]. This states the topological question, not a consistency assertion.

```lean
theorem problem_397 :
    ∀ (X : Type) (_ : TopologicalSpace X), Infinite X → CompactSpace X → T2Space X →
      HasConvergentSequence X ∨ ∃ f : StoneCech ℕ → X, IsEmbedding f
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter18.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter18.lean#L56).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter18.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter18.lean)
- [https://webpages.charlotte.edu/~adow/F1095finB.pdf](https://webpages.charlotte.edu/~adow/F1095finB.pdf)
