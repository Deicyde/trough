---
declaration: theorem
origin: cited
lean: Erdos647.erdos_647, Erdos647.erdos_647.variants.twenty_four, Erdos647.erdos_647.variants.six_dvd, Erdos647.erdos_647.variants.three_sixty_dvd_and_prime_quadruple, Erdos647.erdos_647.variants.lim, Erdos647.erdos_647.variants.infinite
statement: formalized
---

# Erdős Problem 647

> *Reference:* [erdosproblems.com/647](https://www.erdosproblems.com/647)

*Quoted from [FormalConjectures/ErdosProblems/647.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/647.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/647](https://www.erdosproblems.com/647).

The file states 6 research or textbook statements: 3 open, 2 solved and 1 textbook result. It also has 1 test statement, counted here but not shown.

## `Erdos647.erdos_647`

Open: stated without proof.

> Let $\tau(n)$ count the number of divisors of $n$. Is there some $n > 24$ such that
>
> $$
>   \max_{m < n}(m + \tau(m)) \leq n + 2?
> $$

```lean
theorem erdos_647 : ∃ n > 24, ⨆ m : Fin n, m + σ 0 m ≤ n + 2
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/647.lean, line 37](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/647.lean#L37).

## `Erdos647.erdos_647.variants.twenty_four`

Proved here.

> This is true for $n = 24$.

```lean
theorem erdos_647.variants.twenty_four : ⨆ m : Fin 24, (m : ℕ) + σ 0 m ≤ 26
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/647.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/647.lean#L42).

## `Erdos647.erdos_647.variants.six_dvd`

Textbook result, proved here.

> Every integer $n > 24$ satisfying $\max_{m < n}(m + \tau(m)) \le n + 2$ is divisible by $6$.
> For $n > 42$ not divisible by $6$, the multiple $m = 6 \lfloor n / 6 \rfloor$ satisfies
> $n - 5 \le m < n$ and has at least the eight distinct divisors $\{1, 2, 3, 6, q, 2q, 3q, 6q\}$
> with $q = \lfloor n / 6 \rfloor \ge 7$, giving $m + \tau(m) \ge n + 3$.

```lean
theorem erdos_647.variants.six_dvd {n : ℕ} (hn : 24 < n)
    (h : ⨆ m : Fin n, (m : ℕ) + σ 0 m ≤ n + 2) : 6 ∣ n
```

Category `textbook`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/647.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/647.lean#L70).

## `Erdos647.erdos_647.variants.three_sixty_dvd_and_prime_quadruple`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000131](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000131); a Lean proof is at [https://github.com/Viking78Bot/erdos-oeis-number-theory-lean4/blob/0436bd4243a66844bdd76dae4811eb4c6f25e72f/Erdos647/DivisibilityAndCunningham.lean#L570](https://github.com/Viking78Bot/erdos-oeis-number-theory-lean4/blob/0436bd4243a66844bdd76dae4811eb4c6f25e72f/Erdos647/DivisibilityAndCunningham.lean#L570).

> Refined divisor-template elimination forces every integer $n > 24$ satisfying
> $\max_{m < n}(m + \tau(m)) \le n + 2$ to be divisible by $360$, with the four numbers
> $(n - 12) / 12$, $(n - 6) / 6$, $(n - 4) / 4$, and $(n - 2) / 2$ all simultaneously prime.

```lean
theorem erdos_647.variants.three_sixty_dvd_and_prime_quadruple {n : ℕ} (hn : 24 < n)
    (h : ⨆ m : Fin n, (m : ℕ) + σ 0 m ≤ n + 2) :
    360 ∣ n ∧
      ((n - 12) / 12).Prime ∧
      ((n - 6) / 6).Prime ∧
      ((n - 4) / 4).Prime ∧
      ((n - 2) / 2).Prime
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/647.lean, line 118](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/647.lean#L118).

## `Erdos647.erdos_647.variants.lim`

Open: stated without proof.

> Erdős says 'it is extremely doubtful' that there are infinitely many such $n$, and in
> fact suggests that
>
> $$
>   lim_{n\to\infty} \max_{m < n}(\tau(m) + m − n) = \infty.
> $$

```lean
theorem erdos_647.variants.lim :
    atTop.Tendsto (fun n ↦ ⨆ m : Fin n, σ 0 m + m - n) atTop
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/647.lean, line 133](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/647.lean#L133).

## `Erdos647.erdos_647.variants.infinite`

Open: stated without proof.

> Erdős says it 'seems certain' that for every $k$ there are infinitely many $n$
> for which
>
> $$
>   \max_{n−k < m < n}(m + \tau(m)) ≤ n + 2.
> $$

```lean
theorem erdos_647.variants.infinite :
    ∀ k, { n | ⨆ m : Set.Ioo (n - k) n, ↑m + σ 0 m ≤ n + 2 }.Infinite
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/647.lean, line 143](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/647.lean#L143).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/647.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/647.lean)
- [erdosproblems.com/647](https://www.erdosproblems.com/647)
