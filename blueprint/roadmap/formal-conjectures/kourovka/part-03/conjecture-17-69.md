---
declaration: theorem
origin: cited
lean: Kourovka.«17.69».kourovka_17_69
statement: formalized
---

# Conjecture 17.69

> by V. D. Mazurov
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 17.69.

*Quoted from [FormalConjectures/Kourovka/17_69.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/17_69.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«17.69».kourovka_17_69`

Open: stated without proof.

> Let $G$ be a group of prime exponent acting freely on a non-trivial abelian group. Is $G$
> cyclic?
>
> The group $G$ acts on the abelian group $A$ by automorphisms, and the action is free if no
> non-identity element of $G$ fixes a non-zero element of $A$. The hypothesis $g^p = 1$ for all
> $g$ allows the trivial group (exponent $1$), which is cyclic.

```lean
theorem kourovka_17_69 :
    ∀ (G : Type) (_ : Group G) (A : Type) (_ : AddCommGroup A) (_ : DistribMulAction G A)
      (p : ℕ), p.Prime → (∀ g : G, g ^ p = 1) → Nontrivial A →
        (∀ (g : G) (a : A), g • a = a → g = 1 ∨ a = 0) → IsCyclic G
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/17_69.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/17_69.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/17_69.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/17_69.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
