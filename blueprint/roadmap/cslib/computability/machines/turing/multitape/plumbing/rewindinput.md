---
catalog: module
lean: Turing.MultiTapeTM.RewindState, Turing.MultiTapeTM.rewindInputTransition, Turing.MultiTapeTM.rewindInput, Turing.MultiTapeTM.transformsWithinCells_rewindInput
statement: formalized
proof: formalized
---

# A machine that rewinds the input head

`Cslib.Computability.Machines.Turing.MultiTape.Plumbing.RewindInput`, in [Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RewindInput.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RewindInput.lean), by Christian Reitwiessner, Aviv Bar Natan.

> A two-state machine that, when started in its initial state at any input-head position, returns the
> head to position 1 (the first input symbol when the input is nonempty, otherwise the right boundary)
> and halts there. It has no work tapes at all and never outputs, so running it in between two phases
> of a computation re-normalizes the input head without disturbing anything else: place it inside a
> machine with `k` work tapes with `Turing.MultiTapeTM.noTapes`, where it leaves every work tape and
> work head where it was (`Turing.MultiTapeTM.transformsWithinCells_rewindInput`).
>
> In its initial state `start` the machine moves the input head one cell left and enters state `walk`.
> The input head is clamped at the left boundary, so this has no effect if the head already is at
> position `0`, and it moves a head at the right boundary `input.length + 1` back onto the input.
> In state `walk` the machine moves left over symbols. Since the input tape holds a list of
> (non-blank) symbols, the first blank to the left of the head is the cell at position `0`; the
> halting transition moves right, onto position `1`.
>
> From position `p` the run halts after `p + 1` steps, or after `2` steps if `p = 0`.
>
> ## Main definitions
>
> * `Turing.MultiTapeTM.rewindInputTransition`: the explicit transition function of the rewinder.
> * `Turing.MultiTapeTM.rewindInput`: the machine that rewinds the input head.
>
> ## Main results
>
> * `Turing.MultiTapeTM.transformsWithinCells_rewindInput`: the run of `rewindInput` inside a machine
>   with `k` work tapes, started on any tapes.

`Turing.MultiTapeTM.RewindState` (inductive type, [line 47](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RewindInput.lean#L47))

> The control states of the rewinding machine: `start` takes one unconditional step left,
> `walk` moves left towards the left boundary of the input.

```lean
public inductive RewindState : Type
  | start
  | walk
  deriving DecidableEq
```

`Turing.MultiTapeTM.rewindInputTransition` (definition, [line 60](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RewindInput.lean#L60))

> The executable transition function for rewinding the input head with no work tapes.

```lean
public def rewindInputTransition (q : RewindState) (inp : Option Symbol)
    (_work : Fin 0 → Option Symbol) : Action 0 Symbol RewindState
```

`Turing.MultiTapeTM.rewindInput` (definition, [line 70](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RewindInput.lean#L70))

> The rewinding machine. In state `start` it moves the input head left, unconditionally, and
> enters `walk`. In state `walk` it moves left over a symbol; on the first blank it moves right and
> halts. The machine has no work tapes and nothing is output.

```lean
public def rewindInput (Symbol : Type*) : MultiTapeTM 0 Symbol RewindState
```

`Turing.MultiTapeTM.transformsWithinCells_rewindInput` (theorem, [line 113](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RewindInput.lean#L113))

> **Rewinding the input inside a machine with `k` work tapes.** Started on any tapes, the
> rewinding machine halts after `p - 1 + 2` steps, where `p` is the position of the input head. The
> input head ends at the start of the input; the work tapes, their heads and the output are
> unchanged.

```lean
public theorem transformsWithinCells_rewindInput {k : ℕ} (d : Tapes k Symbol input)
    {cells : Fin k → Finset ℤ} (hcells : ∀ i, d.workTapePos i ∈ cells i) :
    ((rewindInput Symbol).extendTapes (noTapes k)).TransformsWithinCells d
      { d with inputPos := 1 } (d.inputPos.val - 1 + 2) cells
```

## Depends on

- [Extending a machine with additional work tapes](extendtapes.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RewindInput.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/RewindInput.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Plumbing.RewindInput.json)
