---
declaration: theorem
origin: cited
lean: Kourovka.«16.80».kourovka_16_80
statement: formalized
---

# Problem 16.80

> by N. S. Romanovskii
>
> *References:*
> - [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 16.80.

*Quoted from [FormalConjectures/Kourovka/16_80.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/16_80.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Kourovka.«16.80».kourovka_16_80`

Open: stated without proof.

> Suppose that a group $G$ is obtained from the free product of torsion-free groups
> $A_1, \ldots, A_n$ by imposing $m$ additional relations, where $m < n$. Is it true that the free
> product of some $n - m$ of the $A_i$ embeds into $G$?
>
> The Kourovka Notebook leaves the embedding map unspecified. This formalization uses the
> arbitrary-embedding reading: it asks whether there exists any injective homomorphism from the free
> product of the selected torsion-free groups into $G$, without requiring that this homomorphism be
> induced by the quotient map.

```lean
theorem kourovka_16_80 :
    ∀ (n m : ℕ) (A : Fin n → Type) (_ : ∀ i, Group (A i)),
      m < n → (∀ i, IsMulTorsionFree (A i)) →
      ∀ r : Fin m → Monoid.CoprodI A,
        ∃ S : Finset (Fin n), S.card = n - m ∧
          ∃ f : Monoid.CoprodI (fun i : S => A i) →* QuotientByRelations A r,
            Function.Injective f
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/16_80.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/16_80.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/16_80.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/16_80.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
