---
declaration: theorem
origin: cited
lean: Kourovka.«18.117».kourovka_18_117, Kourovka.«18.117».kourovka_18_117.variants.alternating, Kourovka.«18.117».kourovka_18_117.variants.ore
statement: formalized
---

# Conjecture 18.117

> by P. Shumyatsky
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51), Problem 18.117.
>
> - [Sh15] P. Shumyatsky, *Commutators of elements of coprime orders in finite groups*,
>   Forum Math., 27, no. 1 (2015), 575–583.
> - [PS12] M. A. Pellegrini and P. Shumyatsky, *Coprime commutators in $PSL(2,q)$*,
>   Arch. Math., 99 (2012), 501–507.
> - [LOST10] M. W. Liebeck, E. A. O'Brien, A. Shalev and Pham Huu Tiep, *The Ore conjecture*,
>   J. Eur. Math. Soc., 12, no. 4 (2010), 939–1008.

*Quoted from [FormalConjectures/Kourovka/18_117.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_117.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open and 2 solved.

## `Kourovka.«18.117».kourovka_18_117`

Open: stated without proof.

> Is every element of a nonabelian finite simple group a commutator of two elements of coprime
> orders?
>
> The answer is known to be "yes" for the alternating groups [Sh15] and for $PSL(2, q)$ [PS12].
>
> The hypothesis `∃ a b : G, a * b ≠ b * a` says that the group is nonabelian. The commutator
> `⁅x, y⁆` is `x * y * x⁻¹ * y⁻¹`. Other conventions give the same set of commutators, and
> coprimality of orders is symmetric, so the choice does not matter.

```lean
theorem kourovka_18_117 :
    ∀ (G : Type) (_ : Group G), Finite G → IsSimpleGroup G → (∃ a b : G, a * b ≠ b * a) →
      ∀ g : G, ∃ x y : G, g = ⁅x, y⁆ ∧ Nat.Coprime (orderOf x) (orderOf y)
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/18_117.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_117.lean#L52).

## `Kourovka.«18.117».kourovka_18_117.variants.alternating`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000112](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000112).

> Every element of the alternating group $A_n$ with $n \ge 5$ is a commutator of two elements of
> coprime orders [Sh15, Theorem 3.1]. The paper proves more: one element has odd order and the
> other has order dividing $4$.

```lean
theorem kourovka_18_117.variants.alternating (n : ℕ) (hn : 5 ≤ n) :
    ∀ g : alternatingGroup (Fin n), ∃ x y : alternatingGroup (Fin n),
      g = ⁅x, y⁆ ∧ Nat.Coprime (orderOf x) (orderOf y)
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/18_117.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_117.lean#L64).

## `Kourovka.«18.117».kourovka_18_117.variants.ore`

Solved: stated here without proof.

> Ore's conjecture, proved in [LOST10]: every element of a nonabelian finite simple group is a
> commutator. Problem 18.117 adds the condition that the two elements have coprime orders.

```lean
theorem kourovka_18_117.variants.ore :
    ∀ (G : Type) (_ : Group G), Finite G → IsSimpleGroup G → (∃ a b : G, a * b ≠ b * a) →
      ∀ g : G, ∃ x y : G, g = ⁅x, y⁆
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/18_117.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_117.lean#L74).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/18_117.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_117.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51)
