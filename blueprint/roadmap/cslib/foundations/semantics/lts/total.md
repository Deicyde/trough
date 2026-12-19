---
catalog: module
lean: Cslib.LTS.chooseFLTS, Cslib.LTS.Total.chooseFLTS, Cslib.LTS.chooseOmegaExecution, Cslib.LTS.Total.omegaExecution_exists, Cslib.LTS.Total.traces_eq_univ, Cslib.LTS.Total.extend_omegaExecution, Cslib.LTS.totalize, Cslib.LTS.totalize.instTotal, Cslib.LTS.totalize.nonsink_tr_iff, Cslib.LTS.totalize.nonsink_tr_sink_iff, Cslib.LTS.totalize.sink_tr_iff, Cslib.LTS.totalize.instDeterministic, Cslib.LTS.totalize.sink_mtr_iff, Cslib.LTS.totalize.no_sink_to_nonsink, Cslib.LTS.totalize.nonsink_mtr_iff
statement: formalized
proof: formalized
---

# Total LTS

`Cslib.Foundations.Semantics.LTS.Total`, in [Cslib/Foundations/Semantics/LTS/Total.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Total.lean), by Ching-Tsun Chou, Fabrizio Montesi.

> This file proves some theorems about total LTSs (`LTS.Total`), and
> defines a "totalize" construction that converts any LTS into a total LTS by adding a sink state.
> The construction only adds the missing transitions.

`Cslib.LTS.chooseFLTS` (definition, [line 29](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Total.lean#L29))

> Choose an FLTS that is a "sub-LTS" of a total LTS.

```lean
noncomputable def chooseFLTS (lts : LTS State Label) [h : lts.Total] : FLTS State Label
```

`Cslib.LTS.Total.chooseFLTS` (theorem, [line 33](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Total.lean#L33))

> The FLTS chosen by `chooseFLTS` always provides legal transitions.

```lean
theorem Total.chooseFLTS (lts : LTS State Label) [h : lts.Total] (s : State) (μ : Label) :
    lts.Tr s μ (lts.chooseFLTS.tr s μ)
```

`Cslib.LTS.chooseOmegaExecution` (definition, [line 39](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Total.lean#L39))

> `chooseOmegaExecution` builds an infinite execution of a total LTS from any starting state
> and over any infinite sequence of labels.

```lean
noncomputable def chooseOmegaExecution (lts : LTS State Label) [lts.Total]
    (s : State) (μs : ωSequence Label) : ℕ → State
```

`Cslib.LTS.Total.omegaExecution_exists` (theorem, [line 46](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Total.lean#L46))

> If a LTS is total, then there exists an infinite execution from any starting state and
> over any infinite sequence of labels.

```lean
theorem Total.omegaExecution_exists [h : lts.Total] (s : State) (μs : ωSequence Label) :
    ∃ ss, lts.OmegaExecution ss μs ∧ ss 0 = s
```

`Cslib.LTS.Total.traces_eq_univ` (theorem, [line 53](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Total.lean#L53))

> In a total LTS, every state has all traces.

```lean
theorem Total.traces_eq_univ [lts.Total] (s : State) : lts.traces s = Set.univ
```

`Cslib.LTS.Total.extend_omegaExecution` (theorem, [line 62](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Total.lean#L62))

> If a LTS is total, then any finite execution can be extended to an infinite execution,
> provided that the label type is inbabited.

```lean
theorem Total.extend_omegaExecution [Inhabited Label] [ht : lts.Total]
    {μl : List Label} {s s' : State} (hm : lts.MTr s μl s') :
    ∃ μs ss, lts.OmegaExecution ss (μl ++ω μs) ∧ ss 0 = s ∧ ss μl.length = s'
```

`Cslib.LTS.totalize` (definition, [line 70](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Total.lean#L70))

> `totalize` constructs a total LTS from any given LTS by adding a sink state (`none`).

```lean
def totalize (lts : LTS State Label) : LTS (Option State) Label
```

`Cslib.LTS.totalize.instTotal` (instance, [line 80](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Total.lean#L80))

> The LTS constructed by `totalize` is indeed total.

```lean
instance instTotal : lts.totalize.Total
```

`Cslib.LTS.totalize.nonsink_tr_iff` (theorem, [line 88](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Total.lean#L88))

> In `totalize`, the transitions between non-sink states correspond exactly to
> the transitions in the original LTS.

```lean
theorem nonsink_tr_iff {μ : Label} {s s' : State} :
    lts.totalize.Tr (some s) μ (some s') ↔ lts.Tr s μ s'
```

`Cslib.LTS.totalize.nonsink_tr_sink_iff` (theorem, [line 94](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Total.lean#L94))

> In `totalize`, a non-sink state moves to the sink exactly when it has no derivative for the
> label.

```lean
theorem nonsink_tr_sink_iff {s : State} {μ : Label} :
    lts.totalize.Tr (some s) μ none ↔ ¬lts.HasOutLabel s μ
```

`Cslib.LTS.totalize.sink_tr_iff` (theorem, [line 99](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Total.lean#L99))

> In `totalize`, the only derivative of the sink is the sink itself.

```lean
theorem sink_tr_iff {μ : Label} {s' : Option State} : lts.totalize.Tr none μ s' ↔ s' = none
```

`Cslib.LTS.totalize.instDeterministic` (instance, [line 106](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Total.lean#L106))

> `totalize` preserves determinism.
>
> Together with `instTotal`, this implies that if an LTS is deterministic, then `lts.totalize` is
> `Functional`.

```lean
instance instDeterministic [lts.Deterministic] : lts.totalize.Deterministic
```

`Cslib.LTS.totalize.sink_mtr_iff` (theorem, [line 112](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Total.lean#L112))

> In `totalize`, the sink cannot be left.

```lean
theorem sink_mtr_iff {μs : List Label} {s' : Option State} :
    lts.totalize.MTr none μs s' ↔ s' = none
```

`Cslib.LTS.totalize.no_sink_to_nonsink` (theorem, [line 117](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Total.lean#L117))

> In `totalize`, there is no finite execution from the sink state to any non-sink state.

```lean
theorem no_sink_to_nonsink {μs : List Label} {s' : State} :
    ¬ lts.totalize.MTr none μs (some s')
```

`Cslib.LTS.totalize.nonsink_mtr_iff` (theorem, [line 124](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Total.lean#L124))

> In `totalize`, the multistep transitions between non-sink states correspond exactly to
> the multistep transitions in the original LTS.

```lean
theorem nonsink_mtr_iff {μs : List Label} {s s' : State} :
    lts.totalize.MTr (some s) μs (some s') ↔ lts.MTr s μs s'
```

## Depends on

- [Functional Labelled Transition System (FLTS)](../flts/basic.md)
- [Infinite executions of LTS](omegaexecution.md)

## Sources

- [Cslib/Foundations/Semantics/LTS/Total.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Semantics/LTS/Total.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Foundations.Semantics.LTS.Total.json)
