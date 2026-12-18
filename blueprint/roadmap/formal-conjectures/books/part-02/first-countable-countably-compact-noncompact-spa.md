---
declaration: theorem
origin: cited
lean: OpenProblemsInTopologyII.Chapter25.problem_454, OpenProblemsInTopologyII.Chapter25.problem_461, OpenProblemsInTopologyII.Chapter25.problem_463
statement: formalized
---

# First countable, countably compact, noncompact spaces

> *References:*
> * P. J. Nyikos, *First countable, countably compact, noncompact spaces*, in E. Pearl (ed.),
>   *Open Problems in Topology II*, Elsevier, 2007, Chapter 25, pp. 217–224.
> * L. F. Aurichi, *Examples from trees, related to discrete subsets, pseudo-radiality and
>   ω-boundedness*, Topology and its Applications 156 (2009), 775–782. This answers Problem 2.
>
> Nyikos assumes all spaces are Hausdorff. Problem 1 asks for an example in ZFC,
> so the existence statement has no additional set-theoretic hypotheses.

*Quoted from [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter25.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter25.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 open.

## `OpenProblemsInTopologyII.Chapter25.problem_454`

Open: stated without proof.

> Problem 1 (454). Is there a separable first countable Hausdorff space that is
> countably compact but noncompact?

```lean
theorem problem_454 :
    ∃ (X : Type) (_ : TopologicalSpace X),
      T2Space X ∧ SeparableSpace X ∧ FirstCountableTopology X ∧
        CountablyCompactSpace X ∧ ¬ CompactSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter25.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter25.lean#L42).

## `OpenProblemsInTopologyII.Chapter25.problem_461`

Open: stated without proof.

> Problem 7 (461). Can zero-dimensionality be dropped from Theorem 3.2? For every
> infinite cardinal $\kappa$, is the existence of a cofinal Kurepa family of size $\kappa$
> equivalent to that of a locally metrizable $\omega$-bounded Hausdorff space of weight
> $\kappa$?

```lean
theorem problem_461 :
    ∀ κ : Cardinal.{0}, ℵ₀ ≤ κ →
      ((∃ (Y : Type) (F : Set (Set Y)), IsCofinalKurepaFamily F ∧ #F = κ) ↔
        ∃ (X : Type) (_ : TopologicalSpace X), T2Space X ∧ IsOmegaBounded X ∧
          (∀ x : X, ∃ U : Set X, x ∈ U ∧ IsOpen U ∧ MetrizableSpace U) ∧
          IsLeast {c | ∃ B : Set (Set X), IsTopologicalBasis B ∧ #B = c} κ)
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter25.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter25.lean#L69).

## `OpenProblemsInTopologyII.Chapter25.problem_463`

Open: stated without proof.

> Problem 9 (463). Is there a scattered countably compact $T_3$ space with a continuous
> surjection onto $[0,1]$? Scatteredness means that each
> nonempty subspace has an isolated point.

```lean
theorem problem_463 :
    ∃ (X : Type) (_ : TopologicalSpace X),
      T3Space X ∧ CountablyCompactSpace X ∧
        (∀ s : Set X, s.Nonempty → ∃ x : s, IsOpen ({x} : Set s)) ∧
        ∃ f : X → unitInterval, Continuous f ∧ Function.Surjective f
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter25.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter25.lean#L81).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter25.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter25.lean)
