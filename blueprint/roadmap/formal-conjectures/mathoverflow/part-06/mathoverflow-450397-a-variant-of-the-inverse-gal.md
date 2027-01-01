---
declaration: theorem
origin: cited
lean: Mathoverflow450397.mathoverflow_450397
statement: formalized
---

# Mathoverflow 450397: A variant of the inverse Galois problem for unramified extensions

> For a number field $F$, let $G_{F,\emptyset}$ be the Galois group of the maximal extension of
> $F$ unramified at every finite and infinite place. The question asks whether every finite group
> $G$ occurs as $G_{F,\emptyset}$ for some number field $F$. This is the analogue, for arbitrary
> finite groups, of Ozaki's theorem that every finite $p$-group occurs as the Galois group of the
> maximal unramified $p$-extension of some number field.
>
> *References:*
> - [mathoverflow/450397](https://mathoverflow.net/questions/450397).
> - Asked by [*stupid boy*](https://mathoverflow.net/users/492970/stupid-boy).

*Quoted from [FormalConjectures/Mathoverflow/450397.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/450397.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow450397.mathoverflow_450397`

Open: stated without proof.

> For every finite group $G$, is there a number field $F$ such that the Galois group of the
> maximal everywhere unramified extension of $F$ is isomorphic to $G$?

```lean
theorem mathoverflow_450397 :
    ∀ (G : Type) [Group G] [Finite G],
      ∃ (F : Type) (_ : Field F) (_ : NumberField F),
        Nonempty ((maximalUnramified F ≃ₐ[F] maximalUnramified F) ≃* G)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Mathoverflow/450397.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/450397.lean#L58).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/450397.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/450397.lean)
- [mathoverflow/450397](https://mathoverflow.net/questions/450397)
