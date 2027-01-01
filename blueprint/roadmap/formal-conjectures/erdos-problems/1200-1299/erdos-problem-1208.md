---
declaration: theorem
origin: cited
lean: Erdos1208.erdos_1208, Erdos1208.erdos_1208.variants.planar_exponent, Erdos1208.erdos_1208.upper_bound, Erdos1208.erdos_1208.variants.lower_bound_cfghuz, Erdos1208.erdos_1208.lower_bound, Erdos1208.erdos_1208.lower_bound_plane, Erdos1208.erdos_1208.upper_bound_plane, Erdos1208.erdos_1208.variants.upper_bound_plane_lpz
statement: formalized
---

# Erdős Problem 1208

> *References:*
> - [erdosproblems.com/1208](https://www.erdosproblems.com/1208)
> - [Er57b] Erdős, P., Néhány geometriai problémáról (On some geometrical problems, in Hungarian),
>   Mat. Lapok 8 (1957), 86-92.
> - [Er80] Erdős, P., A survey of problems in combinatorial number theory. Ann. Discrete Math.
>   6 (1980), 89-115, p.110.
> - [Th95] Thiele, T., Geometric selection problems and hypergraphs, PhD thesis, FU Berlin, 1995.
> - [Ch13] Charalambides, M., A note on distinct distance subsets, J. Geom. 104 (2013), 439-442.
> - [CFGHUZ15] Conlon, D., Fox, J., Gasarch, W., Harris, D. G., Ulrich, D. and Zbarsky, S.,
>   [Distinct volume subsets](https://www.its.caltech.edu/~dconlon/distinctvol.pdf),
>   SIAM J. Discrete Math. 29 (2015), no. 1, 472-480, Proposition 1.1.
> - [CFR26] Clemen, F. C., Führer, J. and Roche-Newton, O., Geometric Sidon problems,
>   [arXiv:2606.05841v1](https://arxiv.org/abs/2606.05841v1) (2026), Theorem 1.
> - [LPZ26] Lee, S., Pohoata, C. and Zhu, D. G., The Minkowski grid has robustly many
>   repeated distances, [arXiv:2607.05374v1](https://arxiv.org/abs/2607.05374v1) (2026),
>   Corollary 3.

*Quoted from [FormalConjectures/ErdosProblems/1208.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1208.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1208](https://www.erdosproblems.com/1208).

The file states 8 research or textbook statements: 1 open and 7 solved. It also has 1 test statement, counted here but not shown.

## `Erdos1208.erdos_1208`

Open: stated without proof.

> **Erdős Problem 1208.** [Er57b, Er80]
>
> For $d \geq 2$ let $F_d(n)$ be minimal such that every set of $n$ points in $\mathbb{R}^d$ contains
> a set of $F_d(n)$ points with distinct distances. Estimate $F_d(n)$ for fixed $d$ as $n \to \infty$.
>
> The estimate is requested up to multiplicative constants depending on $d$, without imposing
> a power-law form on the answer. The planar candidate $F_2(n) = n^{1/2-o(1)}$ was disproved
> by Lee, Pohoata and Zhu [LPZ26, Corollary 3].

```lean
theorem erdos_1208 :
    ∀ d : ℕ, 2 ≤ d →
      (fun n => (F d n : ℝ)) =Θ[atTop] erdos_1208.answer d
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1208.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1208.lean#L84).

## `Erdos1208.erdos_1208.variants.planar_exponent`

Solved: stated here without proof.

> Is $F_2(n) = n^{1/2-o(1)}$, as asked in [CFGHUZ15]?
> Lee, Pohoata and Zhu [LPZ26, Corollary 3] answered this question negatively.
> This does not settle the problem of estimating $F_d(n)$.

```lean
theorem erdos_1208.variants.planar_exponent :
    ¬ ∃ o : ℕ → ℝ, o =o[atTop] (fun _ => (1 : ℝ)) ∧
      (fun n => (F 2 n : ℝ)) =ᶠ[atTop] fun n => (n : ℝ) ^ ((1 : ℝ) / 2 - o n)
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1208.lean, line 95](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1208.lean#L95).

## `Erdos1208.erdos_1208.upper_bound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000057](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000057).

> The integer grid gives $F_d(n) \ll n^{1/d}$ for $d \geq 2$
> [erdosproblems.com/1208].

```lean
theorem erdos_1208.upper_bound (d : ℕ) (hd : 2 ≤ d) :
    (fun n => (F d n : ℝ)) =O[atTop] fun n => (n : ℝ) ^ ((1 : ℝ) / (d : ℝ))
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1208.lean, line 106](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1208.lean#L106).

## `Erdos1208.erdos_1208.variants.lower_bound_cfghuz`

Solved: stated here without proof.

> Conlon, Fox, Gasarch, Harris, Ulrich and Zbarsky [CFGHUZ15, Proposition 1.1] proved
> $F_d(n) \gg_d n^{1/(3d-3)}(\log n)^{1/3-2/(3d-3)}$ for $d \geq 2$.
> At $d=2$ this is $F_2(n) \gg n^{1/3}/(\log n)^{1/3}$.

```lean
theorem erdos_1208.variants.lower_bound_cfghuz (d : ℕ) (hd : 2 ≤ d) :
    (fun n : ℕ => (n : ℝ) ^ ((1 : ℝ) / (3 * (d : ℝ) - 3)) *
      (Real.log (n : ℝ)) ^ ((1 : ℝ) / 3 - 2 / (3 * (d : ℝ) - 3))) =O[atTop]
      fun n => (F d n : ℝ)
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1208.lean, line 116](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1208.lean#L116).

## `Erdos1208.erdos_1208.lower_bound`

Solved: stated here without proof.

> The bound $F_d(n) \gg_d n^{1/(3d-3)}$ holds for every $d \geq 2$.
> For $d \geq 3$ it follows from [CFGHUZ15, Proposition 1.1], since the logarithmic exponent
> is nonnegative. For $d=2$ it is the improvement of Clemen, Führer and Roche-Newton
> [CFR26, Theorem 1].

```lean
theorem erdos_1208.lower_bound (d : ℕ) (hd : 2 ≤ d) :
    (fun n : ℕ => (n : ℝ) ^ ((1 : ℝ) / (3 * (d : ℝ) - 3))) =O[atTop] fun n => (F d n : ℝ)
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1208.lean, line 129](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1208.lean#L129).

## `Erdos1208.erdos_1208.lower_bound_plane`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000068](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000068).

> Clemen, Führer and Roche-Newton [CFR26, Theorem 1] proved $F_2(n) \gg n^{1/3}$.

```lean
theorem erdos_1208.lower_bound_plane :
    (fun n : ℕ => (n : ℝ) ^ ((1 : ℝ) / 3)) =O[atTop] fun n => (F 2 n : ℝ)
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1208.lean, line 138](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1208.lean#L138).

## `Erdos1208.erdos_1208.upper_bound_plane`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000057](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000057).

> The planar grid construction gives
> $F_2(n) \ll n^{1/2} / (\log n)^{1/4}$ [erdosproblems.com/1208].

```lean
theorem erdos_1208.upper_bound_plane :
    (fun n => (F 2 n : ℝ)) =O[atTop]
      fun n => (n : ℝ) ^ ((1 : ℝ) / 2) / (Real.log (n : ℝ)) ^ ((1 : ℝ) / 4)
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1208.lean, line 148](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1208.lean#L148).

## `Erdos1208.erdos_1208.variants.upper_bound_plane_lpz`

Solved: stated here without proof.

> Lee, Pohoata and Zhu [LPZ26, Corollary 3] proved that there is an absolute constant
> $\delta>0$ such that $F_2(n) \ll n^{1/2-\delta}$.

```lean
theorem erdos_1208.variants.upper_bound_plane_lpz :
    ∃ δ : ℝ, 0 < δ ∧
      (fun n => (F 2 n : ℝ)) =O[atTop] fun n => (n : ℝ) ^ ((1 : ℝ) / 2 - δ)
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1208.lean, line 158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1208.lean#L158).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1208.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1208.lean)
- [erdosproblems.com/1208](https://www.erdosproblems.com/1208)
