---
catalog: module
lean: Cslib.DistributedConsistency.isTrans_ar, Cslib.DistributedConsistency.so_iff_se_rb, Cslib.DistributedConsistency.so_le_rb, Cslib.DistributedConsistency.se_rval_eq_none, Cslib.DistributedConsistency.singleOrder_vis_ar_rval_ne_none, Cslib.DistributedConsistency.singleOrder_realTime_imp_readMyWrites, Cslib.DistributedConsistency.linearizability_imp_sequentialConsistency, Cslib.DistributedConsistency.readMyWrites_imp_hb_le_trans_vis, Cslib.DistributedConsistency.singleOrder_readMyWrites_imp_causalArbitration, Cslib.DistributedConsistency.causalVisibility_imp_readMyWrites, Cslib.DistributedConsistency.causalVisibility_imp_monotonicReads, Cslib.DistributedConsistency.causalVisibility_imp_noCircularCausality, Cslib.DistributedConsistency.singleOrder_readMyWrites_imp_causalVisibility, Cslib.DistributedConsistency.singleOrder_imp_eventualVisibility, Cslib.DistributedConsistency.sequentialConsistency_imp_causalConsistency, Cslib.DistributedConsistency.causalConsistency_imp_basicEventualConsistency
statement: formalized
proof: formalized
---

# Consistency hierarchy

`Cslib.Computability.Distributed.Consistency.Hierarchy`, in [Cslib/Computability/Distributed/Consistency/Hierarchy.lean](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/Consistency/Hierarchy.lean), by Ching-Tsun Chou.

> We prove a number of results about the various notions of consistency for replicated data types.
> In particular, we prove that:
>
>   Linearizability → SequentialConsistency → CausalConsistency → BasicEventualConsistency
>
> Our proofs follow closely the proofs of Lemma 5.1 and Proposition 5.1 of [Burckhardt2014].
>
> ## References
>
> * [*Principles of Eventual Consistency*][Burckhardt2014]

`Cslib.DistributedConsistency.isTrans_ar` (instance, [line 38](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/Consistency/Hierarchy.lean#L38))

```lean
instance isTrans_ar : IsTrans Event a.ar
```

`Cslib.DistributedConsistency.so_iff_se_rb` (lemma, [line 41](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/Consistency/Hierarchy.lean#L41))

```lean
lemma so_iff_se_rb (s : Session) (x y : Event) :
    a.so s x y ↔ a.se x = s ∧ a.se y = s ∧ a.rb x y
```

`Cslib.DistributedConsistency.so_le_rb` (lemma, [line 46](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/Consistency/Hierarchy.lean#L46))

```lean
lemma so_le_rb (s : Session) : a.so s ≤ a.rb
```

`Cslib.DistributedConsistency.se_rval_eq_none` (lemma, [line 50](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/Consistency/Hierarchy.lean#L50))

```lean
lemma se_rval_eq_none {s : Session} {x : Event} (h1 : a.se x = s) (h2 : a.rval x = none) :
    {y | a.se y = s} = {y | a.se y = s ∧ a.rb y x } ∪ {x}
```

`Cslib.DistributedConsistency.singleOrder_vis_ar_rval_ne_none` (lemma, [line 63](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/Consistency/Hierarchy.lean#L63))

```lean
lemma singleOrder_vis_ar_rval_ne_none (h : a.SingleOrder) (x y : Event) :
    (a.vis x y → a.ar x y) ∧ (a.ar x y → a.rval x ≠ none → a.vis x y)
```

`Cslib.DistributedConsistency.singleOrder_realTime_imp_readMyWrites` (lemma, [line 68](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/Consistency/Hierarchy.lean#L68))

```lean
lemma singleOrder_realTime_imp_readMyWrites
    (h1 : a.SingleOrder) (h2 : a.RealTime) : a.ReadMyWrites
```

`Cslib.DistributedConsistency.linearizability_imp_sequentialConsistency` (theorem, [line 75](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/Consistency/Hierarchy.lean#L75))

```lean
theorem linearizability_imp_sequentialConsistency
    (h : a.Linearizability d) : a.SequentialConsistency d
```

`Cslib.DistributedConsistency.readMyWrites_imp_hb_le_trans_vis` (lemma, [line 79](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/Consistency/Hierarchy.lean#L79))

```lean
lemma readMyWrites_imp_hb_le_trans_vis
    (h : a.ReadMyWrites) : a.hb ≤ TransGen a.vis
```

`Cslib.DistributedConsistency.singleOrder_readMyWrites_imp_causalArbitration` (lemma, [line 87](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/Consistency/Hierarchy.lean#L87))

```lean
lemma singleOrder_readMyWrites_imp_causalArbitration
    (h1 : a.SingleOrder) (h2 : a.ReadMyWrites) : a.CausalArbitration
```

`Cslib.DistributedConsistency.causalVisibility_imp_readMyWrites` (lemma, [line 98](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/Consistency/Hierarchy.lean#L98))

```lean
lemma causalVisibility_imp_readMyWrites
    (h : a.CausalVisibility) : a.ReadMyWrites
```

`Cslib.DistributedConsistency.causalVisibility_imp_monotonicReads` (lemma, [line 103](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/Consistency/Hierarchy.lean#L103))

```lean
lemma causalVisibility_imp_monotonicReads
    (h : a.CausalVisibility) : a.MonotonicReads
```

`Cslib.DistributedConsistency.causalVisibility_imp_noCircularCausality` (lemma, [line 108](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/Consistency/Hierarchy.lean#L108))

```lean
lemma causalVisibility_imp_noCircularCausality
    (h : a.CausalVisibility) : a.NoCircularCausality
```

`Cslib.DistributedConsistency.singleOrder_readMyWrites_imp_causalVisibility` (lemma, [line 112](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/Consistency/Hierarchy.lean#L112))

```lean
lemma singleOrder_readMyWrites_imp_causalVisibility
    (h1 : a.SingleOrder) (h2 : a.ReadMyWrites) : a.CausalVisibility
```

`Cslib.DistributedConsistency.singleOrder_imp_eventualVisibility` (lemma, [line 119](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/Consistency/Hierarchy.lean#L119))

```lean
lemma singleOrder_imp_eventualVisibility
    (h : a.SingleOrder) : a.EventualVisibility
```

`Cslib.DistributedConsistency.sequentialConsistency_imp_causalConsistency` (theorem, [line 141](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/Consistency/Hierarchy.lean#L141))

```lean
theorem sequentialConsistency_imp_causalConsistency
    (h : a.SequentialConsistency d) : a.CausalConsistency d
```

`Cslib.DistributedConsistency.causalConsistency_imp_basicEventualConsistency` (theorem, [line 146](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/Consistency/Hierarchy.lean#L146))

```lean
theorem causalConsistency_imp_basicEventualConsistency
    (h : a.CausalConsistency d) : a.BasicEventualConsistency d
```

## Depends on

- [Consistency specifications](specification.md)

## Proof depends on

- [Basic properties of relations](../../../foundations/relation/basic.md)

## Sources

- [Cslib/Computability/Distributed/Consistency/Hierarchy.lean at 131fe0f9](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/Consistency/Hierarchy.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Computability.Distributed.Consistency.Hierarchy.json)
