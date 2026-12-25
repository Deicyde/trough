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

*Quoted from [FormalConjectures/ErdosProblems/373.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/373.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/373](https://www.erdosproblems.com/373).

The file states 6 research or textbook statements: 3 open and 3 solved.

## `Erdos373.erdos_373`

Open: stated without proof.

> Show that the equation `n!=a_1!a_2!···a_k!`, with `n−1 > a_1 ≥ a_2 ≥ ··· ≥ a_k ≥ 2`, has
> only finitely many solutions.

```lean
theorem erdos_373 : S.Finite
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/373.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/373.lean#L49).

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

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/373.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/373.lean#L59).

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

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/373.lean, line 77](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/373.lean#L77).

## `Erdos373.erdos_373.variants.of_abc`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000029](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000029).

> Luca [Lu07] proved that the $abc$ conjecture (`ABC.abc`) implies that the equation
> `n!=a_1!a_2!···a_k!`, with `n−1 > a_1 ≥ a_2 ≥ ··· ≥ a_k ≥ 2`, has only finitely many solutions.

```lean
theorem erdos_373.variants.of_abc (habc : type_of% ABC.abc) : S.Finite
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/373.lean, line 88](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/373.lean#L88).

## `Erdos373.erdos_373.variants.maximal_solution`

Open: stated without proof.

> Hickerson conjectured that the largest `n` satisfying `n!=a_1!a_2!···a_k!` with
> `n−1 > a_1 ≥ a_2 ≥ ··· ≥ a_k ≥ 2` is `16`, attained by `16!=14!5!2!`.

```lean
theorem erdos_373.variants.maximal_solution :
    (16, [14, 5, 2]) ∈ S ∧ ∀ s ∈ S, s.fst ≤ 16
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/373.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/373.lean#L96).

## `Erdos373.erdos_373.variants.suranyi`

Open: stated without proof.

> Surányi was the first to conjecture that the only non-trivial solution to `a!b!=n!`
> is `6!7!=10!`.

```lean
theorem erdos_373.variants.suranyi :
    {(n, a, b) : ℕ × ℕ × ℕ | n ! = a ! * b ! ∧ 1 < n ∧ 1 < a ∧ 1 < b ∧ b ≤ a ∧ a + 1 ≠ n}
      = {(10, 7, 6)}
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/373.lean, line 105](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/373.lean#L105).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/373.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/373.lean)
- [erdosproblems.com/373](https://www.erdosproblems.com/373)
