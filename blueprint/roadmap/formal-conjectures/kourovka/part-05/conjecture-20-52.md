---
declaration: theorem
origin: cited
lean: Kourovka.«20.52».kourovka_20_52, Kourovka.«20.52».kourovka_20_52.variants.no_odd_group_diff_262144, Kourovka.«20.52».kourovka_20_52.variants.burnside, Kourovka.«20.52».kourovka_20_52.variants.two_pow_three_pow
statement: formalized
---

# Conjecture 20.52

> by D. MacHale
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v50), Problem 20.52.

*Quoted from [FormalConjectures/Kourovka/20_52.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_52.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 3 solved and 1 textbook result.

## `Kourovka.«20.52».kourovka_20_52`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000152](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000152).

> Let $k(G)$ be the number of conjugacy classes of a finite group $G$. Is it true that for every
> integer $m > 0$ there exists a finite non-abelian group $G(m)$ of odd order such that
> $|G(m)| - k(G(m)) = 16m$?
>
> The answer is no: $m = 16384$ ($16m = 262144$) is impossible. See the linked Lean 4 formal proof.

```lean
theorem kourovka_20_52 :
    ¬ ∀ m > 0, ∃ (G : Type) (_ : Group G), Finite G ∧ (∃ a b : G, a * b ≠ b * a) ∧
      Odd (Nat.card G) ∧ Nat.card G = Nat.card (ConjClasses G) + 16 * m
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/20_52.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_52.lean#L42).

## `Kourovka.«20.52».kourovka_20_52.variants.no_odd_group_diff_262144`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000152](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000152).

> Counterexample to Problem 20.52 at $m = 16384$ ($16m = 262144$): no finite group $G$ of odd order
> satisfies $|G| - k(G) = 262144$.

```lean
theorem kourovka_20_52.variants.no_odd_group_diff_262144 :
    ∀ (G : Type) (_ : Group G), Finite G → Odd (Nat.card G) →
      Nat.card G ≠ Nat.card (ConjClasses G) + 262144
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/20_52.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_52.lean#L54).

## `Kourovka.«20.52».kourovka_20_52.variants.burnside`

Textbook result, stated without proof.

> Burnside's theorem: if $G$ is a finite group of odd order with $k(G)$ conjugacy classes, then
> $16$ divides $|G| - k(G)$. The notebook states this result in Problem 20.52.

```lean
theorem kourovka_20_52.variants.burnside :
    ∀ (G : Type) (_ : Group G), Finite G → Odd (Nat.card G) →
      (16 : ℤ) ∣ Nat.card G - Nat.card (ConjClasses G)
```

Category `textbook`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/20_52.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_52.lean#L64).

## `Kourovka.«20.52».kourovka_20_52.variants.two_pow_three_pow`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000062](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000062).

> A partial answer to Problem 20.52: for every $r \ge 0$ there is a finite non-abelian group $G$
> of odd order with $|G| - k(G) = 16 \cdot 2^{3^r - 1}$. One can take $G = N \rtimes C_3$, where
> $N = \mathbb{Z}[\omega] / (\beta)$ is a quotient of the Eisenstein integers with
> $|N| = 3(2^{3^r} + 1)$ and a generator of $C_3$ acts by multiplication by $\omega$.

```lean
theorem kourovka_20_52.variants.two_pow_three_pow :
    ∀ r : ℕ, ∃ (G : Type) (_ : Group G), Finite G ∧ (∃ a b : G, a * b ≠ b * a) ∧
      Odd (Nat.card G) ∧ Nat.card G = Nat.card (ConjClasses G) + 16 * 2 ^ (3 ^ r - 1)
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/20_52.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_52.lean#L78).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/20_52.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_52.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v50)
