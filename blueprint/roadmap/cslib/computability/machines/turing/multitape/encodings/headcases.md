---
catalog: module
lean: Cslib.Encoding.headCases, Turing.MultiTapeTM.ComputableInTimeAndSpace.headCases, Turing.MultiTapeTM.ComputableInTimeAndSpace.headCases_add, Turing.MultiTapeTM.ComputableInTimeAndSpace.cons
statement: formalized
proof: formalized
---

# Complexity of operations on the first bit of a Boolean word

`Cslib.Computability.Machines.Turing.MultiTape.Encodings.HeadCases`, in [Cslib/Computability/Machines/Turing/MultiTape/Encodings/HeadCases.lean](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/HeadCases.lean), by Christian Reitwiessner.

> A multitape Turing machine computes `headCases e g keep` in linear time and zero work space.
> This function is useful when reading a sum tag or the least significant bit of a number.
> The construction uses a subsequential transducer that reads the first bit to decide whether to copy
> or discard the tail.
>
> ## Main definitions
>
> * `Cslib.Encoding.headCases` replaces the first bit with a word and uses that bit to decide
>   whether to copy the remaining input. It returns a supplied default on empty input.
>
> ## Main results
>
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.headCases` replaces or removes the first bit
>   of computable output and optionally discards the suffix.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.headCases_add` gives an additive time bound
>   when each branch that copies the suffix replaces the first bit with at most one bit.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.cons` prepends one bit to computable output
>   in time at most `2 * t + 1` and with the same space bound.

`Cslib.Encoding.headCases` (definition, [line 41](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/HeadCases.lean#L41))

> Return `e` on empty input. Otherwise replace the first bit `b` with `g b` and
> copy the tail if `keep b` is true.

```lean
def headCases (e : List Bool) (g : Bool → List Bool) (keep : Bool → Bool) : List Bool → List Bool
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.headCases` (theorem, [line 95](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/HeadCases.lean#L95))

> Apply `headCases e g keep` to a computable output. Replacements on the copying branches
> contribute to the time factor, and replacements on the discarding branches or on empty output
> contribute only to the additive term.

```lean
theorem ComputableInTimeAndSpace.headCases {α β γ : Type*} {f : α → β} {f' : α → γ}
    {encIn : α ↪ List Bool} {encOut : β ↪ List Bool} {encOut' : γ ↪ List Bool} {t s : α → ℕ}
    (h : ComputableInTimeAndSpace f encIn encOut t s)
    (e : List Bool) (g : Bool → List Bool) (keep : Bool → Bool) {m l : ℕ}
    (hg : ∀ b, (g b).length ≤ if keep b then max 1 m else l) (he : e.length ≤ l)
    (henc : ∀ a, headCases e g keep (encOut (f a)) = encOut' (f' a)) :
    ComputableInTimeAndSpace f' encIn encOut' (fun a => max 1 m * t a + l) s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.headCases_add` (theorem, [line 110](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/HeadCases.lean#L110))

> If the copying branches replace the first bit with at most one bit, only the final output
> adds to the time bound.

```lean
theorem ComputableInTimeAndSpace.headCases_add {α β γ : Type*} {f : α → β} {f' : α → γ}
    {encIn : α ↪ List Bool} {encOut : β ↪ List Bool} {encOut' : γ ↪ List Bool} {t s : α → ℕ}
    (h : ComputableInTimeAndSpace f encIn encOut t s)
    (e : List Bool) (g : Bool → List Bool) (keep : Bool → Bool) {l : ℕ}
    (hg : ∀ b, (g b).length ≤ if keep b then 1 else l) (he : e.length ≤ l)
    (henc : ∀ a, Cslib.Encoding.headCases e g keep (encOut (f a)) = encOut' (f' a)) :
    ComputableInTimeAndSpace f' encIn encOut' (fun a => t a + l) s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.cons` (theorem, [line 121](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/HeadCases.lean#L121))

> Prepending one bit to the output of a computable function takes time at most `2 * t + 1`
> and preserves its space bound.

```lean
theorem ComputableInTimeAndSpace.cons {α β γ : Type*} {f : α → β} {f' : α → γ}
    {encIn : α ↪ List Bool} {encOut : β ↪ List Bool} {encOut' : γ ↪ List Bool} {t s : α → ℕ}
    (h : ComputableInTimeAndSpace f encIn encOut t s) (b : Bool)
    (henc : ∀ a, encOut' (f' a) = b :: encOut (f a)) :
    ComputableInTimeAndSpace f' encIn encOut' (fun a => 2 * t a + 1) s
```

## Depends on

- [Deterministic Multi-Tape Turing Machines](../deterministic.md)

## Proof depends on

- [Transducing the output of a machine](../combinators/transduceoutput.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Encodings/HeadCases.lean at 2fd7d778](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/HeadCases.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Encodings.HeadCases.json)
