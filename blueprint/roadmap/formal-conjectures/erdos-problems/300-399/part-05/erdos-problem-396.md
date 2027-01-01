---
declaration: theorem
origin: cited
lean: Erdos396.erdos_396
statement: formalized
---

# Erdős Problem 396

> *References:*
> - [erdosproblems.com/396](https://www.erdosproblems.com/396)
> - [Eli26] Elias, *Erdős problem 396* (2026).
>   https://conjectures.io/results/ffdec10d-9647-4cb7-a69b-ace4ac5032b5
> - [Ban26] Rahil Banthia, *Runs of central binomial coefficients with the same prime divisors*
>   (2026). https://github.com/anotb/central-binomial-runs/releases/tag/v1.0.0

*Quoted from [FormalConjectures/ErdosProblems/396.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/396.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/396](https://www.erdosproblems.com/396).

The file states 1 research or textbook statement: 1 solved.

## `Erdos396.erdos_396`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000124&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000124&version=1).

> Is it true that for every $k$ there exists $n$ such that
>
> $$\prod_{0\leq i\leq k}(n-i) \mid \binom{2n}{n}?$$
>
> Elias [Eli26] proved this in Lean. Rahil Banthia [Ban26] proved that the set of such
> $n$ has positive lower density in each arithmetic progression.

```lean
theorem erdos_396 : ∀ k : ℕ, ∃ n : ℕ, descFactorial n (k + 1) ∣ centralBinom n
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/396.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/396.lean#L46).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/396.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/396.lean)
- [erdosproblems.com/396](https://www.erdosproblems.com/396)
