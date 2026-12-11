---
declaration: theorem
origin: cited
lean: Green40.green_40, Green40.green_40.sanity_f_one, Green40.green_40.upper_bound, Green40.green_40.f_eq_one_for_all, Green40.green_40.f_two_eq_one, Green40.green_40.upper_bound_f_two, Green40.green_40.variants.arbitrary_subsets, Green40.green_40.variants.arbitrary_subsets_sanity_f_tilde_two, Green40.green_40.f_tilde_le_f, Green40.green_40.variants.all_n
statement: formalized
---

# Ben Green's Open Problem 40

> *References:*
> - [Gr24] [Ben Green's Open Problem 40](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.40)
> - [Da90] Davydov, Alexander Abramovich. "Construction of linear covering codes."
>   Problemy Peredachi Informatsii 26.4 (1990): 38-55.
> - [CHL97] Cohen, G., Honkala, I., Litsyn, S., & Lobstein, A. (1997). Covering codes (Vol. 54). Elsevier.
> - [St94] R. Struik, Covering codes, PhD Thesis, Eindhoven University of Technology, the Netherlands, 106 pp, 1994.
> - [KK26] Kohlmeyer, Jensen and Kruer, Liam. "Asymptotically optimal binary linear covering codes of
>   radius two." Preprint, September 2026.
>   Available at https://liamkruer.com/assets/work/conjectures/problems/green-40/paper/proof.pdf

*Quoted from [FormalConjectures/GreensOpenProblems/40.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/40.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 10 research or textbook statements: 4 open and 6 solved.

## `Green40.green_40`

Open: stated without proof.

> Does $f(r) \to \infty$? [Gr24]

```lean
theorem green_40 : Tendsto f atTop (𝓝 ⊤)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/GreensOpenProblems/40.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/40.lean#L67).

## `Green40.green_40.sanity_f_one`

Solved: stated here; a Lean proof is at [https://github.com/anatoliiohorodnyk/lean-fc-proofs/blob/5da9642575b26c2c816a49bcb56b33fed5456619/Proofs/T_Green40_green_40_sanity_f_one.lean#L216](https://github.com/anatoliiohorodnyk/lean-fc-proofs/blob/5da9642575b26c2c816a49bcb56b33fed5456619/Proofs/T_Green40_green_40_sanity_f_one.lean#L216).

> The only value known is $f(1) = 1$, which follows from the existence of the Hamming code [Gr24].

```lean
theorem green_40.sanity_f_one : f 1 = 1
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/GreensOpenProblems/40.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/40.lean#L73).

## `Green40.green_40.upper_bound`

Solved: stated here; a Lean proof is at [https://github.com/anatoliiohorodnyk/lean-fc-proofs/blob/5da9642575b26c2c816a49bcb56b33fed5456619/Proofs/T_Green40_green_40_upper_bound.lean#L245](https://github.com/anatoliiohorodnyk/lean-fc-proofs/blob/5da9642575b26c2c816a49bcb56b33fed5456619/Proofs/T_Green40_green_40_upper_bound.lean#L245).

> $f(r) \le r^r / r! \sim e^r$ [Gr24].

```lean
theorem green_40.upper_bound (r : ℕ) : f r ≤ (r ^ r : ℝ≥0∞) / (r.factorial : ℝ≥0∞)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/GreensOpenProblems/40.lean, line 79](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/40.lean#L79).

## `Green40.green_40.f_eq_one_for_all`

Open: stated without proof.

> The possibility that f(r) = 1 for all r has not been ruled out [Gr24]

```lean
theorem green_40.f_eq_one_for_all : ∀ r, f r = 1
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/GreensOpenProblems/40.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/40.lean#L84).

## `Green40.green_40.f_two_eq_one`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000029](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000029).

> Is $f(2) = 1$? [Gr24]
>
> The answer is yes: Kohlmeyer and Kruer [KK26] constructed asymptotically optimal binary linear
> covering codes of radius $2$, proving $f(2) = 1$.

```lean
theorem green_40.f_two_eq_one : f 2 = 1
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/GreensOpenProblems/40.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/40.lean#L93).

## `Green40.green_40.upper_bound_f_two`

Solved: stated here without proof.

> The best-known upper bound for $f(2)$ is $1.4238$ [CHL97].

```lean
theorem green_40.upper_bound_f_two : f 2 ≤ (1.4238 : ℝ≥0∞)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/GreensOpenProblems/40.lean, line 98](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/40.lean#L98).

## `Green40.green_40.variants.arbitrary_subsets`

Open: stated without proof.

> Does $\tilde{f}(r) \to \infty$? [Gr24]

```lean
theorem green_40.variants.arbitrary_subsets : Tendsto f_tilde atTop (𝓝 ⊤)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/GreensOpenProblems/40.lean, line 120](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/40.lean#L120).

## `Green40.green_40.variants.arbitrary_subsets_sanity_f_tilde_two`

Solved: stated here without proof.

> It is known that $\tilde{f}(2) = 1$ [St94].

```lean
theorem green_40.variants.arbitrary_subsets_sanity_f_tilde_two : f_tilde 2 = 1
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/GreensOpenProblems/40.lean, line 125](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/40.lean#L125).

## `Green40.green_40.f_tilde_le_f`

Proved here.

> We evidently have $\tilde{f}(r) \le f(r)$ [Gr24].

```lean
theorem green_40.f_tilde_le_f (r : ℕ) : f_tilde r ≤ f r
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/GreensOpenProblems/40.lean, line 130](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/40.lean#L130).

## `Green40.green_40.variants.all_n`

Open: stated without proof.

> Does $f_{\text{all}}(r) \to \infty$? [Gr24]
>
> The target filter is `𝓝 ⊤`, as in `green_40` and `green_40.variants.arbitrary_subsets`. On
> `ℝ≥0∞`, `atTop` is the principal ultrafilter at `⊤`, so `Tendsto f_all atTop atTop` would say
> that `f_all r = ⊤` for all large `r` rather than that `f_all r → ∞`.

```lean
theorem green_40.variants.all_n : Tendsto f_all atTop (𝓝 ⊤)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/GreensOpenProblems/40.lean, line 168](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/40.lean#L168).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/GreensOpenProblems/40.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/GreensOpenProblems/40.lean)
- [Ben Green's Open Problem 40](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.40)
