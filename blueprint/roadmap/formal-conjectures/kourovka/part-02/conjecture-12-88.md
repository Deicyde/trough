---
declaration: theorem
origin: cited
lean: Kourovka.«12.88».kourovka_12_88
statement: formalized
---

# Conjecture 12.88

> by V. I. Trofimov
>
> *References:*
> - [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 12.88.
> - [Wi17] G. A. Willis, [*The scale function and lattices*](https://arxiv.org/abs/1602.04417),
>   Proc. Amer. Math. Soc. 145 (2017), no. 7, 3185–3190.

*Quoted from [FormalConjectures/Kourovka/12_88.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/12_88.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `Kourovka.«12.88».kourovka_12_88`

Solved: stated here without proof.

> An undirected graph is called a locally finite Cayley graph of a group $G$ if its vertex set can be
> identified with the set of elements of $G$ in such a way that, for some finite generating set
> $X=X^{-1}$ of $G$ not containing $1$, two vertices $g$ and $h$ are adjacent if and only if
> $g^{-1}h\in X$. Do there exist two finitely generated groups with the same locally finite Cayley
> graph, one of which is periodic and the other is not periodic?
>
> The two groups $G$ and $H$ have the same Cayley graph for the generating sets $X$ and $Y$ if there
> is a bijection $e:G\to H$ that preserves adjacency in both directions.
>
> The answer is negative. This follows from Proposition 2.7 of [Wi17], although that paper does not
> mention the problem and version 52 of the Notebook still lists it as open. The automorphism group
> $A$ of the common Cayley graph, with the topology of pointwise convergence, is a totally
> disconnected, locally compact group. Both $G$ and $H$ act on the graph by left multiplication,
> simply transitively on the vertices, so both embed in $A$ as cocompact lattices. If $G$ is periodic,
> then by the proposition every element of $A$ generates a subgroup with compact closure. For an
> element of the discrete subgroup $H$ this subgroup is finite, so $H$ is periodic too.

```lean
theorem kourovka_12_88 :
    ¬ ∃ (G H : Type) (_ : Group G) (_ : Group H) (X : Set G) (Y : Set H) (e : G ≃ H),
      (X.Finite ∧ X⁻¹ = X ∧ 1 ∉ X ∧ Subgroup.closure X = ⊤) ∧
      (Y.Finite ∧ Y⁻¹ = Y ∧ 1 ∉ Y ∧ Subgroup.closure Y = ⊤) ∧
      (∀ g h : G, g⁻¹ * h ∈ X ↔ (e g)⁻¹ * e h ∈ Y) ∧
      (∀ g : G, IsOfFinOrder g) ∧ ¬ ∀ h : H, IsOfFinOrder h
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/12_88.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/12_88.lean#L56).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/12_88.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/12_88.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
