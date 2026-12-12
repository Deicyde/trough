---
catalog: module
lean: Cslib.LTS.Iso, Cslib.LTS.Iso.coe_toEquiv, Cslib.LTS.Iso.ext, Cslib.LTS.Iso.map_tr_iff, Cslib.LTS.Iso.refl, Cslib.LTS.Iso.symm, Cslib.LTS.Iso.trans, Cslib.LTS.Iso.refl_apply, Cslib.LTS.Iso.trans_apply, Cslib.LTS.Iso.symm_apply_apply, Cslib.LTS.Iso.apply_symm_apply, Cslib.LTS.Iso.symm_symm, Cslib.LTS.Iso.isSimulationMap, Cslib.LTS.Iso.map_mTr_iff, Cslib.LTS.Iso.isBisimulation, Cslib.LTS.Iso.bisimilarity, Cslib.LTS.Iso.traceEq, Cslib.LTS.reindex, Cslib.LTS.reindex_tr, Cslib.LTS.reindex_refl, Cslib.LTS.symm_reindex, Cslib.LTS.reindex_trans, Cslib.LTS.Iso.ofReindexEq, Cslib.LTS.Iso.ofReindexEq_apply, Cslib.LTS.Iso.reindex_eq, Cslib.LTS.reindexIso, Cslib.LTS.reindexIso_apply, Cslib.LTS.reindexIso_toEquiv
statement: formalized
proof: formalized
---

# Isomorphisms of LTSs

`Cslib.Foundations.Semantics.LTS.Iso`, in [Cslib/Foundations/Semantics/LTS/Iso.lean](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean), by Fabrizio Montesi.

> An isomorphism between two LTSs `lts₁ : LTS State₁ Label` and `lts₂ : LTS State₂ Label` is a
> bijection between their state types that preserves and reflects transitions.
>
> ## Main definitions
>
> - `LTS.Iso lts₁ lts₂`: the type of isomorphisms between `lts₁` and `lts₂`.
> - `LTS.reindex e`: lifts an equivalence `e` of state types to an equivalence of LTSs.
> - `LTS.reindexIso lts e`: the isomorphism between `lts` and `lts.reindex e`.
>
> ## Notations
>
> - `lts₁ ≃lts lts₂`: `LTS.Iso lts₁ lts₂`.
>
> ## Main statements
>
> - `LTS.Iso.map_mTr_iff`: isomorphisms preserve and reflect multistep transitions.
> - `LTS.Iso.isBisimulation`: the graph of an isomorphism is a bisimulation.
> - `LTS.Iso.bisimilarity`: every state is bisimilar to its image under an isomorphism.
> - `LTS.Iso.traceEq`: every state is trace equivalent to its image under an isomorphism.

`Cslib.LTS.Iso` (structure, [line 44](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L44))

> An isomorphism between `lts₁` and `lts₂` is a bijection between their states that preserves
> and reflects transitions.

```lean
structure Iso (lts₁ : LTS State₁ Label) (lts₂ : LTS State₂ Label) extends State₁ ≃ State₂ where
  /-- An isomorphism preserves and reflects transitions.

  Do not use this field directly: use `LTS.Iso.map_tr_iff` instead, which is stated in terms of
  the coercion of `LTS.Iso` to functions. -/
  map_tr_iff' {s : State₁} {μ : Label} {s' : State₁} :
    lts₂.Tr (toEquiv s) μ (toEquiv s') ↔ lts₁.Tr s μ s'
```

`Cslib.LTS.Iso.coe_toEquiv` (theorem, [line 68](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L68))

```lean
theorem coe_toEquiv (e : lts₁ ≃lts lts₂) : (e.toEquiv : State₁ → State₂) = e
```

`Cslib.LTS.Iso.ext` (theorem, [line 71](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L71))

```lean
theorem ext {e₁ e₂ : lts₁ ≃lts lts₂} (h : ∀ s, e₁ s = e₂ s) : e₁ = e₂
```

`Cslib.LTS.Iso.map_tr_iff` (theorem, [line 76](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L76))

> An LTS isomorphism preserves and reflects transitions.

```lean
theorem map_tr_iff (e : lts₁ ≃lts lts₂) {s : State₁} {μ : Label} {s' : State₁} :
    lts₂.Tr (e s) μ (e s') ↔ lts₁.Tr s μ s'
```

> ## Isomorphisms form a groupoid

`Cslib.LTS.Iso.refl` (definition, [line 84](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L84))

> The identity isomorphism.

```lean
def refl (lts : LTS State Label) : lts ≃lts lts
```

`Cslib.LTS.Iso.symm` (definition, [line 90](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L90))

> The inverse of an isomorphism.

```lean
def symm (e : lts₁ ≃lts lts₂) : lts₂ ≃lts lts₁
```

`Cslib.LTS.Iso.trans` (definition, [line 98](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L98))

> The composition of two isomorphisms.

```lean
def trans (e₁ : lts₁ ≃lts lts₂) (e₂ : lts₂ ≃lts lts₃) : lts₁ ≃lts lts₃
```

`Cslib.LTS.Iso.refl_apply` (theorem, [line 103](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L103))

```lean
theorem refl_apply (s : State) : Iso.refl lts s = s
```

`Cslib.LTS.Iso.trans_apply` (theorem, [line 106](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L106))

```lean
theorem trans_apply (e₁ : lts₁ ≃lts lts₂) (e₂ : lts₂ ≃lts lts₃) (s : State₁) :
    e₁.trans e₂ s = e₂ (e₁ s)
```

`Cslib.LTS.Iso.symm_apply_apply` (theorem, [line 110](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L110))

```lean
theorem symm_apply_apply (e : lts₁ ≃lts lts₂) (s : State₁) : e.symm (e s) = s
```

`Cslib.LTS.Iso.apply_symm_apply` (theorem, [line 114](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L114))

```lean
theorem apply_symm_apply (e : lts₁ ≃lts lts₂) (s : State₂) : e (e.symm s) = s
```

`Cslib.LTS.Iso.symm_symm` (theorem, [line 118](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L118))

```lean
theorem symm_symm (e : lts₁ ≃lts lts₂) : e.symm.symm = e
```

> ## Transitions and multistep transitions

`Cslib.LTS.Iso.isSimulationMap` (theorem, [line 123](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L123))

> An isomorphism is a simulation map.

```lean
theorem isSimulationMap (e : lts₁ ≃lts lts₂) : IsSimulationMap lts₁ lts₂ e
```

`Cslib.LTS.Iso.map_mTr_iff` (theorem, [line 128](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L128))

> An isomorphism preserves and reflects multistep transitions.

```lean
theorem map_mTr_iff (e : lts₁ ≃lts lts₂) {s : State₁} {μs : List Label} {s' : State₁} :
    lts₂.MTr (e s) μs (e s') ↔ lts₁.MTr s μs s'
```

> ## Isomorphisms are bisimulations

`Cslib.LTS.Iso.isBisimulation` (theorem, [line 136](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L136))

> The graph of an isomorphism is a bisimulation.

```lean
theorem isBisimulation (e : lts₁ ≃lts lts₂) :
    IsBisimulation lts₁ lts₂ (fun s₁ s₂ => s₂ = e s₁)
```

`Cslib.LTS.Iso.bisimilarity` (theorem, [line 142](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L142))

> Every state is bisimilar to its image under an isomorphism.

```lean
theorem bisimilarity (e : lts₁ ≃lts lts₂) (s : State₁) : s ~[lts₁,lts₂] (e s)
```

`Cslib.LTS.Iso.traceEq` (theorem, [line 146](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L146))

> Every state is trace equivalent to its image under an isomorphism.

```lean
theorem traceEq (e : lts₁ ≃lts lts₂) (s : State₁) : s ~tr[lts₁,lts₂] (e s)
```

> ## Reindexing an LTS along an equivalence of state types

`Cslib.LTS.reindex` (definition, [line 154](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L154))

> Lifts an equivalence on states to an equivalence on LTSs.

```lean
def reindex (e : State₁ ≃ State₂) : LTS State₁ Label ≃ LTS State₂ Label
```

`Cslib.LTS.reindex_tr` (theorem, [line 161](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L161))

```lean
theorem reindex_tr {e : State₁ ≃ State₂} {lts : LTS State₁ Label} {s t : State₂} {μ : Label} :
    (reindex e lts).Tr s μ t ↔ lts.Tr (e.symm s) μ (e.symm t)
```

`Cslib.LTS.reindex_refl` (theorem, [line 165](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L165))

```lean
theorem reindex_refl (lts : LTS State Label) : reindex (Equiv.refl State) lts = lts
```

`Cslib.LTS.symm_reindex` (theorem, [line 168](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L168))

```lean
theorem symm_reindex (e : State₁ ≃ State₂) :
    (reindex (Label := Label) e).symm = reindex e.symm
```

`Cslib.LTS.reindex_trans` (theorem, [line 172](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L172))

```lean
theorem reindex_trans (e₁ : State₁ ≃ State₂) (e₂ : State₂ ≃ State₃) :
    reindex (Label := Label) (e₁.trans e₂) = (reindex e₁).trans (reindex e₂)
```

`Cslib.LTS.Iso.ofReindexEq` (definition, [line 176](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L176))

> An isomorphism is given by any equivalence of states that reindexes `lts₁` into `lts₂`.

```lean
def Iso.ofReindexEq {e : State₁ ≃ State₂} (h : reindex e lts₁ = lts₂) : lts₁ ≃lts lts₂
```

`Cslib.LTS.Iso.ofReindexEq_apply` (theorem, [line 181](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L181))

```lean
theorem Iso.ofReindexEq_apply {e : State₁ ≃ State₂} (h : reindex e lts₁ = lts₂) (s : State₁) :
    Iso.ofReindexEq h s = e s
```

`Cslib.LTS.Iso.reindex_eq` (theorem, [line 186](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L186))

> Reindexing along the underlying equivalence of an isomorphism `lts₁ ≃lts lts₂` gives
> `lts₂`.

```lean
theorem Iso.reindex_eq (e : lts₁ ≃lts lts₂) : reindex e.toEquiv lts₁ = lts₂
```

`Cslib.LTS.reindexIso` (definition, [line 191](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L191))

> An LTS is isomorphic to any of its reindexings.

```lean
def reindexIso (lts : LTS State₁ Label) (e : State₁ ≃ State₂) : lts ≃lts reindex e lts
```

`Cslib.LTS.reindexIso_apply` (theorem, [line 195](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L195))

```lean
theorem reindexIso_apply (lts : LTS State₁ Label) (e : State₁ ≃ State₂) (s : State₁) :
    lts.reindexIso e s = e s
```

`Cslib.LTS.reindexIso_toEquiv` (theorem, [line 199](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean#L199))

```lean
theorem reindexIso_toEquiv (lts : LTS State₁ Label) (e : State₁ ≃ State₂) :
    (lts.reindexIso e).toEquiv = e
```

## Depends on

- [Bisimulation and Bisimilarity](bisimulation.md)

## Sources

- [Cslib/Foundations/Semantics/LTS/Iso.lean at 131fe0f9](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Iso.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Foundations.Semantics.LTS.Iso.json)
