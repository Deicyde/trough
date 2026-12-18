---
declaration: theorem
origin: cited
lean: OpenProblemsInTopologyII.Chapter19.problem_405, OpenProblemsInTopologyII.Chapter19.problem_406, OpenProblemsInTopologyII.Chapter19.problem_407, OpenProblemsInTopologyII.Chapter19.problem_408, OpenProblemsInTopologyII.Chapter19.problem_407_c_set, OpenProblemsInTopologyII.Chapter19.problem_409, OpenProblemsInTopologyII.Chapter19.problem_407_veksler, OpenProblemsInTopologyII.Chapter19.problem_410, OpenProblemsInTopologyII.Chapter19.problem_410_bounding, OpenProblemsInTopologyII.Chapter19.problem_412, OpenProblemsInTopologyII.Chapter19.problem_413
statement: formalized
---

# Completely separable MAD families

> Michael Hrušák and Petr Simon, [Completely separable MAD families](
> https://www.matmor.unam.mx/~michael/reprints_files/completely_separable.pdf),
> in E. Pearl (ed.), *Open Problems in Topology II*, Elsevier, 2007, Chapter 19, pp. 179–184.
>
> Questions asking for a construction in ZFC are stated as existence questions without
> additional set-theoretic hypotheses. Problems 5 and 7 are topological versions of Problem 3.
>
> * S. Shelah, *MAD saturated families and SANE player*, Canad. J. Math. 63 (2011), 1416–1435.
> * D. Chodounský and O. Guzmán, *Indestructibility of ideals and MAD families*,
>   Ann. Pure Appl. Logic 172 (2021), 102905, Definition 5 and Proposition 20.

*Quoted from [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 11 research or textbook statements: 11 open.

## `OpenProblemsInTopologyII.Chapter19.problem_405`

Open: stated without proof.

> Problem 1. Is there a completely separable MAD family on $\omega$?

```lean
theorem problem_405 : ∃ 𝒜, IsCompletelySeparableMAD 𝒜
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean#L56).

## `OpenProblemsInTopologyII.Chapter19.problem_406`

Open: stated without proof.

> Problem 2. For which cardinals $\kappa$ does a $\kappa$-partitionable MAD family exist?

```lean
theorem problem_406 : {κ | ∃ 𝒜, IsPartitionableMAD κ 𝒜} = problem_406.answer
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean#L75).

## `OpenProblemsInTopologyII.Chapter19.problem_407`

Open: stated without proof.

> Problem 3. Does $I^+(\mathcal A)$ have an almost disjoint refinement for every
> MAD family $\mathcal A$?

```lean
theorem problem_407 : ∀ 𝒜, IsMAD 𝒜 → HasADRefinement 𝒜
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean#L86).

## `OpenProblemsInTopologyII.Chapter19.problem_408`

Open: stated without proof.

> Problem 4. Assuming the refinement property of Problem 3, does every nowhere MAD
> family extend to a completely separable MAD family?

```lean
theorem problem_408 :
    (∀ 𝒜, IsMAD 𝒜 → HasADRefinement 𝒜) →
      ∀ 𝒜, IsNowhereMAD 𝒜 → ∃ ℬ, 𝒜 ⊆ ℬ ∧ IsCompletelySeparableMAD ℬ
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean#L92).

## `OpenProblemsInTopologyII.Chapter19.problem_407_c_set`

Open: stated without proof.

> Problem 5. Is every nowhere dense subset of $\omega^*$ a $\mathfrak c$-set?

```lean
theorem problem_407_c_set : ∀ S, IsNowhereDense S → IsKappaSet 𝔠 S
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean, line 108](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean#L108).

## `OpenProblemsInTopologyII.Chapter19.problem_409`

Open: stated without proof.

> Problem 6. Is every nowhere dense subset of $\omega^*$ a $2$-set?

```lean
theorem problem_409 : ∀ S, IsNowhereDense S → IsKappaSet 2 S
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean, line 113](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean#L113).

## `OpenProblemsInTopologyII.Chapter19.problem_407_veksler`

Open: stated without proof.

> Problem 7. Does the Veksler order on nowhere dense subsets of $\omega^*$ have
> no maximal elements? The smaller set must be nowhere dense in the larger one.

```lean
theorem problem_407_veksler :
    ∀ C : Set Remainder, IsNowhereDense C →
      ∃ D : Set Remainder, IsNowhereDense D ∧ C ⊂ D ∧
        IsNowhereDense (Subtype.val ⁻¹' C : Set D)
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean, line 119](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean#L119).

## `OpenProblemsInTopologyII.Chapter19.problem_410`

Open: stated without proof.

> Problem 8, first part. Does a totally MAD family exist?

```lean
theorem problem_410 : ∃ 𝒜, IsTotallyMAD 𝒜
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean, line 137](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean#L137).

## `OpenProblemsInTopologyII.Chapter19.problem_410_bounding`

Open: stated without proof.

> Problem 8, second part. Does $\mathfrak b = \aleph_1$ imply the existence of a
> totally MAD family? Here $\mathfrak b$ is the least size of a family of functions
> from $\omega$ to $\omega$ unbounded under eventual domination.

```lean
theorem problem_410_bounding :
    IsLeast {κ | ∃ F : Set (ℕ → ℕ), #F = κ ∧ ∀ g : ℕ → ℕ, ∃ f ∈ F, ¬ f ≤ᶠ[atTop] g} ℵ₁ →
      ∃ 𝒜, IsTotallyMAD 𝒜
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean, line 144](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean#L144).

## `OpenProblemsInTopologyII.Chapter19.problem_412`

Open: stated without proof.

> Problem 10. Is there a Cohen-indestructible MAD family? We use the characterization
> on p. 182 by somewhere dense preimages in the rationals.

```lean
theorem problem_412 :
    ∃ 𝒜, IsMAD 𝒜 ∧ ∀ f : ℚ → ℕ, ∃ A ∈ 𝒜, ¬ IsNowhereDense (f ⁻¹' A)
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [54 General topology](../../by-subject/part-02/54-general-topology/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean, line 152](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean#L152).

## `OpenProblemsInTopologyII.Chapter19.problem_413`

Open: stated without proof.

> Problem 11. Is there a Sacks-indestructible MAD family? By Proposition 20 of
> Chodounský and Guzmán, the ideal it generates together with finite sets must not
> be Katětov below the trace of the countable ideal on Cantor space.

```lean
theorem problem_413 :
    ∃ 𝒜, IsMAD 𝒜 ∧ ∀ f : List Bool → ℕ, ∃ X : Set ℕ,
      (∃ ℬ ⊆ 𝒜, ℬ.Finite ∧ (X \ ⋃₀ ℬ).Finite) ∧ ¬ (branchSet (f ⁻¹' X)).Countable
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md). Declared in [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean, line 164](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean#L164).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Books/OpenProblemsInTopologyII/Chapter19.lean)
