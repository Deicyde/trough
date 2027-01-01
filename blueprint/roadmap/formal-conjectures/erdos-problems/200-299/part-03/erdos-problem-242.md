---
declaration: theorem
origin: cited
lean: Erdos242.erdos_242, Erdos242.erdos_242.variants.schinzel_generalization, Erdos242.erdos_242.variants.mordell, Erdos242.erdos_242.variants.bloom_elsholtz
statement: formalized
---

# Erdős Problem 242

> *References:*
> - [erdosproblems.com/242](https://www.erdosproblems.com/242)
> - [Wikipedia - Erdős–Straus conjecture](https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Straus_conjecture)
> - [Si56] Sierpiński, W., Sur les décompositions de nombres rationnels en fractions primaires.
>   Mathesis (1956), 16--32.
> - [Mo69] Mordell, L. J., Diophantine equations. Pure and Applied Mathematics 30,
>   Academic Press (1969), p. 288.
> - [BlEl22] Bloom, T. F. and Elsholtz, C., Egyptian fractions. Nieuw Arch. Wiskd. (5) 23
>   (2022), no. 4, 237--245.

*Quoted from [FormalConjectures/ErdosProblems/242.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/242.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/242](https://www.erdosproblems.com/242).

The file states 4 research or textbook statements: 2 open and 2 solved.

## `Erdos242.erdos_242`

Open: stated without proof.

> For every $n>2$ there exist distinct integers $1 ≤ x < y < z$
> such that $\frac 4 n = \frac 1 x + \frac 1 y + \frac 1 z$.
> For $n \ge 3$, this is equivalent to the Erdős–Straus conjecture, which asks for positive
> integers $x, y, z$ satisfying the same equation without requiring them to be distinct; see
> [Wikipedia](https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Straus_conjecture#Distinct_unit_fractions).
> For $n = 2$, the unrestricted equation has the solution $(x, y, z) = (1, 2, 2)$.

```lean
theorem erdos_242 (n : ℕ) (hn : 2 < n) :
    ∃ x y z : ℕ, 1 ≤ x ∧ x < y ∧ y < z ∧
      (4 / n : ℚ) = 1 / x + 1 / y + 1 / z
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/242.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/242.lean#L49).

## `Erdos242.erdos_242.variants.schinzel_generalization`

Open: stated without proof.

> Schinzel conjectured (see [Si56]) the generalisation that, for any fixed $a$, if $n$ is sufficiently
> large in terms of $a$ then there exist distinct integers $1\leq x < y < z$ such that
> $\frac{a}{n} = \frac{1}{x}+\frac{1}{y}+\frac{1}{z}.$

```lean
theorem erdos_242.variants.schinzel_generalization
    (a : ℕ) (ha : 0 < a) :
    ∀ᶠ (n : ℕ) in Filter.atTop, ∃ x y z : ℕ, 1 ≤ x ∧ x < y ∧ y < z ∧
      (a / n : ℚ) = 1 / x + 1 / y + 1 / z
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/242.lean, line 60](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/242.lean#L60).

## `Erdos242.erdos_242.variants.mordell`

Solved: stated here without proof.

> Mordell [Mo69] showed that the Erdős–Straus conjecture holds for every $n > 2$ unless
> $n \equiv 1, 121, 169, 289, 361$ or $529 \pmod{840}$.

```lean
theorem erdos_242.variants.mordell (n : ℕ) (hn : 2 < n)
    (h : n % 840 ∉ ({1, 121, 169, 289, 361, 529} : Finset ℕ)) :
    ∃ x y z : ℕ, 1 ≤ x ∧ x < y ∧ y < z ∧
      (4 / n : ℚ) = 1 / x + 1 / y + 1 / z
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/242.lean, line 71](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/242.lean#L71).

## `Erdos242.erdos_242.variants.bloom_elsholtz`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000088](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000088).

> Bloom and Elsholtz [BlEl22, Theorem 1]: the Erdős–Straus conjecture holds if and only if every
> prime $p$ lies in one of the congruence classes $p \equiv -a/c \pmod{4acd - 1}$ for some
> $a, c, d \geq 1$, or $p \equiv -(4c^2d + 1)/k \pmod{4cd}$ for some $c, d, k \geq 1$ with
> $k \mid 4c^2d + 1$. Since $c$ is invertible modulo $4acd - 1$, the first condition says
> $4acd - 1 \mid cp + a$.

```lean
theorem erdos_242.variants.bloom_elsholtz :
    (∀ n : ℕ, 2 < n → ∃ x y z : ℕ, 1 ≤ x ∧ x < y ∧ y < z ∧
      (4 / n : ℚ) = 1 / x + 1 / y + 1 / z) ↔
      ∀ p : ℕ, p.Prime →
        (∃ a c d : ℕ, 0 < a ∧ 0 < c ∧ 0 < d ∧ 4 * a * c * d - 1 ∣ c * p + a) ∨
        (∃ c d k : ℕ, 0 < c ∧ 0 < d ∧ 0 < k ∧ k ∣ 4 * c ^ 2 * d + 1 ∧
          4 * c * d ∣ p + (4 * c ^ 2 * d + 1) / k)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/242.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/242.lean#L86).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/242.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/242.lean)
- [erdosproblems.com/242](https://www.erdosproblems.com/242)
