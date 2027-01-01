---
declaration: theorem
origin: cited
lean: EquationalTheories_677_255.Equation255_not_implies_Equation677, EquationalTheories_677_255.Equation677_not_implies_Equation255, EquationalTheories_677_255.Finite.Equation255_not_implies_Equation677, EquationalTheories_677_255.Finite.Equation677_implies_Equation255
statement: formalized
---

# Equational Theories

> *Reference:* [Equational Theories project site](https://teorth.github.io/equational_theories/implications/?677&finite)

*Quoted from [FormalConjectures/Other/EquationalTheories_677_255.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/EquationalTheories_677_255.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 1 open and 3 solved.

## `EquationalTheories_677_255.Equation255_not_implies_Equation677`

Proved here.

> Equation 255 does not imply Equation 677.

```lean
theorem Equation255_not_implies_Equation677 :
    ∃ (G : Type) (_ : Magma G), Equation255 G ∧ ¬ Equation677 G
```

Category `research solved`; AMS [08 General algebraic systems](../../by-subject/part-01/08-general-algebraic-systems/README.md). Declared in [FormalConjectures/Other/EquationalTheories_677_255.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/EquationalTheories_677_255.lean#L41).

## `EquationalTheories_677_255.Equation677_not_implies_Equation255`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000041](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000041).

> Equation 677 does not imply Equation 255.

```lean
theorem Equation677_not_implies_Equation255 :
    ∃ (G : Type) (_ : Magma G), Equation677 G ∧ ¬ Equation255 G
```

Category `research solved`; AMS [08 General algebraic systems](../../by-subject/part-01/08-general-algebraic-systems/README.md). Declared in [FormalConjectures/Other/EquationalTheories_677_255.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/EquationalTheories_677_255.lean#L49).

## `EquationalTheories_677_255.Finite.Equation255_not_implies_Equation677`

Proved here.

> Note that this is a stronger form of `Equation255_not_implies_Equation677`.

```lean
theorem Finite.Equation255_not_implies_Equation677 :
    ∃ (G : Type) (_ : Magma G), Finite G ∧ Equation255 G ∧ ¬ Equation677 G
```

Category `research solved`; AMS [08 General algebraic systems](../../by-subject/part-01/08-general-algebraic-systems/README.md). Declared in [FormalConjectures/Other/EquationalTheories_677_255.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/EquationalTheories_677_255.lean#L55).

## `EquationalTheories_677_255.Finite.Equation677_implies_Equation255`

Open: stated without proof.

> **Equational Theories, Problem 8.1.** Does Equation 677 imply Equation 255 in every finite
> magma?
>
> For the finite case, see the
> [order-377 construction](https://github.com/teorth/equational_theories/issues/1538)
> and the [order-197 verification](https://github.com/teorth/equational_theories/pull/1544)
> in the Equational Theories project. The Palomar entry for
> `Equation677_not_implies_Equation255` concerns unrestricted magmas.
>
> Discussion thread:
> https://leanprover.zulipchat.com/#narrow/channel/458659-Equational/topic/FINITE.3A.20677.20-.3E.20255

```lean
theorem Finite.Equation677_implies_Equation255 :
    ∀ (G : Type) (_ : Magma G), Finite G → Equation677 G → Equation255 G
```

Category `research open`; AMS [08 General algebraic systems](../../by-subject/part-01/08-general-algebraic-systems/README.md). Declared in [FormalConjectures/Other/EquationalTheories_677_255.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/EquationalTheories_677_255.lean#L72).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/EquationalTheories_677_255.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/EquationalTheories_677_255.lean)
- [Equational Theories project site](https://teorth.github.io/equational_theories/implications/?677&finite)
