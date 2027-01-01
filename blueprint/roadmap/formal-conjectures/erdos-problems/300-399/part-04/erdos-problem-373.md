---
declaration: theorem
origin: cited
lean: Erdos373.erdos_373, Erdos373.erdos_373.variants.of_limit, Erdos373.erdos_373.variants.of_lower_bound, Erdos373.erdos_373.variants.of_abc, Erdos373.erdos_373.variants.maximal_solution, Erdos373.erdos_373.variants.suranyi
statement: formalized
---

# Erdős Problem 373

> *References:*
> - [erdosproblems.com/373](https://www.erdosproblems.com/373)
> - [Lu07] Luca, Florian, *On factorials which are products of factorials*. Math. Proc. Cambridge
>   Philos. Soc. 143 (2007), no. 3, 533-542.
> - [OAI26] OpenAI, *The abc conjecture*, OpenAI Math Release preprint (11 December 2026, not
>   yet refereed), [preprint](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/paper.pdf),
>   [Lean development](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean).
> - [Xia26] Chufeng Xiao, *Hickerson's conjecture and products of consecutive composite integers*
>   (2026).
>   https://github.com/xiaocf0610/hickerson-lean/blob/a9c206a974697f5e3aa4887ba75e8eedebfbb32a/paper/hickerson.pdf
> - [Ban26] Rahil Banthia, *Hickerson's conjecture and powers of factorials* (2026).
>   https://github.com/anotb/power-factorials/blob/0c18f3fc71e73e2b027c76bc0ba819a902fa8b38/paper/factorials.pdf

*Quoted from [FormalConjectures/ErdosProblems/373.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/373.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/373](https://www.erdosproblems.com/373).

The file states 6 research or textbook statements: 6 solved.

## `Erdos373.erdos_373`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000022](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000022).

> Show that the equation `n!=a_1!a_2!···a_k!`, with `n−1 > a_1 ≥ a_2 ≥ ··· ≥ a_k ≥ 2`, has
> only finitely many solutions.
>
> This follows from the $abc$ conjecture [Lu07] (see `erdos_373.variants.of_abc`). The linked Lean
> proof combines that implication with OpenAI's Lean proof of `ABC.abc` [OAI26].
>
> Finiteness also follows from `erdos_373.variants.maximal_solution`, which bounds `n` by `16`.

```lean
theorem erdos_373 : S.Finite
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/373.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/373.lean#L63).

## `Erdos373.erdos_373.variants.of_limit`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000015](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000015).

> Show that if `P(n(n+1)) / log n → ∞` where `P(m)` denotes the largest prime factor of `m`, then
> the equation `n!=a_1!a_2!···a_k!`, with `n−1 > a_1 ≥ a_2 ≥ ··· ≥ a_k ≥ 2`, has only
> finitely many solutions.

```lean
theorem erdos_373.variants.of_limit
    (H : Filter.atTop.Tendsto (fun (n : ℕ) => (n*(n+1)).maxPrimeFac / (n : ℝ).log) Filter.atTop) :
    S.Finite
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/373.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/373.lean#L73).

## `Erdos373.erdos_373.variants.of_lower_bound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000015](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000015).

> Show that if `P(n(n−1)) > 4 log n` for large enough `n`, where `P(m)` denotes the
> largest prime factor of `m`, then the equation `n!=a_1!a_2!···a_k!`, with
> `n−1 > a_1 ≥ a_2 ≥ ··· ≥ a_k ≥ 2`, has only finitely many solutions.

```lean
theorem erdos_373.variants.of_lower_bound
    (H : ∀ᶠ (n : ℕ) in Filter.atTop, 4*(n : ℝ).log < (n*(n-1 : ℕ)).maxPrimeFac) :
    S.Finite
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/373.lean, line 91](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/373.lean#L91).

## `Erdos373.erdos_373.variants.of_abc`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000029](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000029).

> Luca [Lu07] proved that the $abc$ conjecture (`ABC.abc`) implies that the equation
> `n!=a_1!a_2!···a_k!`, with `n−1 > a_1 ≥ a_2 ≥ ··· ≥ a_k ≥ 2`, has only finitely many solutions.

```lean
theorem erdos_373.variants.of_abc (habc : type_of% ABC.abc) : S.Finite
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/373.lean, line 102](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/373.lean#L102).

## `Erdos373.erdos_373.variants.maximal_solution`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000040&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000040&version=1); a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000190&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000190&version=1).

> Hickerson conjectured that the largest `n` satisfying `n!=a_1!a_2!···a_k!` with
> `n−1 > a_1 ≥ a_2 ≥ ··· ≥ a_k ≥ 2` is `16`, attained by `16!=14!5!2!`.
>
> Chufeng Xiao [Xia26] proved the complete list of solutions. Rahil Banthia [Ban26] gave
> an independent Lean proof.

```lean
theorem erdos_373.variants.maximal_solution :
    (16, [14, 5, 2]) ∈ S ∧ ∀ s ∈ S, s.fst ≤ 16
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/373.lean, line 116](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/373.lean#L116).

## `Erdos373.erdos_373.variants.suranyi`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000145&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000145&version=1).

> Surányi was the first to conjecture that the only non-trivial solution to `a!b!=n!`
> is `6!7!=10!`.
>
> This is true. A Lean proof is registered as
> [PALOMAR-2026-12-19-000145](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000145&version=1).

```lean
theorem erdos_373.variants.suranyi :
    {(n, a, b) : ℕ × ℕ × ℕ | n ! = a ! * b ! ∧ 1 < n ∧ 1 < a ∧ 1 < b ∧ b ≤ a ∧ a + 1 ≠ n}
      = {(10, 7, 6)}
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/373.lean, line 129](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/373.lean#L129).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/373.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/373.lean)
- [erdosproblems.com/373](https://www.erdosproblems.com/373)
