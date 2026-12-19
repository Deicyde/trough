---
catalog: module
lean: Cslib.LTS.chooseFLTS_tr_eq_iff, Cslib.LTS.chooseFLTS_toLTS, Cslib.FLTS.toLTS_chooseFLTS, Cslib.LTS.functionalEquivFLTS, Cslib.LTS.functionalEquivFLTS_apply, Cslib.LTS.functionalEquivFLTS_symm_apply, Cslib.LTS.toSubsetFLTS, Cslib.LTS.toSubsetFLTS_toLTS, Cslib.LTS.toSubsetLTS_chooseFLTS, Cslib.LTS.toSubsetFLTS_mem_tr, Cslib.LTS.toSubsetFLTS_mem_mtr, Cslib.LTS.toSubsetFLTS_mtr_setImageMultistep
statement: formalized
proof: formalized
---

# Converting from `LTS` to `FLTS`

`Cslib.Foundations.Semantics.FLTS.LTSToFLTS`, in [Cslib/Foundations/Semantics/FLTS/LTSToFLTS.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/LTSToFLTS.lean), by Fabrizio Montesi.

`Cslib.LTS.chooseFLTS_tr_eq_iff` (theorem, [line 26](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/LTSToFLTS.lean#L26))

> In a functional `LTS`, the transition function chosen by `chooseFLTS` is characterised by the
> transitions of the `LTS`.

```lean
theorem chooseFLTS_tr_eq_iff [lts.Functional] {s s' : State} {μ : Label} :
    lts.chooseFLTS.tr s μ = s' ↔ lts.Tr s μ s'
```

`Cslib.LTS.chooseFLTS_toLTS` (theorem, [line 32](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/LTSToFLTS.lean#L32))

> A functional `LTS` is the `LTS` of the `FLTS` chosen by `chooseFLTS`.

```lean
theorem chooseFLTS_toLTS [lts.Functional] : lts.chooseFLTS.toLTS = lts
```

`Cslib.FLTS.toLTS_chooseFLTS` (theorem, [line 42](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/LTSToFLTS.lean#L42))

> The `FLTS` chosen for the `LTS` of an `FLTS` is the `FLTS` itself.

```lean
theorem toLTS_chooseFLTS (flts : FLTS State Label) : flts.toLTS.chooseFLTS = flts
```

`Cslib.LTS.functionalEquivFLTS` (definition, [line 54](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/LTSToFLTS.lean#L54))

> Functional `LTS`s and `FLTS`s are equivalent. This proves that `FLTS` is just a convenient
> representation of a functional LTS.

```lean
noncomputable def functionalEquivFLTS :
    {lts : LTS State Label // lts.Functional} ≃ FLTS State Label
```

`Cslib.LTS.functionalEquivFLTS_apply` (theorem, [line 62](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/LTSToFLTS.lean#L62))

```lean
theorem functionalEquivFLTS_apply (lts : LTS State Label) [h : lts.Functional] :
    functionalEquivFLTS ⟨lts, h⟩ = lts.chooseFLTS
```

`Cslib.LTS.functionalEquivFLTS_symm_apply` (theorem, [line 66](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/LTSToFLTS.lean#L66))

```lean
theorem functionalEquivFLTS_symm_apply (flts : FLTS State Label) :
    (functionalEquivFLTS.symm flts : LTS State Label) = flts.toLTS
```

`Cslib.LTS.toSubsetFLTS` (definition, [line 72](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/LTSToFLTS.lean#L72))

> The subset construction, presented as an `FLTS`: a set of states moves along `μ` to its
> `μ`-image.

```lean
def toSubsetFLTS (lts : LTS State Label) : FLTS (Set State) Label
```

`Cslib.LTS.toSubsetFLTS_toLTS` (theorem, [line 76](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/LTSToFLTS.lean#L76))

```lean
theorem toSubsetFLTS_toLTS : lts.toSubsetFLTS.toLTS = lts.toSubsetLTS
```

`Cslib.LTS.toSubsetLTS_chooseFLTS` (theorem, [line 79](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/LTSToFLTS.lean#L79))

```lean
theorem toSubsetLTS_chooseFLTS : lts.toSubsetLTS.chooseFLTS = lts.toSubsetFLTS
```

`Cslib.LTS.toSubsetFLTS_mem_tr` (theorem, [line 85](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/LTSToFLTS.lean#L85))

> Characterisation of transitions in `LTS.toSubsetFLTS` wrt transitions in the original `LTS`.

```lean
theorem toSubsetFLTS_mem_tr {S : Set State} {s' : State} {μ : Label} :
    s' ∈ lts.toSubsetFLTS.tr S μ ↔ ∃ s ∈ S, lts.Tr s μ s'
```

`Cslib.LTS.toSubsetFLTS_mem_mtr` (theorem, [line 93](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/LTSToFLTS.lean#L93))

> Characterisation of multistep transitions in `LTS.toSubsetFLTS` wrt multistep transitions in
> the original `LTS`.

```lean
theorem toSubsetFLTS_mem_mtr {S : Set State} {s' : State} {μs : List Label} :
    s' ∈ lts.toSubsetFLTS.mtr S μs ↔ ∃ s ∈ S, lts.MTr s μs s'
```

`Cslib.LTS.toSubsetFLTS_mtr_setImageMultistep` (theorem, [line 100](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/LTSToFLTS.lean#L100))

> Characterisation of multistep transitions in `LTS.toSubsetFLTS` as image transitions in
> `LTS`.

```lean
theorem toSubsetFLTS_mtr_setImageMultistep : lts.toSubsetFLTS.mtr = lts.setImageMultistep
```

## Depends on

- [Converting from `FLTS` to `LTS`](fltstolts.md)
- [Images of sets of states](../lts/setimage.md)
- [Total LTS](../lts/total.md)

## Sources

- [Cslib/Foundations/Semantics/FLTS/LTSToFLTS.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/LTSToFLTS.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Foundations.Semantics.FLTS.LTSToFLTS.json)
