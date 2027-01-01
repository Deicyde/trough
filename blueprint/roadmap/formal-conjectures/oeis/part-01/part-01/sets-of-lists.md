---
declaration: theorem
origin: cited
lean: OeisA262.bala_theorem1, OeisA262.conjecture
statement: formalized
---

# Sets of lists

> $a(n)$ is the number of partitions of $\{1, \ldots, n\}$ into any number of lists, where a list
> is an ordered subset. Its e.g.f. is $\sum_{n \ge 0} a(n) x^n/n! = \exp(x/(1-x))$.
>
> *References:*
> - [A000262](https://oeis.org/A000262), N. J. A. Sloane.
> - [Ba17] P. Bala, [Integer sequences that become periodic on reduction modulo k for all
>   k](https://oeis.org/A047974/a047974_1.pdf), Dec 03 2017, Theorem 1.

*Quoted from [FormalConjectures/OEIS/262.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/262.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 solved. It also has 5 test statements, counted here but not shown.

## `OeisA262.bala_theorem1`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-14-000009](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-14-000009).

> Bala's Theorem 1 [Ba17]: if $\sum a(n) x^n/n! = F(x)\exp(x G(x))$ with $F, G \in \mathbb{Z}[[x]]$
> and $G(0) = 1$, then $a(n + k) \equiv a(n) \pmod k$ for all $n$ and $k$.
>
> Formal proof by Wentao Li, with AI assistance. It follows Bala's recurrence argument [Ba17].

```lean
theorem bala_theorem1 :
    ∀ F G : ℤ⟦X⟧, constantCoeff G = 1 → ∀ a : ℕ → ℤ,
      egf a = map (Int.castRingHom ℚ) F * (exp ℚ).subst (X * map (Int.castRingHom ℚ) G) →
        ∀ n k : ℕ, a (n + k) ≡ a n [ZMOD k]
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/262.lean, line 131](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/262.lean#L131).

## `OeisA262.conjecture`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-14-000009](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-14-000009).

> "We conjecture that for k = 2,3,4,..., the difference a(n+k) - a(n) is divisible by k: if true,
> then for each k the sequence a(n) taken modulo k is periodic with period dividing k."
> - Peter Bala, Nov 14 2017.
>
> The theorem states that $\exp(x/(1-x))$ has a unique integer coefficient sequence and that this
> sequence satisfies the conjecture. Bala proved the conjecture [Ba17]. Formal proof by Wentao Li,
> with AI assistance, from Bala's Theorem 1 with $F = 1$ and $G = 1/(1-x)$. Ahaan Kallat gave an
> independent Lean proof of the congruence by a different route, in
> [ahaankallat/congruence-phenomena-higher-order-lean](https://github.com/ahaankallat/congruence-phenomena-higher-order-lean/tree/8ca3c4250c58f47eadabd82bcd5650f3d0632d7b).

```lean
theorem conjecture :
    (∃! a : ℕ → ℤ, egf a = (exp ℚ).subst (X * (1 - X)⁻¹)) ∧
      ∀ a : ℕ → ℤ, egf a = (exp ℚ).subst (X * (1 - X)⁻¹) → PeriodicModAll a
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/262.lean, line 150](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/262.lean#L150).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/262.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/262.lean)
- [A000262](https://oeis.org/A000262)
