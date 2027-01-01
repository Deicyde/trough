---
declaration: theorem
origin: cited
lean: Kourovka.«20.26».kourovka_20_26.parts.i, Kourovka.«20.26».kourovka_20_26.parts.ii
statement: formalized
---

# Conjecture 20.26

> by J. González-Sánchez, A. Jaikin-Zapirain
>
> *References:*
> - [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 20.26.
> - [GOR26] Y. Gan, B. Omirov, J. Ruan, *Lie algebras with only inner derivations and applications
>   to finite $p$-groups*, [arXiv:2605.04602](https://arxiv.org/abs/2605.04602) (2026).

*Quoted from [FormalConjectures/Kourovka/20_26.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_26.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Kourovka.«20.26».kourovka_20_26.parts.i`

Open: stated without proof.

> Let $\phi$ be the Euler totient function. Does there exist a constant $a>0$ such that
> $|Aut(G)|\geqslant\phi(|G|)^{a}$ for every finite group $G$?
>
> If such a constant $a$ exists, then $a\leqslant\frac{40}{41}$ (J. González-Sánchez,
> A. Jaikin-Zapirain, Forum Math. Sigma, 3, Article ID e7, 11 p., electronic only (2015)).
> Also cf. Archive 12.77.
>
> A 2026 preprint [GOR26] claims that for every prime $p\geqslant 7$ and arbitrarily small
> $\alpha>0$ there is a finite $p$-group $P$ with $|Aut(P)|\lt \phi(|P|)^{\alpha}$. This would give a
> negative answer to both parts. The authors call it a preliminary version that is still being
> revised, so the problem is kept open here.

```lean
theorem kourovka_20_26.parts.i :
    ∃ a : ℝ, 0 < a ∧ ∀ (G : Type) (_ : Group G), Finite G →
      (Nat.totient (Nat.card G) : ℝ) ^ a ≤ Nat.card (MulAut G)
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/20_26.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_26.lean#L49).

## `Kourovka.«20.26».kourovka_20_26.parts.ii`

Open: stated without proof.

> Let $\phi$ be the Euler totient function. Does there exist a constant $a>0$ such that
> $|Aut(G)|\geqslant\phi(|G|)^{a}$ for every finite nilpotent group $G$?
>
> The preprint [GOR26] claims a negative answer, see the note on part (a).

```lean
theorem kourovka_20_26.parts.ii :
    ∃ a : ℝ, 0 < a ∧ ∀ (G : Type) (_ : Group G), Finite G → Group.IsNilpotent G →
      (Nat.totient (Nat.card G) : ℝ) ^ a ≤ Nat.card (MulAut G)
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/20_26.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_26.lean#L61).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/20_26.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_26.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
