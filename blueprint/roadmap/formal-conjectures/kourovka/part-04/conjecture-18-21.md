---
declaration: theorem
origin: cited
lean: Kourovka.«18.21».kourovka_18_21
statement: formalized
---

# Conjecture 18.21

> by G. M. Bergman
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 18.21.

*Quoted from [FormalConjectures/Kourovka/18_21.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_21.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«18.21».kourovka_18_21`

Open: stated without proof.

> (B. H. Neumann and H. Neumann). Fix an integer $d\geqslant 2$. If $\mathfrak{V}$ is a variety of
> groups such that all $d$-generated groups in $\mathfrak{V}$ are finite, must $\mathfrak{V}$ be
> locally finite?
>
> The variety $\mathfrak V$ is given by a set $W$ of laws. A variety is locally finite if all its
> finitely generated groups are finite.

```lean
theorem kourovka_18_21 :
    ∀ (d : ℕ) (W : Set (FreeGroup ℕ)), 2 ≤ d →
      (∀ (G : Type) (_ : Group G), Group.SatisfiesLaws W G →
        (∃ f : Fin d → G, Subgroup.closure (Set.range f) = ⊤) → Finite G) →
      ∀ (G : Type) (_ : Group G), Group.SatisfiesLaws W G → Group.FG G → Finite G
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/18_21.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_21.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/18_21.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_21.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
