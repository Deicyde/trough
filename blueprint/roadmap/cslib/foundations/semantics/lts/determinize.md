---
catalog: module
lean: Cslib.LTS.determinize, Cslib.LTS.determinize_tr, Cslib.LTS.determinize_hasOutLabel_iff_nonempty, Cslib.LTS.determinize.instDeterministic, Cslib.LTS.determinizeTotalizeIso, Cslib.LTS.determinizeTotalizeIso_none, Cslib.LTS.determinizeTotalizeIso_some, Cslib.LTS.determinizeTotalizeIso_chooseFLTS_tr, Cslib.LTS.determinize_mTr, Cslib.LTS.determinize_traces, Cslib.LTS.determinize_traces_singleton, Cslib.LTS.determinize_bisimilarity_iff, Cslib.LTS.Deterministic.bisimilarity_determinize_singleton, Cslib.LTS.isSimulation_mem_determinize, Cslib.LTS.similarity_determinize_of_mem, Cslib.LTS.similarity_determinize_singleton, Cslib.LTS.IsSimulation.determinize, Cslib.LTS.IsBisimulation.determinize
statement: formalized
proof: formalized
---

# Determinisation of LTSs

`Cslib.Foundations.Semantics.LTS.Determinize`, in [Cslib/Foundations/Semantics/LTS/Determinize.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean), by Fabrizio Montesi.

> `LTS.determinize` applies the subset construction over nonempty sets of states: it is
> deterministic, but not total.

`Cslib.LTS.determinize` (definition, [line 31](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean#L31))

> The determinisation of an LTS using the subset construction. Its states are the nonempty sets of
> states of `lts`, and a set `S` moves along `μ` to its image `lts.setImage S μ`, whenever this image
> is nonempty.

```lean
def determinize (lts : LTS State Label) : LTS {S : Set State // S.Nonempty} Label
```

`Cslib.LTS.determinize_tr` (theorem, [line 35](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean#L35))

```lean
theorem determinize_tr {S S' : {S : Set State // S.Nonempty}} {μ : Label} :
    lts.determinize.Tr S μ S' ↔ lts.setImage S μ = S'
```

`Cslib.LTS.determinize_hasOutLabel_iff_nonempty` (theorem, [line 40](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean#L40))

> A nonempty set of states has a `μ`-derivative in the determinisation of an LTS exactly when its
> `μ`-image is nonempty.

```lean
theorem determinize_hasOutLabel_iff_nonempty {S : {S : Set State // S.Nonempty}} {μ : Label} :
    lts.determinize.HasOutLabel S μ ↔ (lts.setImage S μ).Nonempty
```

`Cslib.LTS.determinize.instDeterministic` (instance, [line 45](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean#L45))

> Determinisations are deterministic.

```lean
instance determinize.instDeterministic : lts.determinize.Deterministic
```

`Cslib.LTS.determinizeTotalizeIso` (definition, [line 50](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean#L50))

> Totalising the determinisation of an LTS gives the subset construction, by identifying the
> sink with the empty set.

```lean
noncomputable def determinizeTotalizeIso (lts : LTS State Label) :
    lts.determinize.totalize ≃lts lts.toSubsetLTS
```

`Cslib.LTS.determinizeTotalizeIso_none` (theorem, [line 61](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean#L61))

```lean
theorem determinizeTotalizeIso_none : lts.determinizeTotalizeIso none = ∅
```

`Cslib.LTS.determinizeTotalizeIso_some` (theorem, [line 64](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean#L64))

```lean
theorem determinizeTotalizeIso_some (S : {S : Set State // S.Nonempty}) :
    lts.determinizeTotalizeIso (some S) = S
```

`Cslib.LTS.determinizeTotalizeIso_chooseFLTS_tr` (theorem, [line 69](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean#L69))

> Through `determinizeTotalizeIso`, the transition function chosen for the totalised
> determinisation is the functional subset construction.

```lean
theorem determinizeTotalizeIso_chooseFLTS_tr (s : Option {S : Set State // S.Nonempty})
    (μ : Label) :
    lts.determinizeTotalizeIso (lts.determinize.totalize.chooseFLTS.tr s μ) =
      lts.toSubsetFLTS.tr (lts.determinizeTotalizeIso s) μ
```

`Cslib.LTS.determinize_mTr` (theorem, [line 77](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean#L77))

> The multistep transitions of a determinisation correspond to multistep images.

```lean
theorem determinize_mTr {S S' : {S : Set State // S.Nonempty}} {μs : List Label} :
    lts.determinize.MTr S μs S' ↔ lts.setImageMultistep S μs = S'
```

`Cslib.LTS.determinize_traces` (theorem, [line 83](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean#L83))

> The traces of a state in a determinisation are the traces of its members.

```lean
theorem determinize_traces (S : {S : Set State // S.Nonempty}) :
    lts.determinize.traces S = ⋃ s ∈ S.val, lts.traces s
```

`Cslib.LTS.determinize_traces_singleton` (theorem, [line 94](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean#L94))

> Determinisation preserves the traces of each state, seen as a singleton.

```lean
theorem determinize_traces_singleton (s : State) : lts.determinize.traces {s} = lts.traces s
```

`Cslib.LTS.determinize_bisimilarity_iff` (theorem, [line 99](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean#L99))

> Two nonempty sets of states are bisimilar in the determinisations exactly when their members
> have the same traces altogether.

```lean
theorem determinize_bisimilarity_iff {S₁ : {S : Set State₁ // S.Nonempty}}
    {S₂ : {S : Set State₂ // S.Nonempty}} :
    S₁ ~[lts₁.determinize,lts₂.determinize] S₂ ↔
      ⋃ s₁ ∈ S₁.val, lts₁.traces s₁ = ⋃ s₂ ∈ S₂.val, lts₂.traces s₂
```

`Cslib.LTS.Deterministic.bisimilarity_determinize_singleton` (theorem, [line 107](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean#L107))

> In a deterministic LTS, every state is bisimilar to its singleton in the determinisation.

```lean
theorem Deterministic.bisimilarity_determinize_singleton [lts.Deterministic] (s : State) :
    s ~[lts,lts.determinize] {s}
```

`Cslib.LTS.isSimulation_mem_determinize` (theorem, [line 112](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean#L112))

> Under determinisation, membership is a simulation.

```lean
theorem isSimulation_mem_determinize :
    IsSimulation lts lts.determinize (fun s S => s ∈ S.val)
```

`Cslib.LTS.similarity_determinize_of_mem` (theorem, [line 119](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean#L119))

> Every state is simulated by any nonempty set of states that contains it.

```lean
theorem similarity_determinize_of_mem {s : State} {S : {S : Set State // S.Nonempty}}
    (h : s ∈ S.val) : s ≤[lts,lts.determinize] S
```

`Cslib.LTS.similarity_determinize_singleton` (theorem, [line 124](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean#L124))

> Every state is simulated by its singleton in the determinisation.

```lean
theorem similarity_determinize_singleton (s : State) : s ≤[lts,lts.determinize] {s}
```

`Cslib.LTS.IsSimulation.determinize` (theorem, [line 130](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean#L130))

> Determinisation transports simulations: if `r` is a simulation, then so is its lifting to
> nonempty sets of states, which relates `S₁` and `S₂` when every member of `S₁` is related to some
> member of `S₂`.

```lean
theorem IsSimulation.determinize {r : State₁ → State₂ → Prop} (h : IsSimulation lts₁ lts₂ r) :
    IsSimulation lts₁.determinize lts₂.determinize
      fun S₁ S₂ => ∀ s₁ ∈ S₁.val, ∃ s₂ ∈ S₂.val, r s₁ s₂
```

`Cslib.LTS.IsBisimulation.determinize` (theorem, [line 143](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean#L143))

> Determinisation transports bisimulations: if `r` is a bisimulation, then so is its lifting to
> nonempty sets of states, which relates `S₁` and `S₂` when every member of `S₁` is related to some
> member of `S₂` and vice versa.

```lean
theorem IsBisimulation.determinize {r : State₁ → State₂ → Prop}
    (h : IsBisimulation lts₁ lts₂ r) :
    IsBisimulation lts₁.determinize lts₂.determinize fun S₁ S₂ =>
      (∀ s₁ ∈ S₁.val, ∃ s₂ ∈ S₂.val, r s₁ s₂) ∧ ∀ s₂ ∈ S₂.val, ∃ s₁ ∈ S₁.val, r s₁ s₂
```

## Depends on

- [Nonempty sets](../../data/set/nonempty.md)
- [Converting from `LTS` to `FLTS`](../flts/ltstoflts.md)
- [Isomorphisms of LTSs](iso.md)

## Sources

- [Cslib/Foundations/Semantics/LTS/Determinize.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Determinize.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Foundations.Semantics.LTS.Determinize.json)
