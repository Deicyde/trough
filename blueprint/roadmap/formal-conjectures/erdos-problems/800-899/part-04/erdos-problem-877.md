---
declaration: theorem
origin: cited
lean: Erdos877.erdos_877, Erdos877.erdos_877.variants.luczak_schoen, Erdos877.erdos_877.variants.cameron_erdos, Erdos877.erdos_877.variants.balogh_liu_sharifzadeh_treglown
statement: formalized
---

# Erdős Problem 877

> *References:*
> - [erdosproblems.com/877](https://www.erdosproblems.com/877)
> - [CaEr90] Cameron, P. J. and Erdős, P., _On the number of sets of integers with various
>   properties_. (1990), 61-79.
> - [Er98] Erdős, Paul, _Some of my new and almost new problems and results in combinatorial number
>   theory_. Number theory (Eger, 1996) (1998), 169-180.
> - [LuSc01] Łuczak, Tomasz and Schoen, Tomasz, _On the number of maximal sum-free sets_. Proc.
>   Amer. Math. Soc. (2001), 2205--2207.
> - [BLST15] Balogh, József and Liu, Hong and Sharifzadeh, Maryam and Treglown, Andrew, _The
>   number of maximal sum-free subsets of integers_. Proc. Amer. Math. Soc. (2015), 4713--4721.
> - [BLST18] Balogh, József and Liu, Hong and Sharifzadeh, Maryam and Treglown, Andrew, _Sharp
>   bound on the number of maximal sum-free subsets of integers_. J. Eur. Math. Soc. (JEMS) (2018),
>   1885--1911.

*Quoted from [FormalConjectures/ErdosProblems/877.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/877.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/877](https://www.erdosproblems.com/877).

The file states 4 research or textbook statements: 4 solved.

## `Erdos877.erdos_877`

Solved: stated here; a Lean proof is at [https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos877.lean#L170](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos877.lean#L170); a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000094](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000094).

> Let $f_m(n)$ count the number of maximal sum-free subsets $A\subseteq\{1,\ldots,n\}$ - that is,
> there are no solutions to $a=b+c$ in $A$ and $A$ is maximal with this property. Estimate $f(n)$
> - is it true that $f_m(n)=o(2^{n/2})$?
>
> A problem of Cameron and Erdős. Łuczak and Schoen [LuSc01] proved that there exists a constant
> $c<1/2$ such that $f_m(n)<2^{cn}$, resolving this question. Balogh, Liu, Sharifzadeh, and
> Treglown [BLST15] proved that $f_m(n)=2^{(\frac{1}{4}+o(1))n}$.
>
> See [748](https://www.erdosproblems.com/748) for the non-maximal case.

```lean
theorem erdos_877 :
    (fun n : ℕ ↦ (fm n : ℝ)) =o[atTop] fun n : ℕ ↦ (2 : ℝ) ^ ((n : ℝ) / 2)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/877.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/877.lean#L70).

## `Erdos877.erdos_877.variants.luczak_schoen`

Solved: stated here; a Lean proof is at [https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos877.lean#L127](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos877.lean#L127); a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000094](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000094).

> Łuczak and Schoen [LuSc01] proved that there exists a constant $c<1/2$ such that
> $f_m(n)<2^{cn}$ for all large $n$.

```lean
theorem erdos_877.variants.luczak_schoen :
    ∃ c : ℝ, c < 1 / 2 ∧ ∀ᶠ n : ℕ in atTop, (fm n : ℝ) ≤ 2 ^ (c * n)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/877.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/877.lean#L81).

## `Erdos877.erdos_877.variants.cameron_erdos`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000038](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000038).

> Cameron and Erdős [CaEr90] proved that $f_m(n)>2^{n/4}$.

```lean
theorem erdos_877.variants.cameron_erdos :
    ∀ᶠ n : ℕ in atTop, (2 : ℝ) ^ ((n : ℝ) / 4) < fm n
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/877.lean, line 88](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/877.lean#L88).

## `Erdos877.erdos_877.variants.balogh_liu_sharifzadeh_treglown`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000038](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000038).

> Balogh, Liu, Sharifzadeh, and Treglown [BLST15] proved that
> $f_m(n)=2^{(\frac{1}{4}+o(1))n}$.

```lean
theorem erdos_877.variants.balogh_liu_sharifzadeh_treglown :
    Tendsto (fun n : ℕ ↦ logb 2 (fm n) / n) atTop (nhds (1 / 4))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/877.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/877.lean#L96).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/877.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/877.lean)
- [erdosproblems.com/877](https://www.erdosproblems.com/877)
