---
catalog: module
lean: Turing.MultiTapeTM.TransduceOutput.transduced, Turing.MultiTapeTM.TransduceOutput.Control, Turing.MultiTapeTM.TransduceOutput.nextState, Turing.MultiTapeTM.transduceOutput, Turing.MultiTapeTM.ComputesInTimeAndSpace.transduceOutput, Turing.MultiTapeTM.ComputableInTimeAndSpace.transduceOutput, Turing.MultiTapeTM.ComputableInTimeAndSpace.transduceOutput_length, Turing.MultiTapeTM.ComputableInTimeAndSpace.transduceOutput_add
statement: formalized
proof: formalized
---

# Transducing the output of a machine

`Cslib.Computability.Machines.Turing.MultiTape.Combinators.TransduceOutput`, in [Cslib/Computability/Machines/Turing/MultiTape/Combinators/TransduceOutput.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Combinators/TransduceOutput.lean), by Christian Reitwiessner.

> Composing a Turing machine with a subsequential transducer:
> `tm.transduceOutput tr n` behaves like `tm`, but pipes its output through the subsequential
> transducer `tr`. Each step of `tm` is performed together with emitting the first symbol of the
> word that `tr` emits on the output of this step; the rest of the word is emitted one symbol per
> step, with the tape heads standing still. The word still to be emitted is stored in the
> state, and has to have a length of at most `n`: longer words are truncated. On the step where `tm`
> halts, the final output of `tr` is output (symbol by symbol), and the machine halts with its last
> symbol. A step of `tm` thus takes at most `max 1 m` steps, where `m` bounds the words emitted on
> transitions, and the final output adds its length. If `l` bounds the final output, the capacity
> `n = m + l` suffices.
>
> ## Main definitions
>
> * `Turing.MultiTapeTM.transduceOutput`: the machine with transduced output.
>
> ## Main results
>
> * `Turing.MultiTapeTM.ComputesInTimeAndSpace.transduceOutput`: if `tm` outputs `out` in time `t`
>   and space `s`, and the words emitted by `tr` on transitions and at the end have length at most
>   `m` and `l`, then `tm.transduceOutput tr (m + l)` outputs `tr.eval out` in time
>   `max 1 m * t + l` and space `s`.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.transduceOutput`: the same bound for computable
>   functions.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.transduceOutput_length`: an alternative bound
>   that adds the new output length to the original running time.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.transduceOutput_add`: if each transition emits at
>   most one symbol, only the final output adds to the time bound.

`Turing.MultiTapeTM.TransduceOutput.transduced` (definition, [line 55](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Combinators/TransduceOutput.lean#L55))

> The output of `tr` on `w` from state `q`, including the final output if and only if
> `halted` holds.

```lean
def TransduceOutput.transduced (tr : SubsequentialTransducer StateT Symbol Symbol) :
    (halted : Bool) → StateT → List Symbol → List Symbol
```

`Turing.MultiTapeTM.TransduceOutput.Control` (structure, [line 63](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Combinators/TransduceOutput.lean#L63))

> A non-halting state of `tm.transduceOutput tr n`.

```lean
structure TransduceOutput.Control (State StateT Symbol : Type*) (n : ℕ) where
  /-- The state of `tm`, or `none` once `tm` has halted. -/
  tmState : Option State
  /-- The state of `tr`. -/
  trState : StateT
  /-- The word still to be emitted. -/
  pending : List Symbol
  length_pending_le : pending.length ≤ n
```

`Turing.MultiTapeTM.TransduceOutput.nextState` (definition, [line 82](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Combinators/TransduceOutput.lean#L82))

> The state of `tm.transduceOutput tr n` in which `w` is still to be emitted, where `s` is the
> state of `tm` and `qT` the state of `tr`. If `tm` has halted and nothing is left to emit, this is
> the halting state `none`.

```lean
def TransduceOutput.nextState {n : ℕ} (s : Option State) (qT : StateT) (w : List Symbol)
    (hw : w.length ≤ n) : Option (TransduceOutput.Control State StateT Symbol n)
```

`Turing.MultiTapeTM.transduceOutput` (definition, [line 97](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Combinators/TransduceOutput.lean#L97))

> The machine that behaves like `tm`, but pipes its output through the subsequential
> transducer `tr`. Its state `Control` consists of the state `tmState` of `tm` (`none` once `tm`
> has halted), the state `trState` of `tr`, and the word `pending` still to be emitted, of length
> at most `n`. If this word is nonempty, the machine emits its first symbol. Otherwise, it performs
> the step of `tm`, computes the word that `tr` emits on the output of this step (including the
> final output if `tm` halts), emits its first symbol and stores the rest. The machine halts as
> soon as `tm` has halted and everything is emitted.
>
> A word of length more than `n` is truncated to its first `n` symbols. The machine thus outputs
> what `tr` emits only if `n` bounds the lengths of all these words.

```lean
noncomputable def transduceOutput (tm : MultiTapeTM k Symbol State)
    (tr : SubsequentialTransducer StateT Symbol Symbol) (n : ℕ) :
    MultiTapeTM k Symbol (Control State StateT Symbol n)
```

`Turing.MultiTapeTM.ComputesInTimeAndSpace.transduceOutput` (theorem, [line 261](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Combinators/TransduceOutput.lean#L261))

> If the words emitted by the transducer on transitions and at the end have length at most
> `m` and `l`, transducing the output takes time `max 1 m * t + l` and preserves the space bound.

```lean
theorem ComputesInTimeAndSpace.transduceOutput
    (tr : SubsequentialTransducer StateT Symbol Symbol) {m l : ℕ}
    (hemit : ∀ q b, (tr.emit q b).length ≤ m) (hfinal : ∀ q, (tr.finalOut q).length ≤ l)
    {out : List Symbol} {t s : ℕ} (h : tm.ComputesInTimeAndSpace input out t s) :
    (tm.transduceOutput tr (m + l)).ComputesInTimeAndSpace input (tr.eval out)
      (max 1 m * t + l) s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.transduceOutput` (theorem, [line 280](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Combinators/TransduceOutput.lean#L280))

> If `f` is computable in time `t` and space `s` with output encoding `encOut`, and the finite
> subsequential transducer `tr` translates `encOut (f a)` to `encOut' (f' a)`, then `f'` is
> computable in time `max 1 m * t + l` and space `s` with output encoding `encOut'`, where `m` and
> `l` bound the lengths of the words emitted by `tr` on its transitions and at the end.

```lean
theorem ComputableInTimeAndSpace.transduceOutput
    {StateT : Type} [Finite StateT] (tr : SubsequentialTransducer StateT Bool Bool) {m l : ℕ}
    (hemit : ∀ q b, (tr.emit q b).length ≤ m) (hfinal : ∀ q, (tr.finalOut q).length ≤ l)
    (henc : ∀ a, tr.eval (encOut (f a)) = encOut' (f' a))
    (h : ComputableInTimeAndSpace f encIn encOut t s) :
    ComputableInTimeAndSpace f' encIn encOut' (fun a => max 1 m * t a + l) s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.transduceOutput_length` (theorem, [line 292](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Combinators/TransduceOutput.lean#L292))

> Transducing the output of a computable function takes at most its running time plus the
> length of the new output, in the same space.

```lean
theorem ComputableInTimeAndSpace.transduceOutput_length
    (h : ComputableInTimeAndSpace f encIn encOut t s)
    {StateT : Type} [Finite StateT] (tr : SubsequentialTransducer StateT Bool Bool)
    (henc : ∀ a, tr.eval (encOut (f a)) = encOut' (f' a)) :
    ComputableInTimeAndSpace f' encIn encOut' (fun a => t a + (encOut' (f' a)).length) s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.transduceOutput_add` (theorem, [line 305](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Combinators/TransduceOutput.lean#L305))

> If each transition emits at most one symbol, only the final output adds to the time bound.

```lean
theorem ComputableInTimeAndSpace.transduceOutput_add
    (h : ComputableInTimeAndSpace f encIn encOut t s)
    {StateT : Type} [Finite StateT] (tr : SubsequentialTransducer StateT Bool Bool) {l : ℕ}
    (hemit : ∀ q b, (tr.emit q b).length ≤ 1) (hfinal : ∀ q, (tr.finalOut q).length ≤ l)
    (henc : ∀ a, tr.eval (encOut (f a)) = encOut' (f' a)) :
    ComputableInTimeAndSpace f' encIn encOut' (fun a => t a + l) s
```

## Depends on

- [Sequential and subsequential transducers](../../../../automata/da/transducer.md)
- [Deterministic Multi-Tape Turing Machines](../deterministic.md)

## Proof depends on

- [Transforming tapes within given cells](../space/transformswithincells.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Combinators/TransduceOutput.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Combinators/TransduceOutput.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Combinators.TransduceOutput.json)
