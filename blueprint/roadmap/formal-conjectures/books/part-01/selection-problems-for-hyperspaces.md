---
declaration: theorem
origin: cited
lean: OpenProblemsInTopologyII.Chapter17.problem_383, OpenProblemsInTopologyII.Chapter17.problem_388, OpenProblemsInTopologyII.Chapter17.problem_389, OpenProblemsInTopologyII.Chapter17.problem_391, OpenProblemsInTopologyII.Chapter17.problem_391_clopen
statement: formalized
---

# Selection problems for hyperspaces

> *Reference:* V. Gutev and T. Nogura, *Selection problems for hyperspaces*, in
> E. Pearl (ed.), *Open Problems in Topology II*, Elsevier, 2007, Chapter 17, pp. 161–170.
>
> Throughout the chapter, spaces are infinite and Hausdorff. Selections are continuous
> in the relative Vietoris topology. The chapter calls a space totally disconnected
> if every singleton is an intersection of clopen sets (p. 167). This is
> `TotallySeparatedSpace` in Mathlib.
>
> * [HM09] M. Hrušák and I. Martínez-Ruiz, *Selections and weak orderability*,
>   Fund. Math. 203 (2009), 1–20.
> * [HM10] M. Hrušák and I. Martínez-Ruiz, *Spaces determined by selections*,
>   Topology Appl. 157 (2010), 1448–1453.
> * [G14] V. Gutev, *Selections and hyperspaces*, in *Recent Progress in General
>   Topology III*, Springer, 2014, pp. 535–579.
> * [G25] V. Gutev, *Extension of hyperspace selections*, https://arxiv.org/abs/2310.19085
> * [G26] V. Gutev, *On the variety of hyperspace selections*, https://arxiv.org/abs/2606.01431

*Quoted from [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter17.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter17.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 5 open.

## `OpenProblemsInTopologyII.Chapter17.problem_383`

Open: stated without proof.

> Problem 383 (Question 4). Can a space admit a continuous weak selection but
> no continuous selection on $\mathcal F_n(X)$ for some $n > 2$? See [G25, Question 43].

```lean
theorem problem_383 :
    ∃ (X : Type) (_ : TopologicalSpace X), Infinite X ∧ T2Space X ∧
      HasSelection (finiteFamily X 2) ∧ ∃ n : ℕ, 2 < n ∧ ¬ HasSelection (finiteFamily X n)
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter17.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter17.lean#L69).

## `OpenProblemsInTopologyII.Chapter17.problem_388`

Open: stated without proof.

> Problem 388 (Question 9). Must a space with a selection on $\mathcal F(X)$
> be Sorgenfrey well-orderable? See [G26, Question 1].

```lean
theorem problem_388 :
    ∀ (X : Type) (_ : TopologicalSpace X), Infinite X → T2Space X →
      HasSelection (closedFamily X) → SorgenfreyWellOrderable X
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter17.lean, line 82](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter17.lean#L82).

## `OpenProblemsInTopologyII.Chapter17.problem_389`

Open: stated without proof.

> Problem 389 (Question 10). Must a sequentially compact space with a selection
> on $\mathcal F(X)$ be Sorgenfrey well-orderable? See [G26, Question 3].

```lean
theorem problem_389 :
    ∀ (X : Type) (_ : TopologicalSpace X), Infinite X → T2Space X → SeqCompactSpace X →
      HasSelection (closedFamily X) → SorgenfreyWellOrderable X
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter17.lean, line 90](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter17.lean#L90).

## `OpenProblemsInTopologyII.Chapter17.problem_391`

Open: stated without proof.

> Problem 391 (Question 12). In a totally separated space admitting a selection
> on $\mathcal F(X)$, must the selection values be dense? See [G26, Question 5].

```lean
theorem problem_391 :
    ∀ (X : Type) (_ : TopologicalSpace X), Infinite X → T2Space X → TotallySeparatedSpace X →
      HasSelection (closedFamily X) → Dense (selectionValues X)
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter17.lean, line 102](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter17.lean#L102).

## `OpenProblemsInTopologyII.Chapter17.problem_391_clopen`

Open: stated without proof.

> Problem 391 (Question 13). Must the space have a clopen $\pi$-base?
> This is equivalent to Question 12 by [G26, Theorem 4.1].

```lean
theorem problem_391_clopen :
    ∀ (X : Type) (_ : TopologicalSpace X), Infinite X → T2Space X → TotallySeparatedSpace X →
      HasSelection (closedFamily X) → ∀ U : Set X, IsOpen U → U.Nonempty →
        ∃ V ⊆ U, IsClopen V ∧ V.Nonempty
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter17.lean, line 110](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter17.lean#L110).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter17.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter17.lean)
- [https://arxiv.org/abs/2310.19085](https://arxiv.org/abs/2310.19085)
