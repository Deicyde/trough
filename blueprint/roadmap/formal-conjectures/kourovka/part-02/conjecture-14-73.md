---
declaration: theorem
origin: cited
lean: Kourovka.«14.73».kourovka_14_73, Kourovka.«14.73».kourovka_14_73.variants.weiss
statement: formalized
---

# Conjecture 14.73

> by C. E. Praeger
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 14.73.

*Quoted from [FormalConjectures/Kourovka/14_73.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/14_73.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 1 test statement, counted here but not shown.

## `Kourovka.«14.73».kourovka_14_73`

Open: stated without proof.

> Conjecture: There is a function $f$ on the natural numbers such that, if $\Gamma$ is a finite,
> vertex-transitive, locally-quasiprimitive graph of valency $v$, then the number of automorphisms
> fixing a given vertex is at most $f(v)$. (By definition, a vertex-transitive graph $\Gamma$ is
> locally-quasiprimitive if the stabilizer in $Aut(\Gamma)$ of a vertex $\alpha$ is quasiprimitive in
> its action on the set of vertices adjacent to $\alpha$.)
>
> A permutation group is quasiprimitive if it is transitive and each of its non-trivial normal
> subgroups is transitive. As usual in this area, the graph is connected; for disjoint unions of
> copies of a complete graph the number of automorphisms fixing a vertex is not bounded by a function
> of the valency.

```lean
theorem kourovka_14_73 :
    ∃ f : ℕ → ℕ, ∀ (V : Type) (_ : Finite V) (Γ : SimpleGraph V), Γ.Connected →
      (∀ u v : V, ∃ φ : Γ ≃g Γ, φ u = v) →
      (∀ v, MulAction.IsQuasiPreprimitive (localGroup Γ v) (Γ.neighborSet v)) →
        ∀ v, numFixing Γ v ≤ f (Nat.card (Γ.neighborSet v))
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/14_73.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/14_73.lean#L66).

## `Kourovka.«14.73».kourovka_14_73.variants.weiss`

Open: stated without proof.

> The analogous conjecture for finite, vertex-transitive, locally-primitive graphs was made by R.
> Weiss in 1978 and is still open.

```lean
theorem kourovka_14_73.variants.weiss :
    ∃ f : ℕ → ℕ, ∀ (V : Type) (_ : Finite V) (Γ : SimpleGraph V), Γ.Connected →
      (∀ u v : V, ∃ φ : Γ ≃g Γ, φ u = v) →
      (∀ v, MulAction.IsPreprimitive (localGroup Γ v) (Γ.neighborSet v)) →
        ∀ v, numFixing Γ v ≤ f (Nat.card (Γ.neighborSet v))
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/14_73.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/14_73.lean#L78).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/14_73.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/14_73.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
