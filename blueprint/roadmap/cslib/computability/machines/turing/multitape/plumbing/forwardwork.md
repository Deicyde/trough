---
catalog: module
lean: Turing.MultiTapeTM.forwardWork, Turing.MultiTapeTM.transformsWithinCells_forwardWork
statement: formalized
proof: formalized
---

# A machine that moves to the end of a word

`Cslib.Computability.Machines.Turing.MultiTape.Plumbing.ForwardWork`, in [Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ForwardWork.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ForwardWork.lean), by Christian Reitwiessner, Aviv Bar Natan.

> `forwardWork Symbol` moves the head of its work tape to the right over the word it holds and halts
> on the frontier, the first blank cell just past the word. It never modifies a tape, never moves the
> input head and never outputs.
>
> On a word of length `l`, started with the head at cell `p ≤ l`, the machine takes `l - p + 1` steps
> and the head stays within the cells `p, …, l`.
>
> This is a one-tape machine; to move the head of tape `i` of a `k`-tape machine to the end of its
> word, place it there with `Turing.MultiTapeTM.tapeEmb` and transport its run with
> `Turing.MultiTapeTM.TransformsWithinCells.extendTapes`. The input head, the output and every other
> tape are then untouched by construction.
>
> ## Main results
>
> * `Turing.MultiTapeTM.forwardWork`: the one-tape machine that moves its head to the frontier of
>   its word.
> * `Turing.MultiTapeTM.transformsWithinCells_forwardWork`: the run of `forwardWork` from the initial
>   state, with the head staying within `[p, w.length]`.

`Turing.MultiTapeTM.forwardWork` (definition, [line 41](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ForwardWork.lean#L41))

> The one-tape machine that moves its head to the end of its word. Over a symbol it moves right;
> on the first blank it halts without moving.

```lean
public def forwardWork (Symbol : Type*) : MultiTapeTM 1 Symbol Unit
```

`Turing.MultiTapeTM.transformsWithinCells_forwardWork` (theorem, [line 51](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ForwardWork.lean#L51))

> **The run of the machine that moves to the end of the word.** Started with the tape holding a
> word `w` and the head at a cell `p ≤ w.length`, the machine halts after `w.length - p + 1` steps
> with the head on the frontier `w.length` and nothing else changed. The head stays within
> `[p, w.length]`.

```lean
public theorem transformsWithinCells_forwardWork (inpos : Fin (input.length + 2)) (w : List Symbol)
    (out : List Symbol) {p : ℕ} (hp : p ≤ w.length) :
    (forwardWork Symbol).TransformsWithinCells ⟨inpos, fun _ => tapeOfList w, fun _ => p, out⟩
      ⟨inpos, fun _ => tapeOfList w, fun _ => w.length, out⟩ (w.length - p + 1)
      fun _ => Finset.Icc (p : ℤ) w.length
```

## Depends on

- [Tapes holding words](wordscfg.md)
- [Transforming tapes within given cells](../space/transformswithincells.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ForwardWork.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ForwardWork.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Plumbing.ForwardWork.json)
