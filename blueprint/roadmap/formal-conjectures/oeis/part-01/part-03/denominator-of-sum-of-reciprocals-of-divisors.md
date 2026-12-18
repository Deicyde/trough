---
declaration: theorem
origin: cited
lean: OeisA17666.conjecture, OeisA17666.conjecture.variants.iff_no_odd_multiperfect
statement: formalized
---

# Denominator of sum of reciprocals of divisors

> Denominator of sum of reciprocals of divisors of $n$:
>
> $$\sum_{d \mid n} \frac{1}{d} = \frac{\sigma(n)}{n}$$
>
> in lowest terms.
>
> *References:*
> - [A017666](https://oeis.org/A017666)
> - [A007691](https://oeis.org/A007691)

*Quoted from [FormalConjectures/OEIS/17666.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/17666.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 solved. It also has 5 test statements, counted here but not shown.

## `OeisA17666.conjecture`

Open: stated without proof.

> If $a(n)$ is in A005153, then $n$ is in A005153.
> - Jaycob Coleman, Sep 27 2014
>
> We require $0 < n$ because $a(0) = 1$ is in A005153 (practical numbers), but $0$ is not.

```lean
theorem conjecture (n : ℕ) (hn : 0 < n) : OeisA5153.A (a n) → OeisA5153.A n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/17666.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/17666.lean#L64).

## `OeisA17666.conjecture.variants.iff_no_odd_multiperfect`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-06-000036&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-06-000036&version=1).

> `conjecture` holds for all $n > 0$ if and only if there is no odd multiply-perfect number $m > 1$
> ([A007691](https://oeis.org/A007691)).
>
> Proved and formalized in Lean 4 by LainsNL, with AI assistance.

```lean
theorem conjecture.variants.iff_no_odd_multiperfect :
    (∀ n, 0 < n → OeisA5153.A (a n) → OeisA5153.A n) ↔
      ∀ m : ℕ, 1 < m → Odd m → ¬ m ∣ ∑ d ∈ m.divisors, d
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/17666.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/17666.lean#L75).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/17666.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/17666.lean)
- [A017666](https://oeis.org/A017666)
