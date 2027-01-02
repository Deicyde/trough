---
catalog: module
lean: Turing.MultiTapeTM.TransformsWithinCells, Turing.MultiTapeTM.TransformsWithinCells.mono, Turing.MultiTapeTM.TransformsWithinCells.prependOutput, Turing.MultiTapeTM.computesInTimeAndSpace_iff_transformsWithinCells
statement: formalized
proof: formalized
---

# Transforming tapes within given cells

`Cslib.Computability.Machines.Turing.MultiTape.Space.TransformsWithinCells`, in [Cslib/Computability/Machines/Turing/MultiTape/Space/TransformsWithinCells.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Space/TransformsWithinCells.lean), by Aviv Bar Natan.

> A complete run of a machine starts in the initial state and ends in a halted configuration, so
> its two ends are described by their tapes alone (`Tapes`, a configuration without its state). This
> file defines `MultiTapeTM.TransformsWithinCells tm d d' t cells`: started on the tapes `d`, the
> machine `tm` halts on the tapes `d'` after at most `t` steps, and the head of each work tape `i`
> stays within `cells i`.
>
> The bound on the heads is a set of cells for each work tape. The number of cells only appears in
> `computesInTimeAndSpace_iff_transformsWithinCells`, so the runs of combined machines compose
> without arithmetic on space bounds, as in `TransformsWithinCells.seq` and
> `TransformsWithinCells.extendTapes`.
>
> ## Main definitions
>
> * `Turing.MultiTapeTM.TransformsWithinCells`: a run from the initial state on given tapes to a
>   halted configuration on given tapes, with the work heads within given cells.
>
> ## Main results
>
> * `Turing.MultiTapeTM.computesInTimeAndSpace_iff_transformsWithinCells`: a machine computes in time
>   `t` and space `s` exactly when it transforms its initial tapes in at most `t` steps within at
>   most `s` cells.

`Turing.MultiTapeTM.TransformsWithinCells` (definition, [line 50](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Space/TransformsWithinCells.lean#L50))

> `tm.TransformsWithinCells d d' t cells`: started in its initial state on the tapes `d`, the
> machine halts on the tapes `d'` after at most `t` steps, with the head of each work tape `i`
> staying within `cells i`.

```lean
def TransformsWithinCells (tm : MultiTapeTM k Symbol State) (d d' : Tapes k Symbol input) (t : ℕ)
    (cells : Fin k → Finset ℤ) : Prop
```

`Turing.MultiTapeTM.TransformsWithinCells.mono` (lemma, [line 59](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Space/TransformsWithinCells.lean#L59))

> The time bound and the cells of a transformation can be enlarged independently.

```lean
lemma mono {cells' : Fin k → Finset ℤ} (h : tm.TransformsWithinCells d d' t cells) (ht : t ≤ t')
    (hcells : cells ≤ cells') : tm.TransformsWithinCells d d' t' cells'
```

`Turing.MultiTapeTM.TransformsWithinCells.prependOutput` (lemma, [line 65](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Space/TransformsWithinCells.lean#L65))

> A machine never reads its output tape, so prepending a word to the output at both ends
> preserves a transformation.

```lean
lemma prependOutput (h : tm.TransformsWithinCells d d' t cells) (pre : List Symbol) :
    tm.TransformsWithinCells { d with output := pre ++ d.output }
      { d' with output := pre ++ d'.output } t cells
```

`Turing.MultiTapeTM.computesInTimeAndSpace_iff_transformsWithinCells` (theorem, [line 75](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Space/TransformsWithinCells.lean#L75))

> A computation satisfies time and space bounds exactly when the machine transforms its initial
> tapes into tapes with the required output within the time bound, with its heads within cells whose
> total number is at most the space bound.

```lean
theorem computesInTimeAndSpace_iff_transformsWithinCells {output : List Symbol} {t s : ℕ} :
    tm.ComputesInTimeAndSpace input output t s ↔
      ∃ d' cells, tm.TransformsWithinCells (.init k input) d' t cells ∧ d'.output = output ∧
        ∑ i, (cells i).card ≤ s
```

## Depends on

- [Deterministic Multi-Tape Turing Machines](../deterministic.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Space/TransformsWithinCells.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Space/TransformsWithinCells.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Space.TransformsWithinCells.json)
