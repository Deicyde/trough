---
catalog: module
lean: Turing.MultiTapeTM.TransformsTapes, Turing.MultiTapeTM.TransformsTapes.imp, Turing.MultiTapeTM.nop, Turing.MultiTapeTM.step_nop, Turing.MultiTapeTM.transformsTapes_nop
statement: formalized
proof: formalized
---

# Machines as transformers of tape words

`Cslib.Computability.Machines.Turing.MultiTape.Plumbing.TransformsTapes`, in [Cslib/Computability/Machines/Turing/MultiTape/Plumbing/TransformsTapes.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/TransformsTapes.lean), by Christian Reitwiessner, Samuel Schlesinger, Aviv Bar Natan.

> The interface through which combinators use machines: a machine reads words from its work tapes
> and leaves words on them. A combinator composing such machines talks about words only, never about
> individual cells, head positions or the set of tapes a machine has touched.
>
> Tapes are described by *equalities*: `Tapes.words input ws out` are the tapes whose work tape `i`
> holds exactly the word `ws i` (contents `tapeOfList (ws i)`, head at the start), with the input
> head at the start of the input and output `out`. A specification
> `TransformsTapes tm P Q t cells` says: started on word-holding tapes satisfying `P`, the machine
> transforms them (`Turing.MultiTapeTM.TransformsWithinCells`) into the *normal form*
> `Tapes.words input ws' (out ++ emitted)` (every head reset to its initial position, tapes blank
> outside their words, the word `emitted` appended to the output it was handed), with the new words
> related to the old ones by `Q`, in at most `t` steps and with its heads within `cells`.
> Requiring this normal form is what lets specifications compose by rewriting: the halting
> configuration of one machine is already a valid start for the next, so which words survived a step
> is read off the equation, not re-established cell by cell.
>
> The output is described as the word the machine *appends*, never as an absolute value, so that a
> specification is insensitive to the output it is handed — which is what lets specifications
> compose: along a sequence the emitted words concatenate.
>
> ## Main definitions
>
> * `Turing.Tapes.words`: the tapes holding given words.
> * `Turing.MultiTapeTM.TransformsTapes`: the specification format described above.
> * `Turing.MultiTapeTM.nop`: the machine that does nothing.
>
> ## Main results
>
> * `Turing.MultiTapeTM.TransformsTapes.imp`: strengthen the precondition, weaken the postcondition
>   and raise the bounds.
> * `Turing.MultiTapeTM.transformsTapes_nop`: `nop` leaves every word as it was, the first machine of
>   the interface and the check that the format is inhabited as intended.

`Turing.MultiTapeTM.TransformsTapes` (definition, [line 66](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/TransformsTapes.lean#L66))

> `TransformsTapes tm P Q t cells`: started in its initial state on tapes holding words `ws` that
> satisfy the precondition `P`, the machine halts after at most `t` steps on tapes holding words
> `ws'`, having appended `emitted` to the output it was handed, with `Q input ws ws' emitted`. Its
> heads stay within `cells`.
>
> The bounds do not depend on the data; a specification whose bounds do is a *family*
> `∀ j, TransformsTapes tm (P j) (Q j) (t j) (cells j)` over one fixed machine.

```lean
def TransformsTapes (tm : MultiTapeTM k Symbol State)
    (P : (input : List Symbol) → (Fin k → List Symbol) → Prop)
    (Q : (input : List Symbol) → (Fin k → List Symbol) → (Fin k → List Symbol) →
      List Symbol → Prop)
    (t : ℕ) (cells : Fin k → Finset ℤ) : Prop
```

`Turing.MultiTapeTM.TransformsTapes.imp` (theorem, [line 77](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/TransformsTapes.lean#L77))

> A `TransformsTapes` statement can be read with a stronger precondition, a weaker postcondition
> and larger bounds.

```lean
theorem TransformsTapes.imp {tm : MultiTapeTM k Symbol State}
    {P P' : (input : List Symbol) → (Fin k → List Symbol) → Prop}
    {Q Q' : (input : List Symbol) → (Fin k → List Symbol) → (Fin k → List Symbol) →
      List Symbol → Prop}
    {t t' : ℕ} {cells cells' : Fin k → Finset ℤ} (h : TransformsTapes tm P Q t cells)
    (hP : ∀ input ws, P' input ws → P input ws)
    (hQ : ∀ input ws ws' emitted, P' input ws → Q input ws ws' emitted → Q' input ws ws' emitted)
    (ht : t ≤ t') (hcells : cells ≤ cells') :
    TransformsTapes tm P' Q' t' cells'
```

`Turing.MultiTapeTM.nop` (definition, [line 94](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/TransformsTapes.lean#L94))

> The machine that does nothing: it halts on its first step, leaving the configuration
> unchanged.

```lean
def nop (k : ℕ) (Symbol : Type*) : MultiTapeTM k Symbol Unit
```

`Turing.MultiTapeTM.step_nop` (lemma, [line 100](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/TransformsTapes.lean#L100))

> A single step of `nop` halts and leaves the words alone.

```lean
lemma step_nop (ws : Fin k → List Symbol) (out : List Symbol) :
    (nop k Symbol).step ((Tapes.words input ws out).cfg (some ())) =
      (Tapes.words input ws out).cfg none
```

`Turing.MultiTapeTM.transformsTapes_nop` (theorem, [line 109](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/TransformsTapes.lean#L109))

> **The machine that does nothing** halts in one step, leaving every word as it was and emitting
> nothing. Its heads never move. This is the first machine of the interface: it checks that the
> specification format is inhabited exactly as intended.

```lean
theorem transformsTapes_nop (k : ℕ) (Symbol : Type*) :
    TransformsTapes (nop k Symbol) (fun _ _ => True)
      (fun _ ws ws' emitted => ws' = ws ∧ emitted = []) 1 fun _ => {0}
```

## Depends on

- [Tapes holding words](wordscfg.md)
- [Transforming tapes within given cells](../space/transformswithincells.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Plumbing/TransformsTapes.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/TransformsTapes.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Plumbing.TransformsTapes.json)
