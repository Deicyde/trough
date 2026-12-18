---
declaration: theorem
origin: cited
lean: OpenProblemsInTopologyII.Chapter26.problem_464, OpenProblemsInTopologyII.Chapter26.problem_465, OpenProblemsInTopologyII.Chapter26.problem_466, OpenProblemsInTopologyII.Chapter26.problem_467, OpenProblemsInTopologyII.Chapter26.problem_468, OpenProblemsInTopologyII.Chapter26.problem_469, OpenProblemsInTopologyII.Chapter26.problem_470, OpenProblemsInTopologyII.Chapter26.problem_471, OpenProblemsInTopologyII.Chapter26.problem_472, OpenProblemsInTopologyII.Chapter26.problem_473, OpenProblemsInTopologyII.Chapter26.problem_474, OpenProblemsInTopologyII.Chapter26.problem_475, OpenProblemsInTopologyII.Chapter26.problem_476, OpenProblemsInTopologyII.Chapter26.problem_477, OpenProblemsInTopologyII.Chapter26.problem_478, OpenProblemsInTopologyII.Chapter26.problem_479, OpenProblemsInTopologyII.Chapter26.problem_480, OpenProblemsInTopologyII.Chapter26.problem_481, OpenProblemsInTopologyII.Chapter26.problem_482, OpenProblemsInTopologyII.Chapter26.problem_483, OpenProblemsInTopologyII.Chapter26.problem_484, OpenProblemsInTopologyII.Chapter26.problem_485
statement: formalized
---

# Linearly Lindelöf problems

> *Reference:* Elliott Pearl, *Linearly Lindelöf problems*, in E. Pearl (ed.),
> *Open Problems in Topology II*, Elsevier, 2007, Chapter 26, pp. 225–231.
>
> Regular and normal spaces here are $T_1$, and locally compact spaces are Hausdorff.
> We take the spaces in Pavlov's Questions 11–13 to be Tychonoff, the factors in
> Question 17 to be regular as in Moore's Michael space construction, and the space in
> Question 18 to be Hausdorff. Pearl does not specify separation axioms in these questions.
> Questions asking for a ZFC result are stated without additional set-theoretic hypotheses.

*Quoted from [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 22 research or textbook statements: 22 open.

## `OpenProblemsInTopologyII.Chapter26.problem_464`

Open: stated without proof.

> Question 1 (464). Is every normal linearly Lindelöf space Lindelöf?

```lean
theorem problem_464 :
    ∀ (X : Type) (_ : TopologicalSpace X), T4Space X → LinearlyLindelof X → LindelofSpace X
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L47).

## `OpenProblemsInTopologyII.Chapter26.problem_465`

Open: stated without proof.

> Question 2 (465, Kojman and Lubitch). Is there a sequentially linearly Lindelöf
> Hausdorff space which is not Lindelöf?

```lean
theorem problem_465 :
    ∃ (X : Type) (_ : TopologicalSpace X), T2Space X ∧ SequentiallyLinearlyLindelof X ∧
      ¬ LindelofSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L75).

## `OpenProblemsInTopologyII.Chapter26.problem_466`

Open: stated without proof.

> Question 3 (466). Is every regular discretely Lindelöf space Lindelöf?

```lean
theorem problem_466 :
    ∀ (X : Type) (_ : TopologicalSpace X), T3Space X → DiscretelyLindelof X → LindelofSpace X
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L86).

## `OpenProblemsInTopologyII.Chapter26.problem_467`

Open: stated without proof.

> Question 3 (467). Is every Tychonoff discretely Lindelöf space Lindelöf?

```lean
theorem problem_467 :
    ∀ (X : Type) (_ : TopologicalSpace X), T35Space X → DiscretelyLindelof X → LindelofSpace X
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L92).

## `OpenProblemsInTopologyII.Chapter26.problem_468`

Open: stated without proof.

> Question 3 (468). Is every normal discretely Lindelöf space Lindelöf?

```lean
theorem problem_468 :
    ∀ (X : Type) (_ : TopologicalSpace X), T4Space X → DiscretelyLindelof X → LindelofSpace X
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 98](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L98).

## `OpenProblemsInTopologyII.Chapter26.problem_469`

Open: stated without proof.

> Question 4 (469). Is every locally compact discretely Lindelöf space Lindelöf?

```lean
theorem problem_469 :
    ∀ (X : Type) (_ : TopologicalSpace X), T2Space X → LocallyCompactSpace X →
      DiscretelyLindelof X → LindelofSpace X
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 104](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L104).

## `OpenProblemsInTopologyII.Chapter26.problem_470`

Open: stated without proof.

> Question 5 (470). Does every first countable $\omega_1$-Lindelöf Hausdorff space
> have cardinality at most the continuum?

```lean
theorem problem_470 :
    ∀ (X : Type) (_ : TopologicalSpace X), T2Space X → FirstCountableTopology X →
      OmegaOneLindelof X → #X ≤ 𝔠
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 119](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L119).

## `OpenProblemsInTopologyII.Chapter26.problem_471`

Open: stated without proof.

> Question 6 (471). Does every separable $\omega_1$-Lindelöf Hausdorff space of countable
> tightness and countable pseudocharacter have cardinality at most the continuum?
> Countable pseudocharacter means that each singleton is a $G_\delta$ set.

```lean
theorem problem_471 :
    ∀ (X : Type) (_ : TopologicalSpace X), T2Space X → SeparableSpace X → OmegaOneLindelof X →
      (∀ (A : Set X) (x : X), x ∈ closure A → ∃ B ⊆ A, B.Countable ∧ x ∈ closure B) →
      HasGδSingletons X → #X ≤ 𝔠
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 130](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L130).

## `OpenProblemsInTopologyII.Chapter26.problem_472`

Open: stated without proof.

> Question 7 (472). Does every compact Hausdorff space of Hušek number at most
> $\aleph_1$ have cardinality at most the continuum?

```lean
theorem problem_472 :
    ∀ (X : Type) (_ : TopologicalSpace X), T2Space X → CompactSpace X →
      HusekLEAlephOne X → #X ≤ 𝔠
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 148](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L148).

## `OpenProblemsInTopologyII.Chapter26.problem_473`

Open: stated without proof.

> Question 8 (473). Is every compact Hausdorff space of Hušek number at most $\aleph_1$
> sequential?

```lean
theorem problem_473 :
    ∀ (X : Type) (_ : TopologicalSpace X), T2Space X → CompactSpace X →
      HusekLEAlephOne X → SequentialSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 158](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L158).

## `OpenProblemsInTopologyII.Chapter26.problem_474`

Open: stated without proof.

> Question 9 (474). Is a compact Hausdorff space metrizable if the complement of its
> diagonal in its square is linearly Lindelöf?

```lean
theorem problem_474 :
    ∀ (X : Type) (_ : TopologicalSpace X), T2Space X → CompactSpace X →
      LinearlyLindelof {p : X × X // p.1 ≠ p.2} → MetrizableSpace X
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 168](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L168).

## `OpenProblemsInTopologyII.Chapter26.problem_475`

Open: stated without proof.

> Question 10 (475). Is there a realcompact linearly Lindelöf space that is not Lindelöf?

```lean
theorem problem_475 :
    ∃ (X : Type) (_ : TopologicalSpace X), Realcompact X ∧ LinearlyLindelof X ∧
      ¬ LindelofSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 179](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L179).

## `OpenProblemsInTopologyII.Chapter26.problem_476`

Open: stated without proof.

> Question 11 (476, Pavlov). Does $\aleph_\omega < \mathfrak c$ suffice for a first
> countable linearly Lindelöf Tychonoff space that is not Lindelöf?

```lean
theorem problem_476 :
    ((ℵ_ ω : Cardinal.{0}) < 𝔠) →
      ∃ (X : Type) (_ : TopologicalSpace X), T35Space X ∧ FirstCountableTopology X ∧
        LinearlyLindelof X ∧ ¬ LindelofSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 189](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L189).

## `OpenProblemsInTopologyII.Chapter26.problem_477`

Open: stated without proof.

> Question 11 (477, Pavlov). Does $2^{\aleph_\omega} = \mathfrak c$ suffice for a first
> countable linearly Lindelöf Tychonoff space that is not Lindelöf?

```lean
theorem problem_477 :
    ((2 : Cardinal.{0}) ^ (ℵ_ ω) = 𝔠) →
      ∃ (X : Type) (_ : TopologicalSpace X), T35Space X ∧ FirstCountableTopology X ∧
        LinearlyLindelof X ∧ ¬ LindelofSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 200](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L200).

## `OpenProblemsInTopologyII.Chapter26.problem_478`

Open: stated without proof.

> Question 12 (478, Pavlov). Does $\aleph_\omega < \mathfrak c$ suffice for a linearly
> Lindelöf Tychonoff space of countable pseudocharacter which is not Lindelöf?

```lean
theorem problem_478 :
    ((ℵ_ ω : Cardinal.{0}) < 𝔠) →
      ∃ (X : Type) (_ : TopologicalSpace X), T35Space X ∧ HasGδSingletons X ∧
        LinearlyLindelof X ∧ ¬ LindelofSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 211](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L211).

## `OpenProblemsInTopologyII.Chapter26.problem_479`

Open: stated without proof.

> Question 13 (479, Pavlov). Is there a pseudocompact first countable linearly Lindelöf
> Tychonoff space that is not Lindelöf? Pseudocompactness means every continuous real-valued
> function is bounded.

```lean
theorem problem_479 :
    ∃ (X : Type) (_ : TopologicalSpace X), T35Space X ∧ FirstCountableTopology X ∧
      LinearlyLindelof X ∧ ¬ LindelofSpace X ∧
      ∀ f : X → ℝ, Continuous f → ∃ M : ℝ, ∀ x, |f x| ≤ M
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 223](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L223).

## `OpenProblemsInTopologyII.Chapter26.problem_480`

Open: stated without proof.

> Question 14 (480). Is every locally compact first countable linearly Lindelöf
> Hausdorff space Lindelöf?

```lean
theorem problem_480 :
    ∀ (X : Type) (_ : TopologicalSpace X), T2Space X → LocallyCompactSpace X →
      FirstCountableTopology X → LinearlyLindelof X → LindelofSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 234](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L234).

## `OpenProblemsInTopologyII.Chapter26.problem_481`

Open: stated without proof.

> Question 15 (481). Is there a nonmetrizable linearly Lindelöf space with a base of
> countable order? The original paper of Arhangel'skiĭ and Buzyakova (reference [4]
> of the chapter) assumes Tychonoff spaces.

```lean
theorem problem_481 :
    ∃ (X : Type) (_ : TopologicalSpace X), T35Space X ∧ LinearlyLindelof X ∧
      HasBaseOfCountableOrder X ∧ ¬ MetrizableSpace X
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 254](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L254).

## `OpenProblemsInTopologyII.Chapter26.problem_482`

Open: stated without proof.

> Question 16 (482). Is every realcompact locally compact linearly Lindelöf space Lindelöf?

```lean
theorem problem_482 :
    ∀ (X : Type) (_ : TopologicalSpace X), Realcompact X → LocallyCompactSpace X →
      LinearlyLindelof X → LindelofSpace X
```

Category `research open`; AMS [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 263](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L263).

## `OpenProblemsInTopologyII.Chapter26.problem_483`

Open: stated without proof.

> Question 17 (483, Moore). Are there two regular Lindelöf spaces whose product is
> linearly Lindelöf but not Lindelöf?

```lean
theorem problem_483 :
    ∃ (X Y : Type) (_ : TopologicalSpace X) (_ : TopologicalSpace Y),
      T3Space X ∧ T3Space Y ∧ LindelofSpace X ∧ LindelofSpace Y ∧
      LinearlyLindelof (X × Y) ∧ ¬ LindelofSpace (X × Y)
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 273](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L273).

## `OpenProblemsInTopologyII.Chapter26.problem_484`

Open: stated without proof.

> Question 18 (484, Moore). Is there a linearly Lindelöf Hausdorff space of cardinality
> $\aleph_\omega$ which is not Lindelöf?

```lean
theorem problem_484 :
    ∃ (X : Type) (_ : TopologicalSpace X), T2Space X ∧ #X = ℵ_ ω ∧
      LinearlyLindelof X ∧ ¬ LindelofSpace X
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 284](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L284).

## `OpenProblemsInTopologyII.Chapter26.problem_485`

Open: stated without proof.

> Question 19 (485, Moore). Is there a normal linearly Lindelöf space of weight
> $\aleph_\omega$ which is not Lindelöf?

```lean
theorem problem_485 :
    ∃ (X : Type) (_ : TopologicalSpace X), T4Space X ∧ LinearlyLindelof X ∧
      ¬ LindelofSpace X ∧ weight X = ℵ_ ω
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean, line 294](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean#L294).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter26.lean)
