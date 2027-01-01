---
declaration: theorem
origin: cited
lean: Green89.green_89, Green89.green_89.variants.exponential, Green89.green_89.variants.majority_lower_bound
statement: formalized
---

# Ben Green's Open Problem 89

> *References:*
> - [Gr26] Ben Green, [100 Open Problems, Problem 89](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.89).
> - [GS16] Ben Green and Tom Sanders, [Fourier uniformity on subspaces](https://arxiv.org/abs/1510.08739).
> - [CF13] David Conlon and Jacob Fox, [Graph removal lemmas](https://arxiv.org/abs/1211.3487),
>   Lemma 3.6.
> - [IW23] Siddharth Iyer and Michael Whitmeyer,
>   [Searching for Regularity in Bounded Functions](https://arxiv.org/abs/2207.13312), Lemma 4.11.

*Quoted from [FormalConjectures/GreensOpenProblems/89.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/89.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open and 2 solved. It also has 2 test statements and 5 API statements, counted here but not shown.

## `Green89.green_89`

Open: stated without proof.

> [Gr26, Problem 89] asks for moderately small codimension without prescribing a rate.
> In the polynomial interpretation, do absolute constants $C,k>0$ suffice for a bound
> $C(1/\varepsilon)^k$? We require a positive-dimensional witness whenever the ambient
> dimension exceeds this budget.

```lean
theorem green_89 :
    ∃ C > (0 : ℝ), ∃ k : ℕ, 0 < k ∧ ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
      IsCodimBound ε (C * ε⁻¹ ^ k)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/89.lean, line 157](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/89.lean#L157).

## `Green89.green_89.variants.exponential`

Solved: stated here without proof.

> Manners' exponential upper bound, as reported in [Gr26, Problem 89].

```lean
theorem green_89.variants.exponential :
    ∃ C > (0 : ℝ), ∃ k : ℕ, 0 < k ∧ ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
      IsCodimBound ε ((2 : ℝ) ^ (C * ε⁻¹ ^ k))
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/89.lean, line 164](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/89.lean#L164).

## `Green89.green_89.variants.majority_lower_bound`

Solved: stated here without proof.

> For arbitrarily small $\varepsilon$, the strict majority set in an odd-dimensional
> binary cube forces every stable linear subspace to have codimension at least $c/\varepsilon$.
> This follows from [IW23, Lemma 4.11] for affine restrictions of the majority function.

```lean
theorem green_89.variants.majority_lower_bound :
    ∃ c > (0 : ℝ), ∀ δ > (0 : ℝ), ∃ ε ∈ Set.Ioo (0 : ℝ) δ, ∃ n : ℕ, Odd n ∧
      ∀ V : Submodule (ZMod 2) (𝔽₂ n),
        IsCodimOneStable {x | n < 2 * (Finset.univ.filter fun i ↦ x i = 1).card} V ε →
          c / ε ≤ ((n - Module.finrank (ZMod 2) V : ℕ) : ℝ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/89.lean, line 173](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/89.lean#L173).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/GreensOpenProblems/89.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/89.lean)
- [100 Open Problems, Problem 89](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.89)
