---
declaration: theorem
origin: cited
lean: Green9.green_9_i, Green9.green_9_ii, Green9.green_9_iii
statement: formalized
---

# Green's Open Problem 9

> References:
> - [Gr24] [Green, Ben. "100 open problems." (2024).](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.9)
> - [BlSi20] Bloom, Thomas F., and Olof Sisask. "Breaking the logarithmic barrier in Roth's theorem on
>   arithmetic progressions." arXiv preprint arXiv:2007.03528 (2020).
> - [OAI26] OpenAI, *Quasipolynomial Bounds for Arithmetic Progressions*. OpenAI Math Release
>   preprint (2026).
>   https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/paper.pdf

*Quoted from [FormalConjectures/GreensOpenProblems/9.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/9.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 2 open and 1 solved.

## `Green9.green_9_i`

Solved: stated here without proof.

> Problem 9 (i): is $r_3(N) \ll N(\log N)^{-10}$?
>
> Solved in [BlSi20].

```lean
theorem green_9_i :
    (fun (N : ℕ) ↦ (r 3 N : ℝ)) ≪ fun (N : ℕ) ↦ (N : ℝ) * (Real.log N) ^ (-10 : ℝ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/GreensOpenProblems/9.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/9.lean#L50).

## `Green9.green_9_ii`

Open: stated without proof.

> Problem 9 (ii): is $r_5(N) \ll N(\log N)^{-c}$?
>
> OpenAI [OAI26, Theorem 1.1] gives a positive answer in an unrefereed preprint: for each $k \ge 3$
> there are constants $C_k, c_k, \varepsilon_k > 0$ with
> $r_k(N) \le C_k N \exp(-c_k (\log N)^{\varepsilon_k})$ for all $N \ge 2$. For $k = 5$ this is
> $\ll N(\log N)^{-c}$ for every $c > 0$. OpenAI's Lean library proves a weaker bound
> (`OAI.Erdos3.manuscriptQuantitativeDensityTheorem`): for each $k \ge 3$ there are constants
> $C, c, \eta > 0$ with $r_k(N) \le C N \exp(-c (\log \log N)^{1+\eta})$ for all $N \ge 3$. Since
> $(\log \log N)^{\eta} \to \infty$, this still gives $r_5(N) \ll N(\log N)^{-c}$ for every $c > 0$.
> The Lean proof has no Palomar entry yet.

```lean
theorem green_9_ii :
    ∃ c > (0 : ℝ), (fun (N : ℕ) ↦ (r 5 N : ℝ))
      ≪ fun (N : ℕ) ↦ (N : ℝ) * (Real.log N) ^ (-c)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/GreensOpenProblems/9.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/9.lean#L67).

## `Green9.green_9_iii`

Open: stated without proof.

> Problem 9 (iii): is $r_4(\mathbf{F}_5^n) \ll N^{1-c}$, where $N=5^n$?

```lean
theorem green_9_iii :
    ∃ c > (0 : ℝ), (fun (n : ℕ) ↦ ((Finset.univ : Finset (𝔽₅ n)).maxAPFreeCard 4 : ℝ))
      ≪ fun (n : ℕ) ↦ ((5 : ℝ) ^ n) ^ (1 - c)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/GreensOpenProblems/9.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/9.lean#L76).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/GreensOpenProblems/9.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/9.lean)
- [Green, Ben. "100 open problems." (2024).](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.9)
