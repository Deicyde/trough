---
declaration: theorem
origin: cited
lean: Erdos144.erdos_144, Erdos144.erdos_144.variants.strong, Erdos144.erdos_144.variants.maier_tenenbaum, Erdos144.erdos_144.variants.erdos_hall
statement: formalized
---

# Erdős Problem 144

> *References:*
> - [erdosproblems.com/144](https://www.erdosproblems.com/144)
> - [ErHa79] Erdős, P. and Hall, R. R., *The propinquity of divisors*.
>   Bull. London Math. Soc. 11 (1979), 304–307.
>   [Paper](https://users.renyi.hu/~p_erdos/1979-26.pdf)
> - [MaTe84] Maier, H. and Tenenbaum, G., *On the set of divisors of an integer*.
>   Invent. Math. 76 (1984), 121-128.

*Quoted from [FormalConjectures/ErdosProblems/144.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/144.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/144](https://www.erdosproblems.com/144).

The file states 4 research or textbook statements: 4 solved. It also has 1 test statement and 2 API statements, counted here but not shown.

## `Erdos144.erdos_144`

Solved: stated here without proof.

> The density of integers which have two divisors $d_1, d_2$ such that $d_1 < d_2 < 2 d_1$
> exists and is equal to $1$.
>
> Proved by Maier and Tenenbaum [MaTe84]. See the
> [pinned Lean development](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos144.lean#L94).

```lean
theorem erdos_144 :
    Set.HasDensity {n : ℕ | ∃ d₁ d₂ : ℕ, d₁ ∣ n ∧ d₂ ∣ n ∧ d₁ < d₂ ∧ d₂ < 2 * d₁} 1
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/144.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/144.lean#L56).

## `Erdos144.erdos_144.variants.strong`

Solved: stated here without proof.

> Stronger version: for every $c > 1$, the set of integers having two divisors
> $d_1 < d_2 < c d_1$ has density $1$.
>
> Proved by Maier and Tenenbaum [MaTe84].

```lean
theorem erdos_144.variants.strong (c : ℝ) (hc : 1 < c) :
    (closeDivisorSet c).HasDensity 1
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/144.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/144.lean#L67).

## `Erdos144.erdos_144.variants.maier_tenenbaum`

Solved: stated here without proof.

> Maier–Tenenbaum [MaTe84]: if $\beta < \log 3 - 1$, the set of $n$ with divisors
> $d_1 < d_2 < d_1 (1 + (\log n)^{-\beta})$ has density $1$.

```lean
theorem erdos_144.variants.maier_tenenbaum (β : ℝ) (hβ : β < Real.log 3 - 1) :
    (veryCloseDivisorSet β).HasDensity 1
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/144.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/144.lean#L76).

## `Erdos144.erdos_144.variants.erdos_hall`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000136](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000136).

> Erdős–Hall [ErHa79]: if $\beta > \log 3 - 1$, the set of $n$ with divisors
> $d_1 < d_2 < d_1 (1 + (\log n)^{-\beta})$ has density $0$.

```lean
theorem erdos_144.variants.erdos_hall (β : ℝ) (hβ : Real.log 3 - 1 < β) :
    (veryCloseDivisorSet β).HasDensity 0
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/144.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/144.lean#L86).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/144.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/144.lean)
- [erdosproblems.com/144](https://www.erdosproblems.com/144)
