---
catalog: module
lean: Turing.Tapes.restrict, Turing.MultiTapeTM.partialInv, Turing.MultiTapeTM.partialInv_isPartialInv, Turing.MultiTapeTM.extendTapes, Turing.MultiTapeTM.extendTapes_q₀, Turing.MultiTapeTM.embed, Turing.MultiTapeTM.partialInv_embed, Turing.MultiTapeTM.partialInv_eq_none, Turing.MultiTapeTM.partialInv_eq_some, Turing.MultiTapeTM.embed_workTapes_embed, Turing.MultiTapeTM.embed_workTapePos_embed, Turing.MultiTapeTM.embed_workTapeSymbols_embed, Turing.MultiTapeTM.embed_workTapes_of_notMem_range, Turing.MultiTapeTM.embed_workTapePos_of_notMem_range, Turing.MultiTapeTM.embedHom, Turing.MultiTapeTM.embed_restrict, Turing.MultiTapeTM.TransformsWithinCells.extendTapes, Turing.MultiTapeTM.tapeEmb, Turing.MultiTapeTM.tapeEmb_apply, Turing.MultiTapeTM.range_tapeEmb, Turing.MultiTapeTM.TransformsTapes.tapeEmb, Turing.MultiTapeTM.noTapes
statement: formalized
proof: formalized
---

# Extending a machine with additional work tapes

`Cslib.Computability.Machines.Turing.MultiTape.Plumbing.ExtendTapes`, in [Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean), by Christian Reitwiessner, Aviv Bar Natan.

> `extendTapes tm e`, for an embedding `e : Fin k ↪ Fin k'`, runs `tm` inside a machine with more
> work tapes. The tapes selected by `e` are used by `tm`: target tape `e j` plays the role of source
> tape `j`. The remaining tapes are left unchanged.
>
> The configuration map `embed e cfg extraTapes extraPos` places `cfg` on the selected tapes and
> initialises the remaining tapes from `extraTapes` and `extraPos`.
>
> The configuration map is a homomorphism of step relations (`embedHom`), so each run path of `tm`
> maps to a run path of the larger machine.
>
> ## Main definitions
>
> * `Turing.MultiTapeTM.partialInv`: the partial inverse of the tape embedding.
> * `Turing.MultiTapeTM.extendTapes`: the machine with reindexed work tapes.
> * `Turing.MultiTapeTM.embed`: the corresponding configuration map.
> * `Turing.MultiTapeTM.embedHom`: the configuration map as a step-preserving map, which maps run
>   paths.
> * `Turing.MultiTapeTM.tapeEmb`: the embedding placing the only tape of a one-tape machine on
>   tape `i`, and `Turing.MultiTapeTM.noTapes`: the embedding of a machine without work tapes.
>
> ## Main results
>
> * `Turing.MultiTapeTM.TransformsWithinCells.extendTapes`: a transformation by `tm` of the tapes
>   selected by `e` gives a transformation by `tm.extendTapes e` that leaves the other tapes
>   unchanged.
> * `Turing.MultiTapeTM.TransformsTapes.tapeEmb`: a one-tape specification, read on tape `i`.

`Turing.Tapes.restrict` (definition, [line 50](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L50))

> The view of tapes along the embedding `e`: work tape `j` of the view is tape `e j`, with the
> input head and the output as they are.

```lean
public def Tapes.restrict (e : Fin k ↪ Fin k') (d : Tapes k' Symbol input) :
    Tapes k Symbol input
```

`Turing.MultiTapeTM.partialInv` (definition, [line 59](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L59))

> The computable analogue of `Function.partialInv` for an embedding `e`: `partialInv e l = some j`
> when `e j = l` (such `j` is unique by injectivity), and `none` when `l` lies outside the range of
> `e`.

```lean
public def partialInv (e : Fin k ↪ Fin k') (l : Fin k') : Option (Fin k)
```

`Turing.MultiTapeTM.partialInv_isPartialInv` (lemma, [line 63](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L63))

> `partialInv e` is a partial inverse of `e`.

```lean
public lemma partialInv_isPartialInv (e : Fin k ↪ Fin k') :
    Function.IsPartialInv e (partialInv e)
```

`Turing.MultiTapeTM.extendTapes` (definition, [line 71](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L71))

> `tm` run on the tapes selected by the embedding `e`, leaving other tapes untouched: work tape
> `e j` plays the role of `tm`'s tape `j`, and any tape outside `range e` is never written and never
> moves.

```lean
public noncomputable def extendTapes (tm : MultiTapeTM k Symbol State)
    (e : Fin k ↪ Fin k') : MultiTapeTM k' Symbol State
```

`Turing.MultiTapeTM.extendTapes_q₀` (lemma, [line 81](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L81))

```lean
public lemma extendTapes_q₀ (tm : MultiTapeTM k Symbol State) (e : Fin k ↪ Fin k') :
    (tm.extendTapes e).q₀ = tm.q₀
```

`Turing.MultiTapeTM.embed` (definition, [line 87](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L87))

> A configuration of `tm`, embedded: tape `j` goes to tape `e j`, the tapes outside `range e`
> carry the given `extraTapes` contents and `extraPos` head positions.

```lean
public def embed (e : Fin k ↪ Fin k') (cfg : Cfg k Symbol State input)
    (extraTapes : Fin k' → ℤ → Option Symbol) (extraPos : Fin k' → ℤ) :
    Cfg k' Symbol State input
```

`Turing.MultiTapeTM.partialInv_embed` (lemma, [line 101](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L101))

> The partial inverse recovers the source tape of an embedded tape.

```lean
public lemma partialInv_embed (e : Fin k ↪ Fin k') (j : Fin k) : partialInv e (e j) = some j
```

`Turing.MultiTapeTM.partialInv_eq_none` (lemma, [line 106](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L106))

> Outside the range of `e`, the partial inverse is undefined.

```lean
public lemma partialInv_eq_none (e : Fin k ↪ Fin k') {l : Fin k'} (hl : l ∉ Set.range e) :
    partialInv e l = none
```

`Turing.MultiTapeTM.partialInv_eq_some` (lemma, [line 112](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L112))

> If the partial inverse is `some j`, then `e j = l`.

```lean
public lemma partialInv_eq_some (e : Fin k ↪ Fin k') {l : Fin k'} {j : Fin k}
    (h : partialInv e l = some j) : e j = l
```

`Turing.MultiTapeTM.embed_workTapes_embed` (lemma, [line 117](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L117))

```lean
public lemma embed_workTapes_embed (e : Fin k ↪ Fin k') (cfg : Cfg k Symbol State input)
    (extraTapes : Fin k' → ℤ → Option Symbol) (extraPos : Fin k' → ℤ) (j : Fin k) :
    (embed e cfg extraTapes extraPos).workTapes (e j) = cfg.workTapes j
```

`Turing.MultiTapeTM.embed_workTapePos_embed` (lemma, [line 123](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L123))

```lean
public lemma embed_workTapePos_embed (e : Fin k ↪ Fin k') (cfg : Cfg k Symbol State input)
    (extraTapes : Fin k' → ℤ → Option Symbol) (extraPos : Fin k' → ℤ) (j : Fin k) :
    (embed e cfg extraTapes extraPos).workTapePos (e j) = cfg.workTapePos j
```

`Turing.MultiTapeTM.embed_workTapeSymbols_embed` (lemma, [line 129](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L129))

```lean
public lemma embed_workTapeSymbols_embed (e : Fin k ↪ Fin k') (cfg : Cfg k Symbol State input)
    (extraTapes : Fin k' → ℤ → Option Symbol) (extraPos : Fin k' → ℤ) (j : Fin k) :
    (embed e cfg extraTapes extraPos).workTapeSymbols (e j) = cfg.workTapeSymbols j
```

`Turing.MultiTapeTM.embed_workTapes_of_notMem_range` (lemma, [line 136](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L136))

> Outside the range of `e`, an embedded configuration carries the extra tape contents.

```lean
public lemma embed_workTapes_of_notMem_range (e : Fin k ↪ Fin k')
    (cfg : Cfg k Symbol State input) (extraTapes : Fin k' → ℤ → Option Symbol)
    (extraPos : Fin k' → ℤ) {l : Fin k'} (hl : l ∉ Set.range e) :
    (embed e cfg extraTapes extraPos).workTapes l = extraTapes l
```

`Turing.MultiTapeTM.embed_workTapePos_of_notMem_range` (lemma, [line 144](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L144))

> Outside the range of `e`, an embedded configuration carries the extra head positions.

```lean
public lemma embed_workTapePos_of_notMem_range (e : Fin k ↪ Fin k')
    (cfg : Cfg k Symbol State input) (extraTapes : Fin k' → ℤ → Option Symbol)
    (extraPos : Fin k' → ℤ) {l : Fin k'} (hl : l ∉ Set.range e) :
    (embed e cfg extraTapes extraPos).workTapePos l = extraPos l
```

`Turing.MultiTapeTM.embedHom` (definition, [line 154](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L154))

> `embed` as a homomorphism of step relations: each step `c → c'` of `tm` becomes the step
> `embed c → embed c'` of the reindexed machine, so a run path of `tm` maps to a run path of the
> reindexed machine, with the extra tapes held fixed. `Follows.stepHom` builds it, since `embed`
> agrees with the adapter defining `extendTapes`.

```lean
public noncomputable def embedHom (tm : MultiTapeTM k Symbol State)
    (e : Fin k ↪ Fin k') (extraTapes : Fin k' → ℤ → Option Symbol) (extraPos : Fin k' → ℤ) :
    (tm.stepRel input).Hom ((tm.extendTapes e).stepRel input)
```

`Turing.MultiTapeTM.embed_restrict` (lemma, [line 165](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L165))

> Tapes are their own view along `e`, placed back among tapes and heads that agree with them
> outside the range of `e`.

```lean
public lemma embed_restrict (e : Fin k ↪ Fin k') (D : Tapes k' Symbol input)
    (q : Option State) {tapes : Fin k' → ℤ → Option Symbol} {heads : Fin k' → ℤ}
    (h : ∀ l ∉ Set.range e, D.workTapes l = tapes l ∧ D.workTapePos l = heads l) :
    embed e ((D.restrict e).cfg q) tapes heads = D.cfg q
```

`Turing.MultiTapeTM.TransformsWithinCells.extendTapes` (theorem, [line 176](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L176))

> **Running a machine inside a larger machine.** If `tm` transforms the tapes of `D` selected
> by `e` into those of `D'`, and `D'` agrees with `D` on the other tapes, then `tm.extendTapes e`
> transforms `D` into `D'`. The heads of the other tapes do not move, so `cells` only has to contain
> their positions.

```lean
public theorem TransformsWithinCells.extendTapes {tm : MultiTapeTM k Symbol State}
    (e : Fin k ↪ Fin k') {D D' : Tapes k' Symbol input} {t : ℕ} {cells : Fin k' → Finset ℤ}
    (h : tm.TransformsWithinCells (D.restrict e) (D'.restrict e) t fun j => cells (e j))
    (hD : ∀ l ∉ Set.range e, D'.workTapes l = D.workTapes l ∧ D'.workTapePos l = D.workTapePos l)
    (hcells : ∀ l ∉ Set.range e, D.workTapePos l ∈ cells l) :
    (tm.extendTapes e).TransformsWithinCells D D' t cells
```

> ### Placing a one-tape machine on a single work tape

`Turing.MultiTapeTM.tapeEmb` (definition, [line 196](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L196))

> The embedding that places the only work tape of a one-tape machine on tape `i`.

```lean
public def tapeEmb (i : Fin k) : Fin 1 ↪ Fin k
```

`Turing.MultiTapeTM.tapeEmb_apply` (lemma, [line 200](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L200))

```lean
public lemma tapeEmb_apply (i : Fin k) (j : Fin 1) : tapeEmb i j = i
```

`Turing.MultiTapeTM.range_tapeEmb` (lemma, [line 203](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L203))

```lean
public lemma range_tapeEmb (i : Fin k) : Set.range (tapeEmb i) = {i}
```

`Turing.MultiTapeTM.TransformsTapes.tapeEmb` (theorem, [line 210](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L210))

> **A one-tape specification on tape `i`.** A one-tape machine placed on tape `i` transforms the
> word on that tape as it did on its own tape and leaves every other word alone; the heads of the
> other tapes stay at cell `0`.

```lean
public theorem TransformsTapes.tapeEmb {tm : MultiTapeTM 1 Symbol State}
    {P : (input : List Symbol) → (Fin 1 → List Symbol) → Prop}
    {Q : (input : List Symbol) → (Fin 1 → List Symbol) → (Fin 1 → List Symbol) →
      List Symbol → Prop} {t : ℕ} {cells : Fin 1 → Finset ℤ}
    (h : TransformsTapes tm P Q t cells) (i : Fin k) :
    TransformsTapes (tm.extendTapes (MultiTapeTM.tapeEmb i))
      (fun input ws => P input fun _ => ws i)
      (fun input ws ws' emitted =>
        ∃ v, Q input (fun _ => ws i) v emitted ∧ ws' = Function.update ws i (v 0))
      t (Function.update (fun _ => {0}) i (cells 0))
```

`Turing.MultiTapeTM.noTapes` (definition, [line 236](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean#L236))

> The embedding of a machine without work tapes into a machine with `k` of them.

```lean
public def noTapes (k : ℕ) : Fin 0 ↪ Fin k
```

## Depends on

- [Machines as transformers of tape words](transformstapes.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/ExtendTapes.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Plumbing.ExtendTapes.json)
