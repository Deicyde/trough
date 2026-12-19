---
catalog: module
lean: Cslib.LTS.toFrame, Cslib.LTS.toFrame_r_iff_tr, Cslib.LTS.toFrame_diagonal_iff_tr
statement: formalized
proof: formalized
---

# Modal Frames and LTS

`Cslib.Foundations.Semantics.Frame.LTS`, in [Cslib/Foundations/Semantics/Frame/LTS.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/Frame/LTS.lean), by Fabrizio Montesi.

`Cslib.LTS.toFrame` (definition, [line 23](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/Frame/LTS.lean#L23))

> Transforms `lts` into a corresponding unary `Frame`.

```lean
def toFrame : Frame State (mkUnary Label)
```

`Cslib.LTS.toFrame_r_iff_tr` (lemma, [line 28](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/Frame/LTS.lean#L28))

```lean
lemma toFrame_r_iff_tr : lts.toFrame.r μ s f ↔ lts.Tr s μ (f default)
```

`Cslib.LTS.toFrame_diagonal_iff_tr` (lemma, [line 31](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/Frame/LTS.lean#L31))

```lean
lemma toFrame_diagonal_iff_tr : lts.toFrame.diagonal μ s s' ↔ lts.Tr s μ s'
```

## Depends on

- [Modal Frames](basic.md)
- [Labelled Transition System (LTS)](../lts/basic.md)

## Sources

- [Cslib/Foundations/Semantics/Frame/LTS.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/Frame/LTS.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Foundations.Semantics.Frame.LTS.json)
