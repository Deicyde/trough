---
declaration: theorem
origin: cited
lean: Erdos69.erdos_69, Erdos69.erdos_69.variants.specialisation_of_erdos_257
statement: formalized
---

# Erdős Problem 69

> *References:*
> - [erdosproblems.com/69](https://www.erdosproblems.com/69)
> - [TaTe25] Tao, T. and Teräväinen, J., *Quantitative correlations and some problems on prime factors
>   of consecutive integers*. arXiv:2512.01739 (2025).

*Quoted from [FormalConjectures/ErdosProblems/69.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/69.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/69](https://www.erdosproblems.com/69).

The file states 2 research or textbook statements: 2 solved.

## `Erdos69.erdos_69`

Solved: stated here without proof.

> Is
>
> $$
> \sum_{n\geq 2}\frac{\omega(n)}{2^n}
> $$
>
> irrational? (Here $\omega(n)$ counts the number of distinct prime divisors of $n$.)
>
> The answer is yes: this was proved unconditionally in [TaTe25, Theorem 1.3].

```lean
theorem erdos_69 : Irrational <| ∑' n, (ω (n + 2) : ℝ) / 2 ^ (n + 2)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/69.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/69.lean#L45).

## `Erdos69.erdos_69.variants.specialisation_of_erdos_257`

Proved here.

> Tao observed that `erdos_69` is a special case of `erdos_257`, since
>
> $$
> \sum_{n\geq 2}\frac{\omega(n)}{2^n} = \sum_p \frac{1}{2^p - 1}.
> $$

```lean
theorem erdos_69.variants.specialisation_of_erdos_257 :
    let A := { n : ℕ | n.Prime }
    ∑' n, ω (n + 2) / (2 ^ (n + 2) : ℝ) = ∑' p : A, 1 / (2 ^ p.1 - 1)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/69.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/69.lean#L55).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/69.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/69.lean)
- [erdosproblems.com/69](https://www.erdosproblems.com/69)
