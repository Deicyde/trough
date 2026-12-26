---
catalog: module
lean: Turing.MultiTapeTM.ComputesFunInTimeAndSpace.of_realizes, Turing.MultiTapeTM.ComputableInTimeAndSpace.of_realizes, Turing.MultiTapeTM.ComputesFunInTimeAndSpace.congr_out, Turing.MultiTapeTM.ComputableInTimeAndSpace.congr_out
statement: formalized
proof: formalized
---

# Machines on encoded values

`Cslib.Computability.Machines.Turing.MultiTape.Encodings.Basic`, in [Cslib/Computability/Machines/Turing/MultiTape/Encodings/Basic.lean](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Basic.lean), by Christian Reitwiessner.

> Machines see only code words, and the machines for the default encodings of `Cslib.Encoding`
> usually do not depend on the encodings of the components of a value. The complexity of a function
> on encoded values is therefore obtained in two steps: a machine computes a function on Boolean
> words, and this function realizes the function on values in the sense of `Cslib.Encoding.Realizes`.
>
> ## Main results
>
> * `Turing.MultiTapeTM.ComputesFunInTimeAndSpace.of_realizes`: a machine that computes a function
>   on Boolean words computes every function realized by it, within the same bounds.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.of_realizes`: a function realized by a computable
>   function on Boolean words is computable within the same bounds.
> * `Turing.MultiTapeTM.ComputesFunInTimeAndSpace.congr_out`,
>   `Turing.MultiTapeTM.ComputableInTimeAndSpace.congr_out`: the output type and encoding of a
>   computable function can be replaced by ones that yield the same code words.

`Turing.MultiTapeTM.ComputesFunInTimeAndSpace.of_realizes` (theorem, [line 43](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Basic.lean#L43))

> A machine that computes a function `g` on Boolean words computes every function on encoded
> values that `g` realizes, within the bounds of `g` taken at the code word of the input.

```lean
theorem ComputesFunInTimeAndSpace.of_realizes {k : ℕ} {State : Type*}
    {tm : MultiTapeTM k Bool State} (hg : tm.ComputesFunInTimeAndSpace encBits encBits g t s)
    (h : Realizes g f encIn encOut) :
    tm.ComputesFunInTimeAndSpace encIn encOut f (fun a => t (encIn a)) (fun a => s (encIn a))
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.of_realizes` (theorem, [line 51](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Basic.lean#L51))

> A function on encoded values that is realized by a computable function `g` on Boolean words is
> computable within the bounds of `g`, taken at the code word of the input.

```lean
theorem ComputableInTimeAndSpace.of_realizes (hg : ComputableInTimeAndSpace g encBits encBits t s)
    (h : Realizes g f encIn encOut) :
    ComputableInTimeAndSpace f encIn encOut (fun a => t (encIn a)) (fun a => s (encIn a))
```

`Turing.MultiTapeTM.ComputesFunInTimeAndSpace.congr_out` (theorem, [line 59](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Basic.lean#L59))

> A machine that computes `f` computes every `f'` whose values have the same code words,
> possibly with another output type and encoding, within the same bounds.

```lean
theorem ComputesFunInTimeAndSpace.congr_out {k : ℕ} {Symbol State : Type*}
    {tm : MultiTapeTM k Symbol State} {encIn : α ↪ List Symbol} {encOut : β ↪ List Symbol}
    {encOut' : γ ↪ List Symbol} {f : α → β} {f' : α → γ} {t s : α → ℕ}
    (h : tm.ComputesFunInTimeAndSpace encIn encOut f t s)
    (henc : ∀ a, encOut' (f' a) = encOut (f a)) :
    tm.ComputesFunInTimeAndSpace encIn encOut' f' t s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.congr_out` (theorem, [line 69](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Basic.lean#L69))

> If `f` is computable, then so is every `f'` whose values have the same code words, possibly
> with another output type and encoding, within the same bounds.

```lean
theorem ComputableInTimeAndSpace.congr_out {f : α → β} {f' : α → γ} {encOut' : γ ↪ List Bool}
    {t s : α → ℕ} (h : ComputableInTimeAndSpace f encIn encOut t s)
    (henc : ∀ a, encOut' (f' a) = encOut (f a)) :
    ComputableInTimeAndSpace f' encIn encOut' t s
```

## Depends on

- [Default encodings](../../../../encoding/basic.md)
- [Deterministic Multi-Tape Turing Machines](../deterministic.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Encodings/Basic.lean at 2fd7d778](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Basic.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Encodings.Basic.json)
