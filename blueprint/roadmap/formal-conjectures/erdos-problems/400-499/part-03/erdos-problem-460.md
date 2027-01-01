---
declaration: theorem
origin: cited
lean: Erdos460.erdos_460.parts.i, Erdos460.erdos_460.parts.ii, Erdos460.erdos_460.parts.iii, Erdos460.erdos_460.variants.erdos_graham, Erdos460.erdos_460.variants.erdos_graham_proper
statement: formalized
---

# Erdős Problem 460

> *References:*
> - [erdosproblems.com/460](https://www.erdosproblems.com/460)
> - [Er77c] Erdős, Paul, *Problems and results on combinatorial number theory. III*.
>   Number theory day (1977), 43–72, p. 64.
> - [ErGr80] Erdős, P. and Graham, R., *Old and new problems and results in combinatorial
>   number theory*. Monographies de L'Enseignement Mathematique (1980), p. 91.

*Quoted from [FormalConjectures/ErdosProblems/460.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/460.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/460](https://www.erdosproblems.com/460).

The file states 5 research or textbook statements: 5 open. It also has 2 test statements and 2 API statements, counted here but not shown.

## `Erdos460.erdos_460.parts.i`

Open: stated without proof.

> Let $a_0=0$ and $a_1=1$, and in general define $a_k$ to be the least integer
> $>a_{k-1}$ for which $(n-a_k,n-a_i)=1$ for all $0\leq i\lt k$. Does
>
> $$\sum_{0\lt a_i\lt n}\frac{1}{a_i}\to \infty$$
>
> as $n\to \infty$?
>
> The finite scan records the positive selected values below $n$. The prescribed
> $a_1=1$ is inserted unconditionally; subsequent candidates must pass the gcd tests.

```lean
theorem erdos_460.parts.i : Filter.Tendsto (totalSum true) Filter.atTop Filter.atTop
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/460.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/460.lean#L75).

## `Erdos460.erdos_460.parts.ii`

Open: stated without proof.

> Does the sum restricted to those $a_i$ for which $n-a_i$ is divisible by some
> prime $\leq a_i$ tend to infinity as $n\to\infty$?

```lean
theorem erdos_460.parts.ii : Filter.Tendsto (properSum true) Filter.atTop Filter.atTop
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/460.lean, line 80](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/460.lean#L80).

## `Erdos460.erdos_460.parts.iii`

Open: stated without proof.

> Does the complementary reciprocal subsum tend to infinity as $n\to\infty$?

```lean
theorem erdos_460.parts.iii : Filter.Tendsto (roughSum true) Filter.atTop Filter.atTop
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/460.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/460.lean#L84).

## `Erdos460.erdos_460.variants.erdos_graham`

Open: stated without proof.

> The formulation in [ErGr80] omits the gcd test against $a_0$. Does its truncated
> reciprocal sum tend to infinity as $n\to\infty$?

```lean
theorem erdos_460.variants.erdos_graham : Filter.Tendsto (totalSum false) Filter.atTop Filter.atTop
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/460.lean, line 89](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/460.lean#L89).

## `Erdos460.erdos_460.variants.erdos_graham_proper`

Open: stated without proof.

> In the formulation of [ErGr80] without the zero test, does the sum over
> $0 < a_i < n$ for which some prime $p \leq a_i$ divides $n-a_i$ tend to infinity?

```lean
theorem erdos_460.variants.erdos_graham_proper :
    Filter.Tendsto (properSum false) Filter.atTop Filter.atTop
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/460.lean, line 94](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/460.lean#L94).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/460.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/460.lean)
- [erdosproblems.com/460](https://www.erdosproblems.com/460)
