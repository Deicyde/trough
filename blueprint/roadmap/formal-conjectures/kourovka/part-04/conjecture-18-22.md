---
declaration: theorem
origin: cited
lean: Kourovka.«18.22».kourovka_18_22
statement: formalized
---

# Conjecture 18.22

> by G. M. Bergman
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 18.22.

*Quoted from [FormalConjectures/Kourovka/18_22.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_22.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«18.22».kourovka_18_22`

Open: stated without proof.

> (H. Neumann). Is the Kostrikin variety of all locally finite groups of given prime exponent $p$
> determined by finitely many identities?
>
> A group is locally finite if all its finitely generated subgroups are finite. The variety is given
> by the set of all laws that hold in every locally finite group satisfying $x^p=1$. By Kostrikin's
> theorem the groups satisfying these laws are exactly the locally finite groups satisfying $x^p=1$.

```lean
theorem kourovka_18_22 :
    ∀ p : ℕ, p.Prime →
      Group.FinitelyBased {w | ∀ (G : Type) (_ : Group G), (∀ K : Subgroup G, K.FG → Finite K) →
        (∀ g : G, g ^ p = 1) → Group.IsLaw w G}
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/18_22.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_22.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/18_22.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_22.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
