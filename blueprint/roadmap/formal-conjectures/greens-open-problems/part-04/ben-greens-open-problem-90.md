---
declaration: theorem
origin: cited
lean: Green90.green_90.variants.construction, Green90.green_90.variants.obstruction, Green90.green_90
statement: formalized
---

# Ben Green's Open Problem 90

> Green, Eberhard and Mrazović obtained unpublished bounds allowing a small power of $\log p$
> and ruling out $p^{1/100}$. Ma, Tang and Xu determined the full range of $K$.
>
> *References:*
> - [Gr26] Ben Green, [100 Open Problems, Problem 90](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.90).
> - [MTX26] Jie Ma, Quanyu Tang and Max Wenqiang Xu,
>   [Almost Affine Invariance Over Prime Fields: Green Problem 90](https://arxiv.org/abs/2605.13454).

*Quoted from [FormalConjectures/GreensOpenProblems/90.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/90.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 solved. It also has 2 test statements and 2 API statements, counted here but not shown.

## `Green90.green_90.variants.construction`

Solved: stated here without proof.

> [MTX26, Proposition 3.1]. Every positive integer cutoff $K(p)=o(\log p)$ admits a
> family of sets of asymptotic density $1/2$ with uniformly vanishing normalized error.

```lean
theorem green_90.variants.construction (K : Nat.Primes → ℕ+)
    (hK : (fun p ↦ (K p : ℝ)) =o[primesAtTop] (fun p ↦ Real.log (p : ℝ))) :
    AdmitsAlmostInvariantSets K
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/90.lean, line 91](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/90.lean#L91).

## `Green90.green_90.variants.obstruction`

Solved: stated here without proof.

> The uniform obstruction from [MTX26, Proposition 2.1]. For every fixed $c>0$, some
> $\varepsilon>0$ works for all sufficiently large primes. If $K \ge c\log p$, every set
> within $\varepsilon$ of half density has normalized error greater than $\varepsilon$.

```lean
theorem green_90.variants.obstruction (c : ℝ) (hc : 0 < c) :
    ∃ ε > (0 : ℝ), ∀ᶠ (p : Nat.Primes) in primesAtTop, ∀ (K : ℕ+) (A : Finset (ZMod p)),
      c * Real.log (p : ℝ) ≤ (K : ℝ) → |(A.card : ℝ) / (p : ℝ) - 1 / 2| ≤ ε →
      ε < (maxAffineError A K : ℝ) / (p : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/90.lean, line 100](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/90.lean#L100).

## `Green90.green_90`

Proved here.

> Which cutoffs allow a set of density $1/2$ to be almost invariant under every permitted
> affine map? [MTX26, Theorem 1.2] answers [Gr26, Problem 90] with $K(p)=o(\log p)$.
> Here density $1/2$ means $|A_p|/p \to 1/2$.

```lean
theorem green_90 (K : Nat.Primes → ℕ+) : AdmitsAlmostInvariantSets K ↔ green_90.answer K
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/90.lean, line 114](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/90.lean#L114).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/GreensOpenProblems/90.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/90.lean)
- [100 Open Problems, Problem 90](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.90)
