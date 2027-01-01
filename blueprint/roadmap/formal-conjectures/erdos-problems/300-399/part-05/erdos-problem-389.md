---
declaration: theorem
origin: cited
lean: Erdos389.erdos_389, Erdos389.erdos_389.variants.mehta_four
statement: formalized
---

# Erdős Problem 389

> *References:*
> - [erdosproblems.com/389](https://www.erdosproblems.com/389)
> - [Eli26] Elias, *Erdős problem 389* (2026).
>   https://conjectures.io/results/fcadfefc-1bc3-42d7-8ef2-a8f94fdc6cd5
> - [Ban26] Rahil Banthia, *Runs of central binomial coefficients with the same prime divisors*
>   (2026). https://github.com/anotb/central-binomial-runs/releases/tag/v1.0.0

*Quoted from [FormalConjectures/ErdosProblems/389.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/389.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/389](https://www.erdosproblems.com/389).

The file states 2 research or textbook statements: 1 solved and 1 textbook result.

## `Erdos389.erdos_389`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000124&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000124&version=1).

> Is it true that for every $n \geq 1$ there is a $k$ such that
>
> $$
>   n(n + 1) \cdots (n + k - 1) \mid (n + k) \cdots (n + 2k - 1)?
> $$
>
> Elias [Eli26] proved this in Lean. Rahil Banthia [Ban26] proved that the set of such
> $k$ has positive lower density in each arithmetic progression.

```lean
theorem erdos_389 :
    ∀ n ≥ 1, ∃ k ≥ 1, ∏ i ∈ Finset.range k, (n + i) ∣ ∏ i ∈ Finset.range k, (n + k + i)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/389.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/389.lean#L46).

## `Erdos389.erdos_389.variants.mehta_four`

Textbook result, proved here.

> Bhavik Mehta has computed the minimal such $k$ for $1 \leq n \leq 18$.
> For example, the minimal $k$ for $n = 4$ is $207$.

```lean
theorem erdos_389.variants.mehta_four :
    IsLeast
      { k | 1 ≤ k ∧ ∏ i ∈ Finset.range k, (4 + i) ∣ ∏ i ∈ Finset.range k, (4 + k + i) }
      207
```

Category `textbook`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/389.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/389.lean#L55).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/389.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/389.lean)
- [erdosproblems.com/389](https://www.erdosproblems.com/389)
