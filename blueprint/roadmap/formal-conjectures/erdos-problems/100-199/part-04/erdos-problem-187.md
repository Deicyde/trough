---
declaration: theorem
origin: cited
lean: Erdos187.erdos_187, Erdos187.monochromaticAP_above, Erdos187.constant_isAdmissible, Erdos187.exists_uniform_difference_bound, Erdos187.exists_admissible_tendsto
statement: formalized
---

# Erdős Problem 187

> *Reference:* [erdosproblems.com/187](https://www.erdosproblems.com/187)
>
> Originally asked by Cohen. Determine the optimal growth of the length guaranteed
> for infinitely many positive common differences in every two-colouring of the integers.

*Quoted from [FormalConjectures/ErdosProblems/187.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/187.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/187](https://www.erdosproblems.com/187).

The file states 5 research or textbook statements: 1 open and 4 solved. It also has 15 API statements, counted here but not shown.

## `Erdos187.erdos_187`

Open: stated without proof.

> Find the best function $f(d)$ such that, in any 2-colouring of the integers, at least
> one colour class contains an arithmetic progression with common difference $d$ of length
> $f(d)$ for infinitely many $d$.

```lean
theorem erdos_187 :
    (erdos_187.answer : Set (ℕ → ℕ)) = {f | IsAdmissible f}
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/187.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/187.lean#L53).

## `Erdos187.monochromaticAP_above`

Proved here.

> Van der Waerden's theorem gives a progression of every fixed length whose
> positive common difference exceeds any prescribed bound.

```lean
theorem monochromaticAP_above (C : ℤ → Bool) (k N : ℕ) :
    ∃ d > N, ∃ b : Bool, HasMonochromaticAP C b d k
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/187.lean, line 111](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/187.lean#L111).

## `Erdos187.constant_isAdmissible`

Proved here.

> Every constant length function is admissible, by van der Waerden's theorem.

```lean
theorem constant_isAdmissible (k : ℕ) : IsAdmissible (fun _ => k)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/187.lean, line 124](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/187.lean#L124).

## `Erdos187.exists_uniform_difference_bound`

Proved here.

> A uniform bound on the difference for progressions of a fixed length.

```lean
theorem exists_uniform_difference_bound (k : ℕ) :
    ∃ D : ℕ, ∀ C : ℤ → Bool,
      ∃ d : ℕ, 0 < d ∧ d ≤ D ∧ ∃ b : Bool, HasMonochromaticAP C b d k
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/187.lean, line 161](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/187.lean#L161).

## `Erdos187.exists_admissible_tendsto`

Proved here.

> Van der Waerden's theorem supplies a single admissible length function tending
> to infinity. It does not determine the optimal rate of growth.

```lean
theorem exists_admissible_tendsto : ∃ f : ℕ → ℕ,
    IsAdmissible f ∧ Tendsto f atTop atTop
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/187.lean, line 264](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/187.lean#L264).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/187.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/187.lean)
- [erdosproblems.com/187](https://www.erdosproblems.com/187)
