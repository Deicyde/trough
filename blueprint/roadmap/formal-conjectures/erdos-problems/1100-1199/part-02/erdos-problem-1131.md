---
declaration: theorem
origin: cited
lean: Erdos1131.erdos_1131.parts.i, Erdos1131.erdos_1131.parts.ii
statement: formalized
---

# Erdős Problem 1131

> *References:*
> - [erdosproblems.com/1131](https://www.erdosproblems.com/1131)
> - [Er61] Erdős, Paul, *Some unsolved problems*. Magyar Tud. Akad. Mat. Kutató Int. Közl.
>   6 (1961), 221–254.
> - [ESVV94] Erdős, P., Szabados, J., Varma, A. K., and Vértesi, P.,
>   *On an interpolation theoretical extremal problem*. Studia Sci. Math. Hungar. 29
>   (1994), 55–60.
> - [Er95e] Erdős, Paul, *Some old and new problems in approximation theory*.
>   Constr. Approx. 11 (1995), 419–421.
> - [Fe32] Fejér, Leopold, *Bestimmung derjenigen Abszissen eines Intervalles, für welche die
>   Quadratsumme der Grundfunktionen der Lagrangeschen Interpolation im Intervalle ein
>   möglichst kleines Maximum besitzt*. Ann. Scuola Norm. Super. Pisa Cl. Sci. (2)
>   1 (1932), 263–276.
> - [Sz66] Szabados, J., *On a problem of P. Erdős*. Acta Math. Acad. Sci. Hungar.
>   17 (1966), 155–157.
> - [Va99] Various, *Some of Paul's favorite problems*. Booklet produced for the conference
>   "Paul Erdős and his mathematics", Budapest, July 1999 (1999).
> - [Informal disproof](https://github.com/seanm27lol/erdos-1131-lean/blob/31574acf09ae50430c08da92288800fe7d26c7fd/SOLUTION.md)

*Quoted from [FormalConjectures/ErdosProblems/1131.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1131.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1131](https://www.erdosproblems.com/1131).

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Erdos1131.erdos_1131.parts.i`

Open: stated without proof.

> For $x_1,\ldots,x_n\in [-1,1]$ let
>
> $$
> l_k(x)=\frac{\prod_{i\neq k}(x-x_i)}{\prod_{i\neq k}(x_k-x_i)},
> $$
>
> which are such that $l_k(x_k)=1$ and $l_k(x_i)=0$ for $i\neq k$.
>
> What is the minimal value of
>
> $$
> I(x_1,\ldots,x_n)=\int_{-1}^1 \sum_k \lvert l_k(x)\rvert^2\mathrm{d}x?
> $$

```lean
theorem erdos_1131.parts.i (n : ℕ) :
    M n = erdos_1131.parts.i.answer n
```

Category `research open`; AMS [28 Measure and integration](../../../by-subject/part-01/28-measure-and-integration/README.md), [41 Approximations and expansions](../../../by-subject/part-02/41-approximations-and-expansions/README.md), [65 Numerical analysis](../../../by-subject/part-02/65-numerical-analysis/README.md). Declared in [FormalConjectures/ErdosProblems/1131.lean, line 88](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1131.lean#L88).

## `Erdos1131.erdos_1131.parts.ii`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000057](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000057).

> In particular, is it true that
>
> $$
> \min I =2-(1+o(1))\frac{1}{n}?
> $$
>
> The answer is no. Take the $N+1$ roots in $(-1,1)$ of $T_{N+1}-\frac16T_{N-1}$. Alternating
> signs at the Chebyshev extrema show that these roots are distinct, and an exact
> Chebyshev-basis Gram-matrix calculation gives
>
> $$
> I\leq 2-\frac{107}{105N}+\frac{118}{N^2}.
> $$
>
> Since $M(N+1)$ is the infimum over admissible configurations, this yields, for every
> $N\geq 24780$,
>
> $$
> (N+1)(2-M(N+1))\geq\frac{106}{105}>1,
> $$
>
> which rules out convergence to $1$. A
> [write-up of the argument](https://github.com/seanm27lol/erdos-1131-lean/blob/31574acf09ae50430c08da92288800fe7d26c7fd/SOLUTION.md)
> accompanies the [Lean proof of this bound and the disproof](https://github.com/seanm27lol/erdos-1131-lean/blob/31574acf09ae50430c08da92288800fe7d26c7fd/Erdos1131/Main.lean).

```lean
theorem erdos_1131.parts.ii :
    ¬ (Tendsto scaledDefect atTop (nhds 1))
```

Category `research solved`; AMS [28 Measure and integration](../../../by-subject/part-01/28-measure-and-integration/README.md), [41 Approximations and expansions](../../../by-subject/part-02/41-approximations-and-expansions/README.md), [65 Numerical analysis](../../../by-subject/part-02/65-numerical-analysis/README.md). Declared in [FormalConjectures/ErdosProblems/1131.lean, line 116](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1131.lean#L116).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1131.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1131.lean)
- [erdosproblems.com/1131](https://www.erdosproblems.com/1131)
