---
declaration: theorem
origin: cited
lean: Kourovka.«1.20».kourovka_1_20, Kourovka.«1.20».kourovka_1_20.variants.classes, Kourovka.«1.20».kourovka_1_20.variants.dedekind, Kourovka.«1.20».kourovka_1_20.variants.simple, Kourovka.«1.20».kourovka_1_20.variants.uniform_dedekind, Kourovka.«1.20».kourovka_1_20.variants.uniform_simple, Kourovka.«1.20».kourovka_1_20.variants.prime_mul
statement: formalized
---

# Problem 1.20 (Definability of normal subgroups)

> by Yu. L. Ershov
>
> For which groups, and for which classes of groups, is the lattice of normal subgroups
> first-order definable in the lattice of all subgroups?
>
> Formulas use inclusion as the only nonlogical symbol. Meets and joins are greatest lower and
> least upper bounds, so their graphs are definable from inclusion.
>
> *References:*
> - [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51)
> - R. Schmidt, [*Subgroup Lattices of Groups*](https://doi.org/10.1515/9783110868647), 1994,
>   §2.2, on groups with the subgroup lattice of an elementary abelian group.

*Quoted from [FormalConjectures/Kourovka/1_20.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/1_20.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 7 research or textbook statements: 2 open and 5 textbook results. It also has 1 test statement and 4 API statements, counted here but not shown.

## `Kourovka.«1.20».kourovka_1_20`

Open: stated without proof.

> For which groups is the set of normal subgroups parameter-free first-order
> definable in the lattice of all subgroups?

```lean
theorem kourovka_1_20 : ∀ (G : Type) [Group G],
    IsNormalLatticeDefinable G ↔ kourovka_1_20.answer G
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/1_20.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/1_20.lean#L62).

## `Kourovka.«1.20».kourovka_1_20.variants.classes`

Open: stated without proof.

> For which classes of groups does a single parameter-free first-order formula define the
> normal subgroups in the lattice of all subgroups of every group in the class?

```lean
theorem kourovka_1_20.variants.classes : ∀ C : (G : Type) → [Group G] → Prop,
    IsUniformlyNormalLatticeDefinable C ↔ kourovka_1_20.variants.classes.answer C
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/1_20.lean, line 71](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/1_20.lean#L71).

## `Kourovka.«1.20».kourovka_1_20.variants.dedekind`

Textbook result, proved here.

> In a Dedekind group every subgroup satisfies the truth formula.

```lean
theorem kourovka_1_20.variants.dedekind (G : Type*) [Group G] (h : ∀ H : Subgroup G, H.Normal) :
    IsNormalLatticeDefinable G
```

Category `textbook`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/1_20.lean, line 115](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/1_20.lean#L115).

## `Kourovka.«1.20».kourovka_1_20.variants.simple`

Textbook result, proved here.

> In a simple group normality is equivalent to being an endpoint.

```lean
theorem kourovka_1_20.variants.simple (G : Type*) [Group G] [IsSimpleGroup G] :
    IsNormalLatticeDefinable G
```

Category `textbook`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/1_20.lean, line 121](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/1_20.lean#L121).

## `Kourovka.«1.20».kourovka_1_20.variants.uniform_dedekind`

Textbook result, proved here.

> The truth formula defines normality uniformly on the class of Dedekind groups.

```lean
theorem kourovka_1_20.variants.uniform_dedekind :
    IsUniformlyNormalLatticeDefinable (fun G _ ↦ ∀ H : Subgroup G, H.Normal)
```

Category `textbook`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/1_20.lean, line 127](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/1_20.lean#L127).

## `Kourovka.«1.20».kourovka_1_20.variants.uniform_simple`

Textbook result, proved here.

> The endpoint formula defines normality uniformly on the class of simple groups.

```lean
theorem kourovka_1_20.variants.uniform_simple :
    IsUniformlyNormalLatticeDefinable (fun G _ ↦ IsSimpleGroup G)
```

Category `textbook`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/1_20.lean, line 133](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/1_20.lean#L133).

## `Kourovka.«1.20».kourovka_1_20.variants.prime_mul`

Textbook result, proved here.

> For groups of order $pq$ with primes $p \le q$, normality is definable precisely when every
> subgroup is normal. The proper nontrivial subgroups form an antichain, so a lattice automorphism
> exchanges a normal subgroup of order $q$ with any other of them.

```lean
theorem kourovka_1_20.variants.prime_mul (G : Type*) [Group G] {p q : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hpq : p ≤ q) (hG : Nat.card G = p * q) :
    IsNormalLatticeDefinable G ↔ ∀ H : Subgroup G, H.Normal
```

Category `textbook`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/1_20.lean, line 189](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/1_20.lean#L189).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/1_20.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/1_20.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v51)
