---
declaration: theorem
origin: cited
lean: CherlinZilberConjecture.cherlin_zilber_conjecture
statement: formalized
---

# The Cherlin–Zilber algebraicity conjecture

> The Cherlin–Zilber conjecture asserts that every infinite simple group of finite Morley rank is
> isomorphic to the group of $K$-points of a simple algebraic group over an algebraically closed
> field $K$.
>
> The conjecture is known for groups of Morley rank at most $3$, and for groups of even or mixed
> type. The general case remains open. Katrin Tent's ICM 2026 lecture records that the general case
> is still wide open, and Karhumäki–Ramsey likewise treat the conjecture as open.
>
> *References:*
> - [Zi77] B. I. Zilber, *Groups and rings whose theory is categorical*, Fund. Math. **95** (1977),
>   173–188.
> - [Ch79] G. Cherlin, *Groups of small Morley rank*, Ann. Math. Logic **17** (1979), 1–28.
> - [Te26] K. Tent, *From the Cherlin–Zilber conjecture via sharply 2-transitive groups to the
>   Burnside problem*, 2026. [arXiv:2606.18207](https://arxiv.org/abs/2606.18207).
> - [KR26] U. Karhumäki and N. Ramsey, *The Borovik–Cherlin conjecture holds in ACF*, 2026.
>   [arXiv:2609.02198](https://arxiv.org/abs/2609.02198).

*Quoted from [FormalConjectures/Paper/CherlinZilberConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/CherlinZilberConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements and 1 API statement, counted here but not shown.

## `CherlinZilberConjecture.cherlin_zilber_conjecture`

Open: stated without proof.

> The Cherlin–Zilber conjecture. Every infinite simple group of finite Morley rank is isomorphic to
> a simple algebraic subgroup of `GL_n(K)` for some algebraically closed field `K`.

```lean
theorem cherlin_zilber_conjecture (G : Type) [Group G] [Infinite G] [IsSimpleGroup G]
    (h : HasFiniteMorleyRank G) :
    ∃ (K : Type) (_ : Field K) (_ : IsAlgClosed K) (n : ℕ)
      (H : Subgroup (GL (Fin n) K)),
      IsSimpleAlgebraicGroup H ∧ Nonempty (G ≃* H)
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Paper/CherlinZilberConjecture.lean, line 231](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/CherlinZilberConjecture.lean#L231).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/CherlinZilberConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/CherlinZilberConjecture.lean)
- [arXiv:2606.18207](https://arxiv.org/abs/2606.18207)
