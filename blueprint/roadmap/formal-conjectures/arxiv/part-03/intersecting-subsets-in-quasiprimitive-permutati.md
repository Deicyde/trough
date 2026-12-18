---
declaration: theorem
origin: cited
lean: Arxiv.«2403.17783».quasiprimitive_intersecting_bound
statement: formalized
---

# Intersecting subsets in quasiprimitive permutation groups

> Let `G ≤ Sym(Ω)` be a finite transitive permutation group. A subset `S ⊆ G` is *intersecting* if
> `x y⁻¹` fixes a point of `Ω` for all `x, y ∈ S`. Point stabilizers and their cosets are
> intersecting, and by a result of Meagher, Spiga and Tiep every intersecting set of a 2-transitive
> group has size at most `|G_ω|`. For quasiprimitive groups the size of an intersecting set can be
> arbitrarily larger than `|G_ω|`. The authors conjecture that it is at most `O(|G_ω| |Ω|^{1/2})`,
> and prove the bound with constant `√2 / 2` for the quasiprimitive actions of the Suzuki groups.
>
> *Reference:* [Intersecting subsets in finite permutation groups](https://arxiv.org/abs/2403.17783)
>
> **Intersecting subsets in finite permutation groups**
> by *CaiHeng Li, Venkata Raghu Tej Pantangi, Shujiao Song, Yilin Xie*

*Quoted from [FormalConjectures/Arxiv/2403.17783/QuasiprimitiveIntersecting.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2403.17783/QuasiprimitiveIntersecting.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2403.17783».quasiprimitive_intersecting_bound`

Open: stated without proof.

> **Conjecture of Li, Pantangi, Song and Xie**: there is an absolute constant `C` such that for
> every quasiprimitive permutation group `G ≤ Sym(Ω)`, every intersecting subset `S` of `G` has size
> at most `C |G_ω| |Ω|^{1/2}`.

```lean
theorem quasiprimitive_intersecting_bound :
    ∃ C : ℝ, 0 < C ∧ ∀ (Ω : Type) [Finite Ω] [Nonempty Ω] (G : Subgroup (Equiv.Perm Ω)),
      IsQuasiprimitive Ω G → ∀ S : Set G, IsIntersecting Ω G S → ∀ ω : Ω,
        (S.ncard : ℝ) ≤ C * Nat.card (MulAction.stabilizer G ω) * Real.sqrt (Nat.card Ω)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Arxiv/2403.17783/QuasiprimitiveIntersecting.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2403.17783/QuasiprimitiveIntersecting.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2403.17783/QuasiprimitiveIntersecting.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2403.17783/QuasiprimitiveIntersecting.lean)
- [Intersecting subsets in finite permutation groups](https://arxiv.org/abs/2403.17783)
