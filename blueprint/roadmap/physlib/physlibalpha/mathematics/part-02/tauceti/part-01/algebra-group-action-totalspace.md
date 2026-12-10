---
declaration: module
origin: cited
lean: Bundle.TotalSpace.instSMul, Bundle.TotalSpace.smul_mk, Bundle.TotalSpace.proj_smul, Bundle.TotalSpace.snd_smul, Bundle.TotalSpace.instMulAction
statement: formalized
proof: formalized
---

# Fibrewise actions on total spaces

The module `PhyslibAlpha.Mathematics.TauCeti.Algebra.Group.Action.TotalSpace`, [PhyslibAlpha/Mathematics/TauCeti/Algebra/Group/Action/TotalSpace.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Algebra/Group/Action/TotalSpace.lean): 5 declarations, 2 with a docstring.

> An action on each fibre acts on the total space without changing the base point.

## i. Overview

> An action on each fibre acts on the total space without changing the base point. This lets
> fibrewise bundle actions use the usual group-action interfaces on their total spaces.

## ii. Key results

> - `Bundle.TotalSpace.instSMul` : the fibrewise scalar action on the total space.
> - `Bundle.TotalSpace.instMulAction` : the fibrewise monoid action on the total space.

## iv. References

> * Vendored from Tau Ceti, release `v4.36.0`, file
>   `TauCeti/Algebra/Group/Action/TotalSpace.lean`, https://github.com/TauCetiProject/TauCeti.

## A. Fibrewise actions

**`Bundle.TotalSpace.instSMul`**, an instance, [line 46](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Algebra/Group/Action/TotalSpace.lean#L46).

> The fibrewise scalar action on the total space, which fixes the base point.

```lean
instance instSMul [∀ b, SMul G (E b)] : SMul G (TotalSpace F E)
```

**`Bundle.TotalSpace.smul_mk`**, a lemma, [line 50](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Algebra/Group/Action/TotalSpace.lean#L50).

```lean
lemma smul_mk [∀ b, SMul G (E b)] (g : G) (b : B) (v : E b) :
    g • (⟨b, v⟩ : TotalSpace F E) = ⟨b, g • v⟩
```

**`Bundle.TotalSpace.proj_smul`**, a lemma, [line 54](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Algebra/Group/Action/TotalSpace.lean#L54).

```lean
lemma proj_smul [∀ b, SMul G (E b)] (g : G) (p : TotalSpace F E) :
    (g • p).proj = p.proj
```

**`Bundle.TotalSpace.snd_smul`**, a lemma, [line 58](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Algebra/Group/Action/TotalSpace.lean#L58).

```lean
lemma snd_smul [∀ b, SMul G (E b)] (g : G) (p : TotalSpace F E) :
    (g • p).snd = g • p.snd
```

**`Bundle.TotalSpace.instMulAction`**, an instance, [line 62](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Algebra/Group/Action/TotalSpace.lean#L62).

> The fibrewise monoid action on the total space.

```lean
instance instMulAction [Monoid G] [∀ b, MulAction G (E b)] : MulAction G (TotalSpace F E)
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [PhyslibAlpha/Mathematics/TauCeti/Algebra/Group/Action/TotalSpace.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/TauCeti/Algebra/Group/Action/TotalSpace.lean)
