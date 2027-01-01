---
declaration: theorem
origin: cited
lean: Erdos217.erdos_217, Erdos217.erdos_217.variants.eventually_impossible
statement: formalized
---

# Erdős Problem 217

> *Reference:* [Erdős Problem 217](https://www.erdosproblems.com/217)

*Quoted from [FormalConjectures/ErdosProblems/217.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/217.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/217](https://www.erdosproblems.com/217).

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Erdos217.erdos_217`

Open: stated without proof.

> For which $n$ do there exist $n$ points in $\mathbb{R}^2$, no three on a line and no four on
> a circle, that determine $n-1$ distinct distances whose multiplicities are
> $1,2,\ldots,n-1$? The condition $n>0$ excludes the empty configuration, since the
> requested number $n-1$ of distances is nonnegative.

```lean
theorem erdos_217 : erdos_217.answer = {n : ℕ | 0 < n ∧ ∃ P : Finset ℝ²,
    P.card = n ∧ InGeneralPosition (P : Set ℝ²) ∧
      (distanceSet P).card = n - 1 ∧
      (distanceSet P).image (distanceMultiplicity P) = Finset.Icc 1 (n - 1)}
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/217.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/217.lean#L40).

## `Erdos217.erdos_217.variants.eventually_impossible`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000240](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000240).

> Erdős believed that crescent configurations do not exist for all sufficiently large $n$.
>
> David Avezzano gave a Lean proof, registered as
> [PALOMAR-2026-12-24-000240](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000240).

```lean
theorem erdos_217.variants.eventually_impossible :
    ∃ N : ℕ, ∀ n ≥ N, ¬ (0 < n ∧ ∃ P : Finset ℝ²,
      P.card = n ∧ InGeneralPosition (P : Set ℝ²) ∧
        (distanceSet P).card = n - 1 ∧
        (distanceSet P).image (distanceMultiplicity P) = Finset.Icc 1 (n - 1))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/217.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/217.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/217.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/217.lean)
- [erdosproblems.com/217](https://www.erdosproblems.com/217)
