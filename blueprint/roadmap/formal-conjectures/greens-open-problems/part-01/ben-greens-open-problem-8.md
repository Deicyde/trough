---
declaration: theorem
origin: cited
lean: Green8.green_8, Green8.green_8.variants.qualitative, Green8.green_8.variants.fox_tower, Green8.green_8.variants.behrend_lower
statement: formalized
---

# Ben Green's Open Problem 8

> How many elements must be removed from a subset of $\{1,\dots,N\}$ with few solutions to
> $x+y=z$ to obtain a sum-free set?
>
> *References:*
> - [Gr26] [Ben Green's Open Problem 8](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.8)
> - [Gr05] B. Green, [A Szemerédi-type regularity lemma in abelian groups, with applications](https://arxiv.org/abs/math/0310476).
>   Geom. Funct. Anal. 15 (2005), 340–376.
> - [KSV09] D. Král', O. Serra and L. Vena,
>   [A combinatorial proof of the Removal Lemma for Groups](https://arxiv.org/abs/0804.4847).
>   J. Combin. Theory Ser. A 116 (2009), 971–978.
> - [Fo11] J. Fox, [A new proof of the graph removal lemma](https://arxiv.org/abs/1006.1300).
>   Ann. of Math. 174 (2011), 561–579.
> - [Be46] F. A. Behrend,
>   [On sets of integers which contain no three terms in arithmetical progression](https://doi.org/10.1073/pnas.32.12.331).
>   Proc. Nat. Acad. Sci. U.S.A. 32 (1946), 331–332.
> - [Aa16] J. Aaronson, [A connection between matchings and removal in abelian groups](https://arxiv.org/abs/1612.04172)
>   (2016), Corollary 1.3.

*Quoted from [FormalConjectures/GreensOpenProblems/8.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/8.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 1 open and 3 solved. It also has 2 test statements and 1 API statement, counted here but not shown.

## `Green8.green_8`

Open: stated without proof.

> Green asks for a reasonable dependence of the deletion bound on the density of solutions.
> One precise version asks whether an inverse power of $\log(1/\varepsilon)$ suffices.
> [Aa16, Corollary 1.3] obtains this rate under a bound on additive matchings in cyclic groups.

```lean
theorem green_8 :
    ∃ c > (0 : ℝ), ∃ K > (0 : ℝ), ∀ ε ∈ Set.Ioc 0 (1 / 2 : ℝ),
      RemovalBound ε (K / (Real.log ε⁻¹) ^ c)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/8.lean, line 87](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/8.lean#L87).

## `Green8.green_8.variants.qualitative`

Solved: stated here without proof.

> For every positive deletion tolerance, a sufficiently small density of Schur triples
> suffices [Gr05, Corollary 1.6].

```lean
theorem green_8.variants.qualitative :
    ∀ η > (0 : ℝ), ∃ ε > (0 : ℝ), RemovalBound ε η
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/8.lean, line 95](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/8.lean#L95).

## `Green8.green_8.variants.fox_tower`

Solved: stated here without proof.

> For deletion tolerance $2^{-k}$, one can take the solution density threshold to be the
> reciprocal of a tower of twos of height $O(k+1)$. Apply the group removal bound of [KSV09]
> and [Fo11] to $A,A,-A$ in $\mathbb Z/(2N)\mathbb Z$ as in [Gr05, Corollary 1.6].

```lean
theorem green_8.variants.fox_tower :
    ∃ K > (0 : ℕ), ∀ k : ℕ,
      RemovalBound (1 / (twoTower (K * (k + 1)) : ℝ)) (1 / (2 : ℝ) ^ k)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/8.lean, line 103](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/8.lean#L103).

## `Green8.green_8.variants.behrend_lower`

Proved here.

> For arbitrarily large $N$, a subset with at most $N$ solutions can require at least
> $N \exp(-C\sqrt{\log N})$ deletions. Behrend's construction rules out a deletion bound that
> decays as any positive power of the solution density [Be46], [Gr05, Section 7].

```lean
theorem green_8.variants.behrend_lower :
    ∃ C > (0 : ℝ), ∀ M : ℕ, ∃ N ≥ max M 2, ∃ A ⊆ Finset.Icc 1 N,
      schurCount A ≤ N ∧
        (N : ℝ) * Real.exp (-C * Real.sqrt (Real.log (N : ℝ))) ≤ (minDeletions A : ℝ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/8.lean, line 112](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/8.lean#L112).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/GreensOpenProblems/8.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/8.lean)
- [Ben Green's Open Problem 8](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.8)
