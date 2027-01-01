---
declaration: theorem
origin: cited
lean: Erdos623.erdos_623, Erdos623.erdos_623.variants.lt_aleph_omega
statement: formalized
---

# Erdős Problem 623

> *References:*
> - [erdosproblems.com/623](https://www.erdosproblems.com/623)
> - [ErHa58] Erdős, P. and Hajnal, A., *On the structure of set mappings*. Acta Math. Acad. Sci.
>   Hungar. (1958), 111-133.
> - [Er99] Erdős, Paul, *A selection of problems and results in combinatorics*. Combin. Probab.
>   Comput. (1999), 1-6.
> - [Ko84] Koepke, P., *The consistency strength of the free-subset property for
>   $\omega_\omega$*. J. Symbolic Logic 49 (1984), 1198-1204.
> - [Le26] Lee, S., *Erdős Problem 623 and the free-subset property* (2026).
>   [GitHub](https://github.com/lsngchl/Erdos623/blob/fabea68c8296ce1f538e88bf5c8d4a302dc39c32/main.pdf)

*Quoted from [FormalConjectures/ErdosProblems/623.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/623.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/623](https://www.erdosproblems.com/623).

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Erdos623.erdos_623`

Open: stated without proof.

> Let $X$ be a set of cardinality $\aleph_\omega$ and $f$ be a function from the finite subsets of
> $X$ to $X$ such that $f(A)\not\in A$ for all $A$. Must there exist an infinite $Y\subseteq X$
> that is independent - that is, for all finite $B\subset Y$ we have $f(B)\not\in Y$?
>
> Erdős suggested in [Er99] that this problem is 'perhaps undecidable'. Lee [Le26] showed that, over
> ZFC, a positive answer is equivalent to Koepke's free-subset property
> $\mathrm{Fr}_\omega(\aleph_\omega, \omega)$. By Koepke [Ko84], a positive answer is then
> equiconsistent with a measurable cardinal, and the answer is no in $L$. So the question is
> **independent of ZFC** if a measurable cardinal is consistent.

```lean
theorem erdos_623 : ∀ (X : Type u) (hX : #X = ℵ_ ω)
    (f : Finset X → X), (∀ A : Finset X, f A ∉ A) →
    (∃ Y : Set X, Set.Infinite Y ∧ (∀ (B : Finset X), ↑B ⊆ Y → f B ∉ Y))
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md). Declared in [FormalConjectures/ErdosProblems/623.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/623.lean#L54).

## `Erdos623.erdos_623.variants.lt_aleph_omega`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000007](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000007).

> Erdős and Hajnal [ErHa58] proved that the answer is no if $|X| < \aleph_\omega$: there is an
> $f$ with $f(A) \notin A$ for all finite $A$ and no infinite independent set. We require $X$ to be
> infinite, since for finite $X$ no such $f$ exists (take $A = X$).

```lean
theorem erdos_623.variants.lt_aleph_omega (X : Type u) (hX₀ : ℵ₀ ≤ #X) (hX : #X < ℵ_ ω) :
    ∃ f : Finset X → X, (∀ A : Finset X, f A ∉ A) ∧
      ∀ Y : Set X, Y.Infinite → ∃ B : Finset X, ↑B ⊆ Y ∧ f B ∈ Y
```

Category `research solved`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md). Declared in [FormalConjectures/ErdosProblems/623.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/623.lean#L67).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/623.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/623.lean)
- [erdosproblems.com/623](https://www.erdosproblems.com/623)
