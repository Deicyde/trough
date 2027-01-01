---
declaration: theorem
origin: cited
lean: Kourovka.«18.80».kourovka_18_80
statement: formalized
---

# Conjecture 18.80

> by D. S. Passman
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 18.80.

*Quoted from [FormalConjectures/Kourovka/18_80.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_80.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«18.80».kourovka_18_80`

Open: stated without proof.

> (I. Kaplansky). For $G\neq 1$, show that the augmentation ideal of the group algebra $K[G]$ is equal
> to the Jacobson radical of the ring if and only if ${\rm char}\,K=p>0$ and $G$ is a locally finite
> $p$-group.
>
> The augmentation ideal is the kernel of the $K$-algebra homomorphism $K[G]\to K$ that maps every
> element of $G$ to $1$.

```lean
theorem kourovka_18_80 :
    ∀ (K : Type) (_ : Field K) (G : Type) (_ : Group G), Nontrivial G →
      (RingHom.ker (MonoidAlgebra.lift K K G 1) = Ring.jacobson (MonoidAlgebra K G) ↔
        ∃ p : ℕ, p.Prime ∧ CharP K p ∧ IsPGroup p G ∧ ∀ H : Subgroup G, H.FG → Finite H)
```

Category `research open`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/18_80.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_80.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/18_80.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/18_80.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
