---
declaration: theorem
origin: cited
lean: RotaBasisConjecture.rota_basis_conjecture, RotaBasisConjecture.rota_basis_conjecture.variants.vector_space, RotaBasisConjecture.rota_basis_conjecture.variants.rank_le_three, RotaBasisConjecture.rota_basis_conjecture.variants.prime_sub_one, RotaBasisConjecture.rota_basis_conjecture.variants.halfway
statement: formalized
---

# Rota's basis conjecture

> Let $M$ be a matroid of rank $n$ with $n$ disjoint bases $B_1, \dots, B_n$. Rota conjectured that
> there are $n$ disjoint bases $C_1, \dots, C_n$ such that each $C_i$ contains exactly one element of
> each $B_j$. Equivalently, the elements of the $B_j$ can be arranged in an $n \times n$ matrix whose
> rows are the $B_j$ and whose columns are also bases.
>
> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Rota%27s_basis_conjecture)
> - [Open Problem Garden](http://www.openproblemgarden.org/op/rotas_basis_conjecture)
> - [HR94] Huang, R. and Rota, G.-C., *On the relations of various conjectures on Latin squares and
>   straightening coefficients*. Discrete Math. 128 (1994), 225-236, Conjecture 4.
> - [Cha95] Chan, W., *An exchange property of matroid*. Discrete Math. 146 (1995), 299-302.
> - [GeHu06] Geelen, J. and Humphries, P. J., *Rota's basis conjecture for paving matroids*.
>   SIAM J. Discrete Math. 20 (2006), 1042-1045.
> - [Gly10] Glynn, D. G., *The conjectures of Alon-Tarsi and Rota in dimension prime minus one*.
>   SIAM J. Discrete Math. 24 (2010), 394-399.
> - [BKPS20] Bucić, M., Kwan, M., Pokrovskiy, A. and Sudakov, B., *Halfway to Rota's basis
>   conjecture*. Int. Math. Res. Not. IMRN (2020).
>   [arXiv:1810.07462](https://arxiv.org/abs/1810.07462)
> - [McG24] McGuinness, S., *Rota's basis conjecture for matroids with density close to one*.
>   Adv. in Appl. Math. 152 (2024), 102593.

*Quoted from [FormalConjectures/Wikipedia/RotaBasisConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/RotaBasisConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 2 open and 3 solved. It also has 1 test statement, counted here but not shown.

## `RotaBasisConjecture.rota_basis_conjecture`

Open: stated without proof.

> **Rota's basis conjecture.** Let $M$ be a matroid of rank $n$ and let $B_1, \dots, B_n$ be
> pairwise disjoint bases of $M$. Then there are pairwise disjoint bases $C_1, \dots, C_n$ of $M$
> such that $|C_i \cap B_j| = 1$ for all $i$ and $j$.
>
> Rota stated it in 1989; it was first published in [HR94]. It is known for $n \le 3$ [Cha95] and
> for paving matroids [GeHu06].

```lean
theorem rota_basis_conjecture {α : Type*} (M : Matroid α) (n : ℕ) (hr : M.eRank = n)
    (B : Fin n → Set α) (hB : ∀ i, M.IsBase (B i)) (hdisj : Pairwise (Disjoint on B)) :
    ∃ C : Fin n → Set α, (∀ i, M.IsBase (C i)) ∧ Pairwise (Disjoint on C) ∧
      ∀ i j, (C i ∩ B j).ncard = 1
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/RotaBasisConjecture.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/RotaBasisConjecture.lean#L70).

## `RotaBasisConjecture.rota_basis_conjecture.variants.vector_space`

Open: stated without proof.

> The vector space version [HR94, Conjecture 4]: if $B_1, \dots, B_n$ are bases of an
> $n$-dimensional vector space $V$, written as rows of an $n \times n$ array, then the entries of
> each row can be permuted so that every column is also a basis of $V$. Vectors may repeat across
> the $B_i$.
>
> [HR94] states this over an infinite field. The statement here allows any field, which is the
> case of `rota_basis_conjecture` for matroids representable over that field.

```lean
theorem rota_basis_conjecture.variants.vector_space {K V : Type*} [Field K] [AddCommGroup V]
    [Module K V] (n : ℕ) (hV : Module.finrank K V = n) (B : Fin n → Fin n → V)
    (hB : ∀ i, LinearIndependent K (B i)) :
    ∃ σ : Fin n → Equiv.Perm (Fin n), ∀ j, LinearIndependent K fun i ↦ B i (σ i j)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Wikipedia/RotaBasisConjecture.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/RotaBasisConjecture.lean#L86).

## `RotaBasisConjecture.rota_basis_conjecture.variants.rank_le_three`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000060](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000060).

> Rota's basis conjecture holds for matroids of rank at most $3$ [Cha95].

```lean
theorem rota_basis_conjecture.variants.rank_le_three {α : Type*} (M : Matroid α) (n : ℕ)
    (hn : n ≤ 3) (hr : M.eRank = n) (B : Fin n → Set α) (hB : ∀ i, M.IsBase (B i))
    (hdisj : Pairwise (Disjoint on B)) :
    ∃ C : Fin n → Set α, (∀ i, M.IsBase (C i)) ∧ Pairwise (Disjoint on C) ∧
      ∀ i j, (C i ∩ B j).ncard = 1
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/RotaBasisConjecture.lean, line 95](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/RotaBasisConjecture.lean#L95).

## `RotaBasisConjecture.rota_basis_conjecture.variants.prime_sub_one`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000148](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000148).

> The vector space version holds in dimension $p - 1$ for every prime $p$, over every field of
> characteristic zero [Gly10]. Glynn proves that the numbers of even and odd Latin squares of order
> $p - 1$ differ, which implies the conjecture in that dimension by [HR94].

```lean
theorem rota_basis_conjecture.variants.prime_sub_one {K V : Type*} [Field K] [CharZero K]
    [AddCommGroup V] [Module K V] {p : ℕ} (hp : p.Prime) (hV : Module.finrank K V = p - 1)
    (B : Fin (p - 1) → Fin (p - 1) → V) (hB : ∀ i, LinearIndependent K (B i)) :
    ∃ σ : Fin (p - 1) → Equiv.Perm (Fin (p - 1)),
      ∀ j, LinearIndependent K fun i ↦ B i (σ i j)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Wikipedia/RotaBasisConjecture.lean, line 109](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/RotaBasisConjecture.lean#L109).

## `RotaBasisConjecture.rota_basis_conjecture.variants.halfway`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000092](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000092).

> For every $\varepsilon > 0$ and every large enough $n$, a matroid of rank $n$ with $n$ disjoint
> bases $B_1, \dots, B_n$ has at least $(1/2 - \varepsilon) n$ pairwise disjoint bases that each
> meet every $B_j$ in exactly one element [BKPS20]. See also [McG24, Section 1].

```lean
theorem rota_basis_conjecture.variants.halfway (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ n : ℕ in Filter.atTop, ∀ {α : Type} (M : Matroid α), M.eRank = n →
      ∀ B : Fin n → Set α, (∀ i, M.IsBase (B i)) → Pairwise (Disjoint on B) →
        ∃ k : ℕ, (1 / 2 - ε) * n ≤ k ∧ ∃ C : Fin k → Set α, (∀ i, M.IsBase (C i)) ∧
          Pairwise (Disjoint on C) ∧ ∀ i j, (C i ∩ B j).ncard = 1
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/RotaBasisConjecture.lean, line 123](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/RotaBasisConjecture.lean#L123).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/RotaBasisConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/RotaBasisConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Rota%27s_basis_conjecture)
