---
declaration: theorem
origin: cited
lean: OeisA86766.conjecture1, OeisA86766.conjecture2, OeisA86766.conjecture3
statement: formalized
---

# Smallest $r$ such that (concatenation of $n$, $r$ times) $\cdot 10 + 1$ is prime

> $a(n)$ is the smallest $r$ where (concatenation of $n$, $r$ times with itself) $\cdot 10 + 1$
> is a prime, or $0$ if no such number exists.
> The number resulting from concatenating $n$, $r$ times, is
> $n \cdot \sum_{i=0}^{r-1} (10^d)^i$, where $d$ is the number of digits of $n$.
>
> *References:*
> - [A086766](https://oeis.org/A086766)

*Quoted from [FormalConjectures/OEIS/86766.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/86766.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 2 open and 1 solved. It also has 5 test statements, counted here but not shown.

## `OeisA86766.conjecture1`

Open: stated without proof.

> What is the smallest integer $m > 1$ such that $a(10^m)$ is nonzero?
> - _Farideh Firoozbakht_, Jan 07 2015

```lean
theorem conjecture1 :
    conjecture1.answer =
      if h : ∃ m, 1 < m ∧ a (10 ^ m) ≠ 0 then
        some (sInf {m | 1 < m ∧ a (10 ^ m) ≠ 0})
      else
        none
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/86766.lean, line 149](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/86766.lean#L149).

## `OeisA86766.conjecture2`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000028](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000028).

> Conjecture: If $n$ is not of the form $10^m$ then $a(n)$ is nonzero.
> - _Farideh Firoozbakht_, Jan 07 2015
>
> This is false: e.g. for $n = 104040$ (and also $n = 750760$), which is not a power of $10$,
> every candidate $p_r = 10 n \sum_{i=0}^{r-1} 10^{6i} + 1$ satisfies
> $999999 \cdot p_r = (1020 \cdot 10^{3r} - 201)(1020 \cdot 10^{3r} + 201)$ and is therefore
> composite for all $r \geq 1$, so $a(104040) = 0$.

```lean
theorem conjecture2 :
    ¬ ∀ (n : ℕ), 0 < n → (∀ m : ℕ, n ≠ 10 ^ m) → a n ≠ 0
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/86766.lean, line 169](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/86766.lean#L169).

## `OeisA86766.conjecture3`

Open: stated without proof.

> What is the smallest odd prime $p$ such that $(10^{p^2}-1)/(10^p-1)$ is a prime number
> (and $a(10^{p-1})$ could be nonzero)?
> - _Farideh Firoozbakht_, Jan 07 2015

```lean
theorem conjecture3 :
    conjecture3.answer =
      if h : ∃ p, p.Prime ∧ 2 < p ∧ ((10 ^ (p ^ 2) - 1) / (10 ^ p - 1)).Prime then
        some (sInf {p | p.Prime ∧ 2 < p ∧ ((10 ^ (p ^ 2) - 1) / (10 ^ p - 1)).Prime})
      else
        none
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/86766.lean, line 182](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/86766.lean#L182).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/86766.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/86766.lean)
- [A086766](https://oeis.org/A086766)
