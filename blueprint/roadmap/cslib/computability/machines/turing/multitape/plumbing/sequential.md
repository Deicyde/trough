---
catalog: module
lean: Turing.MultiTapeTM.seq, Turing.MultiTapeTM.TransformsWithinCells.seq, Turing.MultiTapeTM.transformsTapes_seq
statement: formalized
proof: formalized
---

# Sequential composition of machines on shared tapes

`Cslib.Computability.Machines.Turing.MultiTape.Plumbing.Sequential`, in [Cslib/Computability/Machines/Turing/MultiTape/Plumbing/Sequential.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/Sequential.lean), by Christian Reitwiessner, Samuel Schlesinger, Aviv Bar Natan.

> `seq tm₀ tm₁` behaves like `tm₀` until `tm₀` would halt, at which point it continues as `tm₁`,
> started in its initial state on the tapes as `tm₀` left them. The state space is
> `State₀ ⊕ State₁`, and the *halting transition* of the first phase is mapped to the initial state
> of the second, so the handoff costs no extra step.
>
> At the specification level this is `transformsTapes_seq`: transformations compose, with the time
> bounds adding. The postcondition of `TransformsTapes` is what makes the proof direct:
> the first machine halts on `Tapes.words`, which are exactly starting tapes for the second.
>
> ## Main results
>
> * `Turing.MultiTapeTM.seq`: the composed machine.
> * `Turing.MultiTapeTM.TransformsWithinCells.seq`: transformations of tapes compose, and their
>   times add up.
> * `Turing.MultiTapeTM.transformsTapes_seq`: the same for `TransformsTapes`, when the postcondition
>   of the first machine implies the precondition of the second.

`Turing.MultiTapeTM.seq` (abbreviation, [line 43](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/Sequential.lean#L43))

> The sequential composition of `tm₀` and `tm₁`: it behaves like `tm₀` until `tm₀` would halt,
> at which point it switches to the initial state of `tm₁` and behaves like `tm₁`. The switch is
> folded into the halting transition of `tm₀`, so it costs no step.

```lean
noncomputable abbrev seq (tm₀ : MultiTapeTM k Symbol State₀) (tm₁ : MultiTapeTM k Symbol State₁) :
    MultiTapeTM k Symbol (State₀ ⊕ State₁)
```

`Turing.MultiTapeTM.TransformsWithinCells.seq` (theorem, [line 52](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/Sequential.lean#L52))

> **Sequential composition of runs.** If `tm₀` transforms `d` into `d'` and `tm₁` transforms
> `d'` into `d''`, both within `cells`, then `seq tm₀ tm₁` transforms `d` into `d''` within `cells`,
> with the time bounds adding.

```lean
theorem TransformsWithinCells.seq {d d' d'' : Tapes k Symbol input} {t₀ t₁ : ℕ}
    {cells : Fin k → Finset ℤ} (h₀ : tm₀.TransformsWithinCells d d' t₀ cells)
    (h₁ : tm₁.TransformsWithinCells d' d'' t₁ cells) :
    (tm₀.seq tm₁).TransformsWithinCells d d'' (t₀ + t₁) cells
```

`Turing.MultiTapeTM.transformsTapes_seq` (theorem, [line 63](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/Sequential.lean#L63))

> **Sequential composition of transformations.** If the postcondition of the first
> transformation implies the precondition of the second, the composed machine performs the two
> transformations one after the other, with the time bounds adding and the emitted words
> concatenating.

```lean
theorem transformsTapes_seq
    {P₀ P₁ : (input : List Symbol) → (Fin k → List Symbol) → Prop}
    {Q₀ Q₁ : (input : List Symbol) → (Fin k → List Symbol) → (Fin k → List Symbol) →
      List Symbol → Prop}
    {t₀ t₁ : ℕ} {cells : Fin k → Finset ℤ}
    (h₀ : TransformsTapes tm₀ P₀ Q₀ t₀ cells) (h₁ : TransformsTapes tm₁ P₁ Q₁ t₁ cells)
    (hmid : ∀ input ws ws' e, P₀ input ws → Q₀ input ws ws' e → P₁ input ws') :
    TransformsTapes (tm₀.seq tm₁) P₀
      (fun input ws ws'' e => ∃ ws' e₀ e₁, Q₀ input ws ws' e₀ ∧ Q₁ input ws' ws'' e₁ ∧
        e = e₀ ++ e₁)
      (t₀ + t₁) cells
```

## Depends on

- [Machines as transformers of tape words](transformstapes.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Plumbing/Sequential.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/Sequential.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Plumbing.Sequential.json)
