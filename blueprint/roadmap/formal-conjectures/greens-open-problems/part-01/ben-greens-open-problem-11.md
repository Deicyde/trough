---
declaration: theorem
origin: cited
lean: Green11.green_11_i, Green11.green_11_i.variants.iterated_log, Green11.green_11_ii, Green11.green_11_ii.variants.tao_teravainen
statement: formalized
---

# Ben Green's Open Problem 11

> *References:*
> - [Gr26] [Ben Green's Open Problem 11](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.11)
> - [PSS23] Peluse, Sarah, Ashwin Sah, and Mehtaab Sawhney. "Effective bounds for Roth's theorem
>   with shifted square common difference." [arXiv:2309.08359](https://arxiv.org/abs/2309.08359)
>   (2023).
> - [Le23] Leng, James. "Efficient equidistribution of nilsequences."
>   [arXiv:2312.10772](https://arxiv.org/abs/2312.10772) (2023).
> - [AS25] Altman, Daniel, and Mehtaab Sawhney. "On polynomial progressions via transference."
>   [arXiv:2506.13010](https://arxiv.org/abs/2506.13010) (2025).
> - [TT21] Tao, Terence, and Joni Teräväinen. "Quantitative bounds for Gowers uniformity of the
>   Möbius and von Mangoldt functions." [arXiv:2107.02158](https://arxiv.org/abs/2107.02158)
>   (2021).

*Quoted from [FormalConjectures/GreensOpenProblems/11.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/11.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 1 open and 3 solved. It also has 2 test statements and 4 API statements, counted here but not shown.

## `Green11.green_11_i`

Solved: stated here without proof.

> Problem 11 (i): find reasonable bounds for the largest density of a set $A \subseteq [N]$ with no
> 3-term progression whose common difference is a square minus one.
>
> Green regards a bound of the shape $N e^{-(\log \log N)^c}$ as reasonable. This bound follows
> from [AS25, Theorem 1.1] with $P(y) = y^2 + 2y$, which uses [Le23].

```lean
theorem green_11_i :
    ∃ c > (0 : ℝ), (fun N ↦ (r IsSquareMinusOne N : ℝ)) ≪
      fun N ↦ N * Real.exp (-(Real.log (Real.log N) ^ c))
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/11.lean, line 140](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/11.lean#L140).

## `Green11.green_11_i.variants.iterated_log`

Solved: stated here without proof.

> [PSS23, Theorem 1.1] proved the bound $N / \log_m N$ for (i), where $\log_m$ is the $m$-fold
> iterated logarithm. One may take $m = 200$.

```lean
theorem green_11_i.variants.iterated_log :
    ∃ m : ℕ, (fun N ↦ (r IsSquareMinusOne N : ℝ)) ≪
      fun N ↦ N / Real.log^[m] (N : ℝ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/11.lean, line 150](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/11.lean#L150).

## `Green11.green_11_ii`

Open: stated without proof.

> Problem 11 (ii): find reasonable bounds for the largest density of a set $A \subseteq [N]$ with
> no 3-term progression whose common difference is a prime minus one.
>
> We ask for a bound of the shape $N e^{-(\log \log N)^c}$, which Green regards as reasonable in
> (i). The best bound recorded in [Gr26] is `green_11_ii.variants.tao_teravainen`.

```lean
theorem green_11_ii :
    ∃ c > (0 : ℝ), (fun N ↦ (r IsPrimeMinusOne N : ℝ)) ≪
      fun N ↦ N * Real.exp (-(Real.log (Real.log N) ^ c))
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/11.lean, line 163](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/11.lean#L163).

## `Green11.green_11_ii.variants.tao_teravainen`

Solved: stated here without proof.

> [TT21, Theorem 1.8] proved the bound $N e^{-(\log \log \log N)^c}$ for (ii).

```lean
theorem green_11_ii.variants.tao_teravainen :
    ∃ c > (0 : ℝ), (fun N ↦ (r IsPrimeMinusOne N : ℝ)) ≪
      fun N ↦ N * Real.exp (-(Real.log (Real.log (Real.log N)) ^ c))
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/11.lean, line 172](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/11.lean#L172).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/GreensOpenProblems/11.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/11.lean)
- [Ben Green's Open Problem 11](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.11)
