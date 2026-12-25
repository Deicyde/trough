---
declaration: theorem
origin: cited
lean: Kourovka.«2.80».kourovka_2_80
statement: formalized
---

# Conjecture 2.80

> by S. N. Chernikov
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 2.80.

*Quoted from [FormalConjectures/Kourovka/2_80.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/2_80.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«2.80».kourovka_2_80`

Open: stated without proof.

> Does every non-trivial group satisfying the normalizer condition contain a non-trivial abelian
> normal subgroup?
>
> A group satisfies the normalizer condition if every proper subgroup is properly contained in its
> normalizer.

```lean
theorem kourovka_2_80 :
    ∀ (G : Type) (_ : Group G), Nontrivial G → NormalizerCondition G →
      ∃ N : Subgroup G, N.Normal ∧ N ≠ ⊥ ∧ IsMulCommutative N
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/2_80.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/2_80.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/2_80.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/2_80.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
