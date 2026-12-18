---
declaration: theorem
origin: cited
lean: Kourovka.«15.29».kourovka_15_29
statement: formalized
---

# Conjecture 15.29

> by Ya. G. Berkovich
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 15.29.

*Quoted from [FormalConjectures/Kourovka/15_29.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/15_29.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«15.29».kourovka_15_29`

Open: stated without proof.

> (A. Mann). The dihedral group of order $8$ is isomorphic to its own automorphism group. Are
> there other non-trivial finite $p$-groups with this property?
>
> Here $p$ is any prime. The dihedral group of order $8$ is `DihedralGroup 4`. The trivial group is
> isomorphic to its automorphism group, so the problem excludes it.

```lean
theorem kourovka_15_29 :
    ∃ (G : Type) (_ : Group G) (p : ℕ), Finite G ∧ p.Prime ∧ IsPGroup p G ∧ Nontrivial G ∧
      Nonempty (G ≃* MulAut G) ∧ IsEmpty (G ≃* DihedralGroup 4)
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/15_29.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/15_29.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/15_29.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/15_29.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
