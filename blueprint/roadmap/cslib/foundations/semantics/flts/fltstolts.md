---
catalog: module
lean: Cslib.FLTS.toLTS, Cslib.FLTS.toLTS_tr, Cslib.FLTS.toLTS_functional, Cslib.FLTS.toLTS_imageFinite, Cslib.FLTS.toLTS_mtr
statement: formalized
proof: formalized
---

# Converting from `FLTS` to `LTS`

`Cslib.Foundations.Semantics.FLTS.FLTSToLTS`, in [Cslib/Foundations/Semantics/FLTS/FLTSToLTS.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/FLTSToLTS.lean), by Fabrizio Montesi.

`Cslib.FLTS.toLTS` (definition, [line 22](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/FLTSToLTS.lean#L22))

> `FLTS` is a special case of `LTS`.

```lean
def toLTS (flts : FLTS State Label) : LTS State Label
```

`Cslib.FLTS.toLTS_tr` (theorem, [line 30](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/FLTSToLTS.lean#L30))

> `FLTS.toLTS` correctly characterises transitions.

```lean
theorem toLTS_tr {flts : FLTS State Label} {s1 : State} {μ : Label} {s2 : State} :
  flts.toLTS.Tr s1 μ s2 ↔ flts.tr s1 μ = s2
```

`Cslib.FLTS.toLTS_functional` (instance, [line 35](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/FLTSToLTS.lean#L35))

> The LTS obtained from an FLTS is functional.

```lean
instance toLTS_functional (flts : FLTS State Label) : flts.toLTS.Functional
```

`Cslib.FLTS.toLTS_imageFinite` (instance, [line 40](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/FLTSToLTS.lean#L40))

> The LTS obtained from an FLTS is image-finite.

```lean
instance toLTS_imageFinite (flts : FLTS State Label) : flts.toLTS.ImageFinite
```

`Cslib.FLTS.toLTS_mtr` (theorem, [line 46](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/FLTSToLTS.lean#L46))

> Characterisation of multistep transitions.

```lean
theorem toLTS_mtr {flts : FLTS State Label} {s1 : State} {μs : List Label} {s2 : State} :
    flts.toLTS.MTr s1 μs s2 ↔ flts.mtr s1 μs = s2
```

## Depends on

- [Functional Labelled Transition System (FLTS)](basic.md)
- [Labelled Transition System (LTS)](../lts/basic.md)

## Sources

- [Cslib/Foundations/Semantics/FLTS/FLTSToLTS.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/FLTS/FLTSToLTS.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Foundations.Semantics.FLTS.FLTSToLTS.json)
