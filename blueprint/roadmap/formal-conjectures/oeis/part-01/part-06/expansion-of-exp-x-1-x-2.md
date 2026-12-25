---
declaration: theorem
origin: cited
lean: OeisA82579.conjecture
statement: formalized
---

# Expansion of $\exp(x/(1-x)^2)$

> The sequence lists the e.g.f. coefficients of $\exp(x/(1-x)^2)$: $\sum_{n \ge 0} a(n) x^n/n! =
> \exp(x/(1-x)^2)$.
>
> *References:*
> - [A082579](https://oeis.org/A082579), Emanuele Munarini, 2003.
> - [Ba17] P. Bala, [Integer sequences that become periodic on reduction modulo k for all
>   k](https://oeis.org/A047974/a047974_1.pdf), Dec 03 2017, Theorem 1.

*Quoted from [FormalConjectures/OEIS/82579.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OEIS/82579.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 5 test statements, counted here but not shown.

## `OeisA82579.conjecture`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-14-000009](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-14-000009).

> "More generally, we conjecture that for k = 2,3,4,... the difference a(n+k) - a(n) is divisible
> by k: if true, then for each k the sequence a(n) taken modulo k would be periodic with period
> dividing k."
> - Peter Bala, Nov 14 2017.
>
> The theorem states that $\exp(x/(1-x)^2)$ has a unique integer coefficient sequence and that this
> sequence satisfies the conjecture. Bala proved the conjecture [Ba17]. Formal proof by Wentao Li,
> with AI assistance, from Bala's Theorem 1 with $F = 1$ and $G = 1/(1-x)^2$. Ahaan Kallat gave an
> independent Lean proof of the congruence by a different route, in
> [ahaankallat/congruence-phenomena-higher-order-lean](https://github.com/ahaankallat/congruence-phenomena-higher-order-lean/tree/8ca3c4250c58f47eadabd82bcd5650f3d0632d7b).

```lean
theorem conjecture :
    (∃! a : ℕ → ℤ, egf a = (exp ℚ).subst (X * ((1 - X) ^ 2)⁻¹)) ∧
      ∀ a : ℕ → ℤ, egf a = (exp ℚ).subst (X * ((1 - X) ^ 2)⁻¹) → PeriodicModAll a
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/82579.lean, line 169](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OEIS/82579.lean#L169).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/82579.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OEIS/82579.lean)
- [A082579](https://oeis.org/A082579)
