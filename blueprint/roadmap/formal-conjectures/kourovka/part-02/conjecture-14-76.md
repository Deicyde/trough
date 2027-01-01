---
declaration: theorem
origin: cited
lean: Kourovka.«14.76».kourovka_14_76
statement: formalized
---

# Conjecture 14.76

> by L. Pyber
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 14.76.

*Quoted from [FormalConjectures/Kourovka/14_76.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/14_76.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«14.76».kourovka_14_76`

Open: stated without proof.

> Does there exist an absolute constant $c$ such that any finite $p$-group $P$ has an abelian
> section $A$ satisfying $|A|^{c}>|P|$?
>
> By a result of A. Yu. Olshanskii (Math. Notes, 23 (1978), 183–185) we cannot require $A$ to be a
> subgroup. By a result of J. G. Thompson (J. Algebra, 13 (1969), 149–151) the existence of such a
> section $A$ would imply the existence of a class $2$ subgroup $H$ of $P$ with $|H|^{c}>|P|$.
>
> An abelian section is $H/N$ with $N\le H\le P$ and $[H,H]\le N$; its order is the index of $N$ in
> $H$. The trivial group has no section with $|A|^c>1$, so $P$ is non-trivial. A real constant $c$
> can be replaced by a natural number.

```lean
theorem kourovka_14_76 :
    ∃ c : ℕ, ∀ (p : ℕ), p.Prime → ∀ (P : Type) (_ : Group P), Finite P → IsPGroup p P →
      1 < Nat.card P → ∃ H N : Subgroup P, N ≤ H ∧
        (∀ x ∈ H, ∀ y ∈ H, x * y * x⁻¹ * y⁻¹ ∈ N) ∧ Nat.card P < N.relIndex H ^ c
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/14_76.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/14_76.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/14_76.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/14_76.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
