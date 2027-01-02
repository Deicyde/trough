---
catalog: module
lean: Turing.MultiTapeTM.RepeatUntilBlank.blankTest, Turing.MultiTapeTM.repeatUntilBlank, Turing.MultiTapeTM.transformsTapes_repeatUntilBlank
statement: formalized
proof: formalized
---

# Repeating a machine until a tape goes blank

`Cslib.Computability.Machines.Turing.MultiTape.Plumbing.RepeatUntilBlank`, in [Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RepeatUntilBlank.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RepeatUntilBlank.lean), by Christian Reitwiessner, Aviv Bar Natan.

> `repeatUntilBlank i tm` runs `tm` repeatedly. After each round it reads the cell under the head of
> work tape `i` and halts if that cell is blank. Each round of a `Turing.MultiTapeTM.TransformsTapes`
> specification ends with every head on the first cell of its word, so the loop halts exactly when
> the word on tape `i` is empty. The body always runs at least once.
>
> ## Main results
>
> * `Turing.MultiTapeTM.transformsTapes_repeatUntilBlank`: a loop invariant preserved by every round
>   gives a specification of `repeatUntilBlank i tm`, with time bound `(rounds + 1) * (t + 1)` and
>   the heads within the same cells as in every round.

`Turing.MultiTapeTM.RepeatUntilBlank.blankTest` (definition, [line 32](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RepeatUntilBlank.lean#L32))

> The test of tape `i`: it halts if the cell under the head of tape `i` is blank and otherwise
> stays in its only state, moving no head.

```lean
public def RepeatUntilBlank.blankTest (i : Fin k) : MultiTapeTM k Symbol Unit
```

`Turing.MultiTapeTM.repeatUntilBlank` (abbreviation, [line 39](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RepeatUntilBlank.lean#L39))

> `tm` combined with the test of tape `i`: halting of `tm` goes to the test, which halts the loop
> if the cell under the head of tape `i` is blank and otherwise restarts `tm`.

```lean
public noncomputable abbrev repeatUntilBlank (i : Fin k) (tm : MultiTapeTM k Symbol State) :
    MultiTapeTM k Symbol (State ⊕ Unit)
```

`Turing.MultiTapeTM.transformsTapes_repeatUntilBlank` (theorem, [line 85](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RepeatUntilBlank.lean#L85))

> Let `P n` be a loop invariant after `n` rounds, on the words on the tapes and the word emitted
> so far. If each round `n < rounds` takes `P n` to `P (n + 1)` and leaves tape `i` non-empty, and
> the round after that takes `P rounds` to `R` and empties tape `i`, then `repeatUntilBlank i tm`
> takes `P 0` to `R`.
>
> Each of the `rounds + 1` rounds takes at most `t + 1` steps. Every round keeps the heads within
> `cells`, so the whole loop does.

```lean
public theorem transformsTapes_repeatUntilBlank (i : Fin k) {tm : MultiTapeTM k Symbol State}
    {P : ℕ → (input : List Symbol) → (Fin k → List Symbol) → List Symbol → Prop}
    {R : (input : List Symbol) → (Fin k → List Symbol) → List Symbol → Prop} {rounds t : ℕ}
    {cells : Fin k → Finset ℤ}
    (hround : ∀ n < rounds, ∀ emitted, TransformsTapes tm (fun input ws => P n input ws emitted)
      (fun input _ ws' e => P (n + 1) input ws' (emitted ++ e) ∧ ws' i ≠ []) t cells)
    (hstop : ∀ emitted, TransformsTapes tm (fun input ws => P rounds input ws emitted)
      (fun input _ ws' e => R input ws' (emitted ++ e) ∧ ws' i = []) t cells) :
    TransformsTapes (repeatUntilBlank i tm) (fun input ws => P 0 input ws [])
      (fun input _ ws' emitted => R input ws' emitted)
      ((rounds + 1) * (t + 1)) cells
```

## Depends on

- [Machines as transformers of tape words](transformstapes.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RepeatUntilBlank.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RepeatUntilBlank.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Plumbing.RepeatUntilBlank.json)
