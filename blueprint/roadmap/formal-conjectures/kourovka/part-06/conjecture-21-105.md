---
declaration: theorem
origin: cited
lean: Kourovka.«21.105».kourovka_21_105
statement: formalized
---

# Conjecture 21.105

> by M. Petschick
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 21.105.

*Quoted from [FormalConjectures/Kourovka/21_105.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/21_105.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«21.105».kourovka_21_105`

Open: stated without proof.

> (D. Segal). A group word $w$ is said to be concise in a class $\mathfrak{C}$ of groups if for every
> group $G$ in $\mathfrak{C}$ such that the set $G_{w}$ of word values of $w$ in $G$ is finite, the
> verbal subgroup $w(G)=\langle G_{w}\rangle$ is also finite. Is every word concise in the class of
> residually finite groups? See (D. Segal, Words. Notes on verbal width in groups, Cambridge Univ.
> Press, 2009) for a partial solution.

```lean
theorem kourovka_21_105 :
    ∀ (w : FreeGroup ℕ) (G : Type) (_ : Group G), Group.ResiduallyFinite G →
      (Group.wordValues w G).Finite → Finite (Group.verbalSubgroup {w} G)
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/21_105.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/21_105.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/21_105.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/21_105.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
