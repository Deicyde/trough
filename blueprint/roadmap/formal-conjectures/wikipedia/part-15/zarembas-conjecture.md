---
declaration: theorem
origin: cited
lean: ZarembaConjecture.zaremba_conjecture, ZarembaConjecture.zaremba_conjecture.variants.exact, ZarembaConjecture.hensley_conjecture
statement: formalized
---

# Zaremba's conjecture

> *Reference:* [Wikipedia](https://en.wikipedia.org/wiki/Zaremba%27s_conjecture)

*Quoted from [FormalConjectures/Wikipedia/ZarembaConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/ZarembaConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 open.

## `ZarembaConjecture.zaremba_conjecture`

Open: stated without proof.

> Zaremba's conjecture states that there is a constant `A` such that for every
> `d ≥ 2`, some `0 < a < d` coprime to `d` gives a continued fraction for `a / d`
> with all partial quotients at most `A`.
> [Zhang](https://arxiv.org/abs/2605.02518) claimed a proof based on work of
> [Shkredov](https://arxiv.org/abs/2603.14116). Questions about the proof remain unresolved.

```lean
theorem zaremba_conjecture : maxMinMaxPartialQuotient < ⊤
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/ZarembaConjecture.lean, line 91](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/ZarembaConjecture.lean#L91).

## `ZarembaConjecture.zaremba_conjecture.variants.exact`

Open: stated without proof.

> The exact form of Zaremba's conjecture states that `5` is the smallest uniform bound
> on the partial quotients. The denominator `6` requires this bound.

```lean
theorem zaremba_conjecture.variants.exact : maxMinMaxPartialQuotient = 5
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/ZarembaConjecture.lean, line 99](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/ZarembaConjecture.lean#L99).

## `ZarembaConjecture.hensley_conjecture`

Open: stated without proof.

> Hensley's conjecture states that for every sufficiently large denominator `d`,
> the smallest possible maximum partial quotient is exactly `2`. It suffices to find
> `0 < a < d` coprime to `d` with all partial quotients at most `2`, since the last
> quotient in the canonical continued fraction of `a / d` is always at least `2`.

```lean
theorem hensley_conjecture : ∃ D : ℕ, (⨆ d ≥ D, minMaxPartialQuotient d) = 2
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/ZarembaConjecture.lean, line 109](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/ZarembaConjecture.lean#L109).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/ZarembaConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/ZarembaConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Zaremba%27s_conjecture)
