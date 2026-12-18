---
declaration: theorem
origin: cited
lean: Erdos168.erdos_168.parts.i, Erdos168.erdos_168.parts.ii, Erdos168.erdos_168.variants.limit_exists
statement: formalized
---

# Erdős Problem 168

> *Reference:* [erdosproblems.com/168](https://www.erdosproblems.com/168)
>
> * [GSW77] Graham, R. L., Spencer, J. H. and Witsenhausen, H. S., On extremal density
>   theorems for linear forms (1977).
> * [LLY26] Li, J., Li, S. and Yang, X., An exact formula for the density of sets without
>   $\{n,2n,3n\}$, [arXiv:2612.11149](https://arxiv.org/abs/2612.11149) (2026).

*Quoted from [FormalConjectures/ErdosProblems/168.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/168.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/168](https://www.erdosproblems.com/168).

The file states 3 research or textbook statements: 2 open and 1 solved. It also has 6 API statements, counted here but not shown.

## `Erdos168.erdos_168.parts.i`

Open: stated without proof.

> What is the limit $F(N)/N$ as $N \to \infty$?
>
> Writing each positive integer as $u2^a3^b$ with $\gcd(u,6)=1$ splits the problem into
> independent components. For the increasing sequence of $3$-smooth numbers $d_j$, let
> $f(j)$ be the largest size of a non-ternary subset of the first $j$ terms, with $f(0)=0$.
> The series of [GSW77] for the limit is $\frac13\sum_{j\ge 1}(f(j)-f(j-1))/d_j$.
>
> [LLY26, Theorems 1.1 and 1.2] give an explicit evaluation of the component optima
> via corrected colour counts on the exponent lattice, yielding $0.80096575500655\ldots$.
> The irrationality question in part (ii) remains open.

```lean
theorem erdos_168.parts.i :
    Filter.Tendsto (fun N => (F N / N : ℝ)) Filter.atTop (𝓝 erdos_168.parts.i.answer)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/168.lean, line 110](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/168.lean#L110).

## `Erdos168.erdos_168.parts.ii`

Open: stated without proof.

> Is the limit $F(N)/N$ as $N \to \infty$ irrational?

```lean
theorem erdos_168.parts.ii :
    Irrational (Filter.atTop.limsup (fun N => (F N / N : ℝ)))
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/168.lean, line 116](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/168.lean#L116).

## `Erdos168.erdos_168.variants.limit_exists`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-13-000005](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-13-000005).

> The limit $F(N)/N$ as $N \to \infty$ exists. (proved by Graham, Spencer, and Witsenhausen)

```lean
theorem erdos_168.variants.limit_exists :
    ∃ x, Filter.Tendsto (fun N => (F N / N : ℝ)) Filter.atTop (𝓝 x)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/168.lean, line 123](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/168.lean#L123).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/168.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/168.lean)
- [erdosproblems.com/168](https://www.erdosproblems.com/168)
