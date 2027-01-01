---
declaration: theorem
origin: cited
lean: Green94.green_94_outer_measure, Green94.green_94, Green94.green_94.variants.dyadic_affine_avoidance
statement: formalized
---

# Ben Green's Open Problem 94

> *Reference:*
> - [Ben Green's Open Problem 94](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.94)
> - [erdosproblems.com/120](https://www.erdosproblems.com/120)
> - [OAI26a] OpenAI, *The dyadic case of the Erdős similarity conjecture*.
>   OpenAI Math Release preprint (2026).
>   https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-dyadic-case-of-the-Erdos-similarity-conjecture-September-25-2026/paper.pdf

*Quoted from [FormalConjectures/GreensOpenProblems/94.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/94.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 solved. It also has 1 test statement, counted here but not shown.

## `Green94.green_94_outer_measure`

Solved: stated here; a Lean proof is at [https://github.com/google-deepmind/formal-conjectures/blob/153d79d6c82c76fe1bee860742af800840c974d9/FormalConjectures/GreensOpenProblems/94.lean#L174](https://github.com/google-deepmind/formal-conjectures/blob/153d79d6c82c76fe1bee860742af800840c974d9/FormalConjectures/GreensOpenProblems/94.lean#L174).

> Let `A ⊂ R` be a set of positive outer measure. Does $A$ contain an affine copy of `{1, 1/2, 1/4, . . . }`?
>
> The answer is "no".

```lean
theorem green_94_outer_measure :
   ¬ ∀ A : Set ℝ,
   volume A > 0 →
   ∃ a b : ℝ, a ≠ 0 ∧ ∀ n : ℕ, a * (1 / 2^n) + b ∈ A
```

Category `research solved`; AMS [28 Measure and integration](../../by-subject/part-01/28-measure-and-integration/README.md). Declared in [FormalConjectures/GreensOpenProblems/94.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/94.lean#L44).

## `Green94.green_94`

Solved: stated here; a Lean proof is at [https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/MeasureTheory/DyadicAvoidance/Main.lean#L103](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/MeasureTheory/DyadicAvoidance/Main.lean#L103).

> Let `A ⊂ R` be a set of positive measure. Does $A$ contain an affine copy of `{1, 1/2, 1/4, . . . }`?
>
> The answer is "no": there are compact sets of measure arbitrarily close to $1$ in $[0, 1]$
> that contain no affine copy of $\{2^{-n} : n \geq 1\}$. This was proved by an internal OpenAI
> model in September 2026 [OAI26a]; see the linked Lean proof. The linked statement is
> `green_94.variants.dyadic_affine_avoidance`; see `green_94_of_dyadic_affine_avoidance`.

```lean
theorem green_94 :
   ¬ ∀ A : Set ℝ,
   MeasurableSet A ∧ volume A > 0 →
   ∃ a b : ℝ, a ≠ 0 ∧ ∀ n : ℕ, a * (1 / 2^n) + b ∈ A
```

Category `research solved`; AMS [28 Measure and integration](../../by-subject/part-01/28-measure-and-integration/README.md). Declared in [FormalConjectures/GreensOpenProblems/94.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/94.lean#L61).

## `Green94.green_94.variants.dyadic_affine_avoidance`

Solved: stated here without proof.

> The statement of the linked Lean proof, with its definition of the dyadic points unfolded: for
> every `0 < η < 1` there is a compact `E ⊆ [0, 1]` of measure greater than `1 - η` such that
> every affine copy `x + s 2^{-n}`, `s ≠ 0`, of $\{2^{-n} : n \geq 1\}$ has a point outside `E`.

```lean
theorem green_94.variants.dyadic_affine_avoidance :
    ∀ η : ℝ, 0 < η → η < 1 → ∃ E : Set ℝ,
      E ⊆ Set.Icc (0 : ℝ) 1 ∧ IsCompact E ∧
      MeasureTheory.volume E > ENNReal.ofReal (1 - η) ∧
      ∀ x s : ℝ, s ≠ 0 → ∃ n : ℕ, 1 ≤ n ∧
        x + s * (2 : ℝ)⁻¹ ^ n ∉ E
```

Category `research solved`; AMS [28 Measure and integration](../../by-subject/part-01/28-measure-and-integration/README.md). Declared in [FormalConjectures/GreensOpenProblems/94.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/94.lean#L73).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/GreensOpenProblems/94.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/94.lean)
- [Ben Green's Open Problem 94](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.94)
