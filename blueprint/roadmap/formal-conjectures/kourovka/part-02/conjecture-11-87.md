---
declaration: theorem
origin: cited
lean: Kourovka.«11.87».kourovka_11_87
statement: formalized
---

# Conjecture 11.87

> by V. A. Roman'kov
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 11.87.

*Quoted from [FormalConjectures/Kourovka/11_87.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/11_87.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«11.87».kourovka_11_87`

Open: stated without proof.

> (Well-known problem). Is the automorphism group of a free metabelian group of rank $n\geqslant 4$
> finitely presented?
>
> The free metabelian group of rank $n$ is $F_n/F_n''$, the quotient of the free group $F_n$ by the
> second term of its derived series.

```lean
theorem kourovka_11_87 :
    ∀ n : ℕ, 4 ≤ n →
      Group.IsFinitelyPresented
        (MulAut (FreeGroup (Fin n) ⧸ Subgroup.derivedSeries (FreeGroup (Fin n)) 2))
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/11_87.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/11_87.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/11_87.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/11_87.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
