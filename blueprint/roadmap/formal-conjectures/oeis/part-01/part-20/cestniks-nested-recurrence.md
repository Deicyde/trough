---
declaration: theorem
origin: cited
lean: OeisA399998.total_and_asymptotic
statement: formalized
---

# Cestnik's nested recurrence

> The recurrence starts at $a(0)=0$ and sets
> $a(n+1)=a(n-a(a(n))^2)+1$. Each new term is one more than an earlier term.
> The references form a rooted tree in which the value of a term is its depth.
>
> *References:*
> - [A399998](https://oeis.org/A399998)
> - [Official term table](https://oeis.org/A399998/b399998.txt)

*Quoted from [FormalConjectures/OEIS/399998.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/399998.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 14 test statements and 3 API statements, counted here but not shown.

## `OeisA399998.total_and_asymptotic`

Open: stated without proof.

> "a(n) ~ 2^(1/4)*n^(1/2) (conjectured)."
> — [A399998](https://oeis.org/A399998).
>
> The recurrence is defined for every $n\ge0$, with $a(n)\sim2^{1/4}\sqrt n$.

```lean
theorem total_and_asymptotic :
    ∃ f : ℕ → ℕ, (∀ n, a n = some (f n)) ∧
      Asymptotics.IsEquivalent Filter.atTop (fun n => (f n : ℝ))
        (fun n => (2 : ℝ) ^ (1 / 4 : ℝ) * Real.sqrt n)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [40 Sequences, series, summability](../../../by-subject/part-02/40-sequences-series-summability/README.md). Declared in [FormalConjectures/OEIS/399998.lean, line 147](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/399998.lean#L147).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/399998.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/399998.lean)
- [A399998](https://oeis.org/A399998)
