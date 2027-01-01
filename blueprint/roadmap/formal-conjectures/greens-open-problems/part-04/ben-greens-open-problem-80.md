---
declaration: theorem
origin: cited
lean: Green80.green_80, Green80.green_80.variants.qualitative
statement: formalized
---

# Ben Green's Open Problem 80

> Find effective bounds in the classification of finite approximate groups. We use the global-group
> case of [BGT12, Theorem 2.10], which finds a large coset nilprogression in the fourth power of
> the approximate group.
>
> *References:*
> - [Ben Green's Open Problem 80](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.80)
> - [BGT12] E. Breuillard, B. Green and T. Tao,
>   [The structure of approximate groups](https://doi.org/10.1007/s10240-012-0043-9),
>   Publ. Math. IHÉS 116 (2012), 115–221. Definitions 2.3, 2.5, 2.6, 2.8 and Theorem 2.10.

*Quoted from [FormalConjectures/GreensOpenProblems/80.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/80.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 solved. It also has 3 API statements, counted here but not shown.

## `Green80.green_80`

Open: stated without proof.

> Find a computable $B(K)$ such that for every finite $K$-approximate subgroup $A$, the set $A^4$
> contains a coset nilprogression $P$ of rank and step at most $B(K)$, in $B(K)$-normal form, with
> $|A| \le B(K)|P|$.

```lean
theorem green_80 :
    Computable green_80.answer ∧
      ∀ (K : ℕ), 1 ≤ K → ∀ (G : Type*) [Group G] (A : Finset G),
        IsApproximateSubgroup (K : ℝ) (A : Set G) → HasStructure A (green_80.answer K)
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/GreensOpenProblems/80.lean, line 132](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/80.lean#L132).

## `Green80.green_80.variants.qualitative`

Solved: stated here without proof.

> For each $K$ there is a uniform bound in the global structure theorem
> [BGT12, Theorem 2.10].

```lean
theorem green_80.variants.qualitative :
    ∀ (K : ℕ), 1 ≤ K → ∃ B : ℕ, ∀ (G : Type*) [Group G] (A : Finset G),
      IsApproximateSubgroup (K : ℝ) (A : Set G) → HasStructure A B
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/GreensOpenProblems/80.lean, line 141](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/80.lean#L141).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/GreensOpenProblems/80.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/80.lean)
- [Ben Green's Open Problem 80](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.80)
