---
declaration: theorem
origin: cited
lean: SmaleSix.smale_6, SmaleSix.relativeEquilibria_two_finite
statement: formalized
---

# Smale's sixth problem: finiteness of planar relative equilibria

> * Stephen Smale, [Mathematical Problems for the Next Century, Problem 6](https://doi.org/10.1007/BF03025291).
> * Marshall Hampton and Richard Moeckel, [Finiteness of relative equilibria of the four-body problem](https://doi.org/10.1007/s00222-005-0461-0).
>
> The planar position space is identified with the complex numbers. The center of mass and
> the scale are fixed before quotienting by rotations. The general finiteness question is a
> proposition below; the two-body case is proved separately.

*Quoted from [FormalConjectures/Paper/Smale06.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/Smale06.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 textbook result. It also has 2 API statements, counted here but not shown.

## `SmaleSix.smale_6`

Open: stated without proof.

> Smale's sixth problem asks whether there are finitely many normalized planar relative
> equilibria up to rotation for each fixed list of positive masses.

```lean
theorem smale_6 : planarRelativeEquilibriaFinite
```

Category `research open`; AMS [70 Mechanics of particles and systems](../../by-subject/part-02/70-mechanics-of-particles-and-systems/README.md). Declared in [FormalConjectures/Paper/Smale06.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/Smale06.lean#L81).

## `SmaleSix.relativeEquilibria_two_finite`

Textbook result, proved here.

> There are finitely many two-body normalized relative equilibria modulo rotations.

```lean
theorem relativeEquilibria_two_finite (m : Fin 2 → ℝ) (hm : ∀ i, 0 < m i) :
    Finite (Quotient (rotationSetoid m))
```

Category `textbook`; AMS [70 Mechanics of particles and systems](../../by-subject/part-02/70-mechanics-of-particles-and-systems/README.md). Declared in [FormalConjectures/Paper/Smale06.lean, line 127](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/Smale06.lean#L127).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/Smale06.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/Smale06.lean)
