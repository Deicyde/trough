---
declaration: theorem
origin: cited
lean: OeisA326097.conjecture
statement: formalized
---

# E.g.f. $A(x)$ with $1 = \sum_{n \ge 0} ((1+x)^n - A(x))^n / n!$

> The sequence is $a(k) = k!\,[x^k]\,A(x)$, where the e.g.f. $A(x)$ satisfies
>
> $$1 = \sum_{n \ge 0} \frac{((1+x)^n - A(x))^n}{n!}.$$
>
> The sum converges in the $x$-adic topology. The equation has exactly one solution in
> $\mathbb{Q}[[x]]$.
>
> *References:*
> - [A326097](https://oeis.org/A326097), Paul D. Hanna, 2019.

*Quoted from [FormalConjectures/OEIS/326097.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/326097.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 5 test statements and 1 API statement, counted here but not shown.

## `OeisA326097.conjecture`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-16-000002](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-16-000002).

> "a(4*n+2) = 1 (mod 2), otherwise the terms a(k) are even for k > 3 (conjecture)."
> - Paul D. Hanna, Jun 06 2019.
>
> This theorem is a slightly stronger form. It also shows that every $a(k)$ is an integer, and it
> gives the parity of $a(0)$, $a(1)$ and $a(3)$: $a(k)$ is odd if and only if $k \in \{0, 1, 3\}$
> or $k \equiv 2 \pmod 4$.
>
> Proved by Wentao Li, with AI assistance.

```lean
theorem conjecture (A : ℚ⟦X⟧) (hA : IsSolution (1 + X) A) (k : ℕ) :
    ∃ z : ℤ, a A k = z ∧ (Odd z ↔ k = 0 ∨ k = 1 ∨ k = 3 ∨ k % 4 = 2)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [13 Commutative algebra](../../../by-subject/part-01/13-commutative-algebra/README.md). Declared in [FormalConjectures/OEIS/326097.lean, line 89](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/326097.lean#L89).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/326097.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/326097.lean)
- [A326097](https://oeis.org/A326097)
