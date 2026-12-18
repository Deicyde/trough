---
declaration: theorem
origin: cited
lean: Kourovka.«11.8b».kourovka_11_8b, Kourovka.«11.8b».kourovka_11_8b', Kourovka.«11.8b».irr_equiv_blocks, Kourovka.«11.8b».reindex, Kourovka.«11.8b».sameDegrees_iff_algEquiv
statement: formalized
---

# Conjecture 11.8(b)

> by Ya. G. Berkovich
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v49)

*Quoted from [FormalConjectures/Kourovka/11_8b.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/11_8b.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 2 open and 3 textbook results.

## `Kourovka.«11.8b».kourovka_11_8b`

Open: stated without proof.

> Let $G$ and $H$ be finite groups with the same multiset of irreducible complex
> character degrees.
> Is $H$ soluble whenever $G$ is soluble?

```lean
theorem kourovka_11_8b : ∀ (G : Type) [Group G] [Finite G] (H : Type) [Group H] [Finite H],
  SameDegrees G H → Group.IsSolvable G → Group.IsSolvable H
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/11_8b.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/11_8b.lean#L46).

## `Kourovka.«11.8b».kourovka_11_8b'`

Open: stated without proof.

> Let $G$ and $H$ be finite groups whose complex group algebras are isomorphic as
> $\mathbb{C}$-algebras. Is $H$ soluble whenever $G$ is soluble?
> This is the group-algebra formulation of Kourovka Problem 11.8(b).

```lean
theorem kourovka_11_8b': ∀  (G : Type) [Group G] [Finite G] (H: Type) [Group H] [Finite H],
  Nonempty (MonoidAlgebra ℂ G≃ₐ[ℂ] MonoidAlgebra ℂ H) →
  Group.IsSolvable G → Group.IsSolvable H
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/11_8b.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/11_8b.lean#L53).

## `Kourovka.«11.8b».irr_equiv_blocks`

Textbook result, stated without proof.

> In a decomposition of $\mathbb{C}[G]$ into nonzero full matrix algebras, the block indices
> correspond bijectively to the irreducible complex characters of $G$.
> The size of each block is the degree of its corresponding character.
> The nonzero-size hypothesis excludes empty matrix blocks.

```lean
theorem irr_equiv_blocks (G : Type) [Group G] [Finite G] (n : ℕ)
  (d : Fin n → ℕ)(hd : ∀ i, NeZero (d i)):
  Nonempty (MonoidAlgebra ℂ G ≃ₐ[ℂ] Π i, Matrix (Fin (d i)) (Fin (d i)) ℂ)
  → ∃ bij : Fin n ≃ Irr₁ G, ∀ i, (bij i).val 1 = d i
```

Category `textbook`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/11_8b.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/11_8b.lean#L68).

## `Kourovka.«11.8b».reindex`

Textbook result, proved here.

> Reordering matrix factors along a bijection that preserves their sizes gives an equivalence
> of the product algebras over $\mathbb{C}$.

```lean
lemma reindex (n m :ℕ) (d : Fin n → ℕ) (d' : Fin m → ℕ) (σ : Fin n ≃ Fin m): (∀ i, d' (σ i) = d i)
  → Nonempty ( (Π i, Matrix (Fin (d i)) (Fin (d i)) ℂ)
    ≃ₐ[ℂ]  (Π j, Matrix (Fin (d' j)) (Fin (d' j)) ℂ))
```

Category `textbook`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/11_8b.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/11_8b.lean#L76).

## `Kourovka.«11.8b».sameDegrees_iff_algEquiv`

Textbook result, proved here.

> Two finite groups have the same multiset of irreducible complex character degrees if and only
> if their complex group algebras are isomorphic as $\mathbb{C}$-algebras.

```lean
theorem sameDegrees_iff_algEquiv (G : Type) [Group G] [Finite G]
  (H: Type) [Group H] [Finite H] : SameDegrees G H
  ↔ Nonempty (MonoidAlgebra ℂ G≃ₐ[ℂ] MonoidAlgebra ℂ H)
```

Category `textbook`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/11_8b.lean, line 88](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/11_8b.lean#L88).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/11_8b.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/11_8b.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v49)
