---
declaration: theorem
origin: cited
lean: Kourovka.«12.19».kourovka_12_19
statement: formalized
---

# Conjecture 12.19

> by R. I. Grigorchuk
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 12.19.

*Quoted from [FormalConjectures/Kourovka/12_19.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/12_19.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«12.19».kourovka_12_19`

Open: stated without proof.

> Is it true that, for every $n\geqslant 2$ and every two epimorphisms $\varphi$ and $\psi$ of a
> free group $F_{2n}$ of rank $2n$ onto $F_{n}\times F_{n}$, there exists an automorphism $\alpha$
> of $F_{2n}$ such that $\alpha\varphi=\psi$?
>
> Maps are written on the right in the Notebook, so $\alpha\varphi$ means "first $\alpha$, then
> $\varphi$", that is `φ.comp α`.

```lean
theorem kourovka_12_19 :
    ∀ n : ℕ, 2 ≤ n →
      ∀ φ ψ : FreeGroup (Fin (2 * n)) →* FreeGroup (Fin n) × FreeGroup (Fin n),
        Function.Surjective φ → Function.Surjective ψ →
          ∃ α : FreeGroup (Fin (2 * n)) ≃* FreeGroup (Fin (2 * n)),
            φ.comp α.toMonoidHom = ψ
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/12_19.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/12_19.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/12_19.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/12_19.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
