---
declaration: theorem
origin: cited
lean: Erdos513.erdos_513, Erdos513.erdos_513.variants.upper_bound, Erdos513.erdos_513.variants.upper_bound_31_50, Erdos513.erdos_513.variants.lower_bound
statement: formalized
---

# Erdős Problem 513

> *Reference:*
>  - [erdosproblems.com/513](https://www.erdosproblems.com/513)
>  - [ClHa64] Clunie, J. and Hayman, W. K., The maximum term of a power series. J. Analyse Math.
>   (1964), 143-186.
>  - [Tao's optimization constant 51a](https://teorth.github.io/optimizationproblems/constants/51a.html)
>  - [Palomar] [PALOMAR-2026-12-05-000047](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000047&version=1),
>   *A Certified Upper Bound of 31/50 = 0.62000 for Erdős Problem #513 (Maximum Term of a Power
>   Series)* (2026).

*Quoted from [FormalConjectures/ErdosProblems/513.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/513.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/513](https://www.erdosproblems.com/513).

The file states 4 research or textbook statements: 1 open and 3 solved.

## `Erdos513.erdos_513`

Open: stated without proof.

> Let `f` be a transcendental entire function. What is the greatest possible value of
> `liminf (fun r : ℝ => ratio r f) atTop`?

```lean
theorem erdos_513 : maxTermConstant = erdos_513.answer
```

Category `research open`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/513.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/513.lean#L56).

## `Erdos513.erdos_513.variants.upper_bound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000047&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000047&version=1).

> There is `c > 0` such that `maxTermConstant ≤ 2 / π - c`. This is proved in [ClHa64], and
> established quantitatively with `maxTermConstant ≤ 31 / 50 = 0.62` in [Palomar].

```lean
theorem erdos_513.variants.upper_bound : ∃ c > 0, maxTermConstant ≤ 2 / π - c
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/513.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/513.lean#L63).

## `Erdos513.erdos_513.variants.upper_bound_31_50`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000047&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000047&version=1).

> Quantitative upper bound `maxTermConstant ≤ 31 / 50 = 0.62` (improving on $2 / \pi \approx
> 0.63662$ [ClHa64]). Proved and formally verified in [Palomar].

```lean
theorem erdos_513.variants.upper_bound_31_50 : maxTermConstant ≤ (31 : ℝ) / 50
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/513.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/513.lean#L70).

## `Erdos513.erdos_513.variants.lower_bound`

Solved: stated here without proof.

> `maxTermConstant > 1 / 2`: there is a transcendental entire `f` with
> `liminf (fun r : ℝ => ratio r f) atTop > 1 / 2`. This was observed by Kövári (unpublished), and
> [ClHa64] proves the stronger bound `> 4 / 7`. It does not hold for every `f`: for `f = exp` the
> `liminf` is `0`.

```lean
theorem erdos_513.variants.lower_bound : maxTermConstant > 1 / 2
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/513.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/513.lean#L78).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/513.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/513.lean)
- [erdosproblems.com/513](https://www.erdosproblems.com/513)
