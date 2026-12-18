---
declaration: theorem
origin: cited
lean: OpenProblemsInTopologyII.Chapter13.problem_336, OpenProblemsInTopologyII.Chapter13.problem_336_hereditary, OpenProblemsInTopologyII.Chapter13.problem_337, OpenProblemsInTopologyII.Chapter13.problem_338, OpenProblemsInTopologyII.Chapter13.problem_339, OpenProblemsInTopologyII.Chapter13.problem_339_tychonoff, OpenProblemsInTopologyII.Chapter13.problem_340, OpenProblemsInTopologyII.Chapter13.problem_341, OpenProblemsInTopologyII.Chapter13.problem_341_tychonoff, OpenProblemsInTopologyII.Chapter13.problem_343, OpenProblemsInTopologyII.Chapter13.problem_344, OpenProblemsInTopologyII.Chapter13.problem_344_hausdorff, OpenProblemsInTopologyII.Chapter13.problem_344_regular, OpenProblemsInTopologyII.Chapter13.problem_344_tychonoff
statement: formalized
---

# On D-spaces

> *Reference:* T. Eisworth, *On D-spaces*, in E. Pearl (ed.), *Open Problems in Topology II*,
> Elsevier, 2007, Chapter 13, pp. 129–134. The problem numbers are the marginal numbers in
> the book. Regular spaces are taken to be $T_3$. Question 9 explicitly varies separation.
>
> B. Tsaban, [A solution of the D-space Problem](https://arxiv.org/abs/2609.08039),
> Theorem 1.1 and §5, gives a counterexample under CH to Questions 1, 2, 4 and 6, and
> an example under CH for Question 3. We state the underlying questions without CH.
> The independence result with a prescribed cardinality $\aleph_1$ does not establish
> independence of the unrestricted questions.

*Quoted from [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 14 research or textbook statements: 14 open. It also has 1 test statement, counted here but not shown.

## `OpenProblemsInTopologyII.Chapter13.problem_336`

Open: stated without proof.

> Question 1. Is every regular Lindelöf space a $D$-space?

```lean
theorem problem_336 :
    ∀ (X : Type*) (_ : TopologicalSpace X), T3Space X → LindelofSpace X → IsDSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean#L58).

## `OpenProblemsInTopologyII.Chapter13.problem_336_hereditary`

Open: stated without proof.

> Question 1, hereditary variant. Is every regular hereditarily Lindelöf space a $D$-space?

```lean
theorem problem_336_hereditary :
    ∀ (X : Type*) (_ : TopologicalSpace X),
      T3Space X → HereditarilyLindelofSpace X → IsDSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean#L64).

## `OpenProblemsInTopologyII.Chapter13.problem_337`

Open: stated without proof.

> Question 2. Is every regular paracompact space a $D$-space?

```lean
theorem problem_337 :
    ∀ (X : Type*) (_ : TopologicalSpace X), T3Space X → ParacompactSpace X → IsDSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean, line 71](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean#L71).

## `OpenProblemsInTopologyII.Chapter13.problem_338`

Open: stated without proof.

> Question 3. Is there a regular subparacompact or metacompact space that fails
> to be a $D$-space?

```lean
theorem problem_338 :
    ∃ (X : Type*) (_ : TopologicalSpace X), T3Space X ∧
      (IsSubparacompact X ∨ ∀ C : Set (Set X), CoversByOpens C → HasPointFiniteRefinement C) ∧
      ¬ IsDSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean, line 105](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean#L105).

## `OpenProblemsInTopologyII.Chapter13.problem_339`

Open: stated without proof.

> Question 4. Is every countably metacompact weakly $\theta$-refinable regular
> space a $D$-space?

```lean
theorem problem_339 :
    ∀ (X : Type*) (_ : TopologicalSpace X), T3Space X → IsCountablyMetacompact X →
      IsWeaklyThetaRefinable X → IsDSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean, line 121](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean#L121).

## `OpenProblemsInTopologyII.Chapter13.problem_339_tychonoff`

Open: stated without proof.

> Question 4, Tychonoff variant. Is every countably metacompact weakly
> $\theta$-refinable Tychonoff space a $D$-space?

```lean
theorem problem_339_tychonoff :
    ∀ (X : Type*) (_ : TopologicalSpace X), T35Space X → IsCountablyMetacompact X →
      IsWeaklyThetaRefinable X → IsDSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean, line 129](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean#L129).

## `OpenProblemsInTopologyII.Chapter13.problem_340`

Open: stated without proof.

> Question 5. Is every regular countably metacompact $\sigma$-metrizable space a
> $D$-space? The metrizable subspaces need not be closed.

```lean
theorem problem_340 :
    ∀ (X : Type*) (_ : TopologicalSpace X), T3Space X → IsCountablyMetacompact X →
      (∃ s : ℕ → Set X, (⋃ n, s n) = univ ∧ ∀ n, TopologicalSpace.MetrizableSpace (s n)) →
      IsDSpace X
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean, line 137](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean#L137).

## `OpenProblemsInTopologyII.Chapter13.problem_341`

Open: stated without proof.

> Question 6. Is every regular screenable space a $D$-space?

```lean
theorem problem_341 :
    ∀ (X : Type*) (_ : TopologicalSpace X), T3Space X → IsScreenable X → IsDSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean, line 152](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean#L152).

## `OpenProblemsInTopologyII.Chapter13.problem_341_tychonoff`

Open: stated without proof.

> Question 6, Tychonoff variant. Is every screenable Tychonoff space a $D$-space?

```lean
theorem problem_341_tychonoff :
    ∀ (X : Type*) (_ : TopologicalSpace X), T35Space X → IsScreenable X → IsDSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean, line 158](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean#L158).

## `OpenProblemsInTopologyII.Chapter13.problem_343`

Open: stated without proof.

> Question 8. If $X$ is Tychonoff and $C_p(X)$ is Lindelöf, is $C_p(X)$ a $D$-space?
> The functions carry the subspace topology from $\mathbb R^X$.

```lean
theorem problem_343 :
    ∀ (X : Type*) (_ : TopologicalSpace X), T35Space X →
      LindelofSpace {f : X → ℝ // Continuous f} → IsDSpace {f : X → ℝ // Continuous f}
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean, line 167](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean#L167).

## `OpenProblemsInTopologyII.Chapter13.problem_344`

Open: stated without proof.

> Question 9. Is a $T_1$ space covered by two $D$-subspaces a $D$-space?
> [Soukup and Szeptycki](https://doi.org/10.4064/fm220-2-3) give a Hausdorff
> counterexample under $\diamondsuit$.

```lean
theorem problem_344 :
    ∀ (X : Type*) (_ : TopologicalSpace X), T1Space X → IsUnionOfTwoDSpaces X → IsDSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean, line 180](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean#L180).

## `OpenProblemsInTopologyII.Chapter13.problem_344_hausdorff`

Open: stated without proof.

> Question 9, Hausdorff variant. Is a Hausdorff space covered by two $D$-subspaces
> a $D$-space? The counterexample under $\diamondsuit$ applies here as well.

```lean
theorem problem_344_hausdorff :
    ∀ (X : Type*) (_ : TopologicalSpace X), T2Space X → IsUnionOfTwoDSpaces X → IsDSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean, line 187](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean#L187).

## `OpenProblemsInTopologyII.Chapter13.problem_344_regular`

Open: stated without proof.

> Question 9, regular variant. Is a regular space covered by two $D$-subspaces a $D$-space?

```lean
theorem problem_344_regular :
    ∀ (X : Type*) (_ : TopologicalSpace X), T3Space X → IsUnionOfTwoDSpaces X → IsDSpace X
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean, line 193](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean#L193).

## `OpenProblemsInTopologyII.Chapter13.problem_344_tychonoff`

Open: stated without proof.

> Question 9, Tychonoff variant. Is a Tychonoff space covered by two $D$-subspaces
> a $D$-space?

```lean
theorem problem_344_tychonoff :
    ∀ (X : Type*) (_ : TopologicalSpace X), T35Space X → IsUnionOfTwoDSpaces X → IsDSpace X
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean, line 200](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean#L200).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter13.lean)
- [A solution of the D-space Problem](https://arxiv.org/abs/2609.08039)
