---
catalog: module
lean: Turing.MultiTapeTM.RewindWorkState, Turing.MultiTapeTM.rewindWork, Turing.MultiTapeTM.transformsWithinCells_rewindWork
statement: formalized
proof: formalized
---

# A machine that rewinds a work-tape head

`Cslib.Computability.Machines.Turing.MultiTape.Plumbing.RewindWork`, in [Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RewindWork.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RewindWork.lean), by Christian Reitwiessner, Samuel Schlesinger, Aviv Bar Natan.

> A machine that moves the head of its work tape to the left end of its contents and halts. It
> optionally writes a certain symbol to or clears the cells it moves over while traveling to the
> left. The input tape is not modified. This machine can be run between two phases of a computation
> to re-normalise a work-tape head without disturbing anything else.
>
> In its initial state `start` the machine takes one unconditional step left, into state `scan`. In
> state `scan` it walks left over symbols, writing `write` to every cell it leaves; on the first
> blank it moves the head right and halts. By default `write` is `none` and the machine writes
> nothing; with `write := some none` it erases the part of the word it walks over.
>
> This is a one-tape machine; to rewind tape `i` of a `k`-tape machine, place it there with
> `Turing.MultiTapeTM.tapeEmb` and transport its run with
> `Turing.MultiTapeTM.TransformsWithinCells.extendTapes`. The input head, the output and every other
> tape are then untouched by construction.
>
> ## Main results
>
> * `Turing.MultiTapeTM.rewindWork`: the one-tape machine that rewinds its head to the start of its
>   word.
> * `Turing.MultiTapeTM.transformsWithinCells_rewindWork`: the run of `rewindWork` from the initial
>   state, with the head staying within `[-1, p]`.

`Turing.MultiTapeTM.RewindWorkState` (inductive type, [line 44](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RewindWork.lean#L44))

> The control states of the work-tape-rewinding machine: `start` takes one unconditional step
> left, `scan` walks left towards the start of the word.

```lean
public inductive RewindWorkState : Type
  | start
  | scan
  deriving DecidableEq
```

`Turing.MultiTapeTM.rewindWork` (definition, [line 55](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RewindWork.lean#L55))

> The one-tape rewinding machine. In state `start` it moves its head left, unconditionally, and
> enters state `scan`. In state `scan` it writes `write` over a symbol and moves left, staying in
> `scan`; on the first blank it moves right and halts. The input head never moves and nothing is
> ever output.

```lean
public def rewindWork (Symbol : Type*) (write : Option (Option Symbol) := none) :
    MultiTapeTM 1 Symbol RewindWorkState
```

`Turing.MultiTapeTM.transformsWithinCells_rewindWork` (theorem, [line 124](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RewindWork.lean#L124))

> **The run of the one-tape machine that rewinds its head.** Started with the tape holding a word
> `w` and the head at a position `p ≤ w.length`, the machine halts after `p + 2` steps with the head
> back at position `0`, `write` applied to the cells `0, …, p - 1` and nothing else changed. The
> head stays within `[-1, p]`.

```lean
public theorem transformsWithinCells_rewindWork (write : Option (Option Symbol))
    (ip : Fin (input.length + 2)) (out : List Symbol) {w : List Symbol} {p : ℕ}
    (hp : p ≤ w.length) {t' : ℤ → Option Symbol}
    (ht' : ∀ z, t' z = if 0 ≤ z ∧ z < p then write.getD (tapeOfList w z) else tapeOfList w z) :
    (rewindWork Symbol write).TransformsWithinCells ⟨ip, fun _ => tapeOfList w, fun _ => p, out⟩
      ⟨ip, fun _ => t', fun _ => 0, out⟩ (p + 2) fun _ => Finset.Icc (-1) (p : ℤ)
```

## Depends on

- [Tapes holding words](wordscfg.md)
- [Transforming tapes within given cells](../space/transformswithincells.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RewindWork.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RewindWork.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Plumbing.RewindWork.json)
