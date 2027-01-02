---
catalog: module
lean: Cslib.DetOneCounterNet, Cslib.DetOneCounterNet.toNatFLTS, Cslib.DetOneCounterNet.toIntFLTS, Cslib.DetOneCounterNet.reaching, Cslib.DetOneCounterNet.effect, Cslib.DetOneCounterNet.generalized_reaching_effect, Cslib.DetOneCounterNet.out_some_in_some, Cslib.DetOneCounterNet.in_none_out_none, Cslib.DetOneCounterNet.concat_reaching, Cslib.DetOneCounterNet.concat_effect, Cslib.DetOneCounterNet.mtr_valid_reaching, Cslib.DetOneCounterNet.mtr_valid_effect, Cslib.DetOneCounterNet.effect_bound, Cslib.DetOneCounterNet.monotonicity, Cslib.DetOneCounterNet.FinAcc, Cslib.DetOneCounterNet.FinAcc.accepts_valid
statement: formalized
proof: formalized
---

# Deterministic One Counter Net (DetOneCounterNet)

`Cslib.Computability.Automata.DetOneCounterNet.Basic`, in [Cslib/Computability/Automata/DetOneCounterNet/Basic.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/Basic.lean), by Ido Ram & Roi Tiefenbrunn.

> A Deterministic One Counter Net is an extension of `DA` where
> the transition function also provides updates to a counter.
>
> ## Motivation
> One Counter Nets is a model extending upon finite automata where configurations are
> objects within State × Nat, where that natural number is the `counter` of the run.
> Along the run, the counter is updated according to the update value provided by
> the transition function. A run is killed when a counter becomes negative.
>
> ## References
>
> * [Keya Prakash, K. S. Thejaswini
>   *On History-Deterministic One-Counter Nets*][Prakash2022]

`Cslib.DetOneCounterNet` (structure, [line 43](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/Basic.lean#L43))

> A Deterministic One Counter Net (DetOneCounterNet) for a type of states (`State`)
> and a type of transition Symbols (`Symbol`) consists of a labeled transition function (`tr`).
> Update values can either increment (+1), decrement (-1) or leave the counter unchanged (0).

```lean
structure DetOneCounterNet (State Symbol : Type*) where
  /-- The transition function. -/
  tr : State → Symbol → State × SignType
  /-- The initial state of the automaton. -/
  start : State
```

`Cslib.DetOneCounterNet.toNatFLTS` (definition, [line 59](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/Basic.lean#L59))

> One Counter configuration transition function.
> Implementation note: The motivation to use Option (State × Nat) is that we can safely represent
> a valid configuration as some (s,c) where c ≥ 0, so that after a step,
> we either reach a new valid configuration or an invalid configuration which kills the run (none).

```lean
def toNatFLTS (docn : DetOneCounterNet State Symbol) : FLTS (Option (State × Nat)) Symbol
```

`Cslib.DetOneCounterNet.toIntFLTS` (definition, [line 72](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/Basic.lean#L72))

> One Counter configuration transition function on integer count.
> This 'allows' for invalid runs.

```lean
def toIntFLTS (docn : DetOneCounterNet State Symbol) : FLTS (State × ℤ) Symbol
```

`Cslib.DetOneCounterNet.reaching` (definition, [line 83](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/Basic.lean#L83))

> The `reaching` of a list of Symbols is the resultant state reached as
> a result of these Symbols on the initial state.

```lean
def reaching (docn : DetOneCounterNet State Symbol) (q : State) (μs : List Symbol) : State
```

`Cslib.DetOneCounterNet.effect` (definition, [line 91](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/Basic.lean#L91))

> The `effect` of a list of Symbols is the overall change in the counter as
> a result of these Symbols on the initial state. This change can be negative.

```lean
def effect (docn : DetOneCounterNet State Symbol) (q : State) (μs : List Symbol) : ℤ
```

`Cslib.DetOneCounterNet.generalized_reaching_effect` (theorem, [line 97](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/Basic.lean#L97))

```lean
theorem generalized_reaching_effect (c : ℤ) (q : State) (μs : List Symbol)
    : docn.toIntFLTS.mtr (q, c) μs = (docn.reaching q μs, docn.effect q μs + c)
```

`Cslib.DetOneCounterNet.out_some_in_some` (theorem, [line 109](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/Basic.lean#L109))

> If the run ends with a valid configuration,
> then at no point in the run an invalid configuration was met.

```lean
theorem out_some_in_some
    {ocq : Option (State × Nat)} {μs : List Symbol} (h : (docn.toNatFLTS.mtr ocq μs).isSome)
    : ocq.isSome
```

`Cslib.DetOneCounterNet.in_none_out_none` (theorem, [line 118](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/Basic.lean#L118))

> For an invalid configuration, no run can recover into a valid configuration.

```lean
theorem in_none_out_none {μs : List Symbol} : docn.toNatFLTS.mtr none μs = none
```

`Cslib.DetOneCounterNet.concat_reaching` (theorem, [line 126](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/Basic.lean#L126))

```lean
theorem concat_reaching (q : State) (μs1 μs2 : List Symbol)
    : docn.reaching q (μs1 ++ μs2) = docn.reaching (docn.reaching q μs1) μs2
```

`Cslib.DetOneCounterNet.concat_effect` (theorem, [line 133](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/Basic.lean#L133))

> Effect on the concatenation is the addition of the effects

```lean
theorem concat_effect (q : State) (μs1 μs2 : List Symbol)
    : docn.effect q (μs1 ++ μs2) = docn.effect q μs1 + docn.effect (docn.reaching q μs1) μs2
```

`Cslib.DetOneCounterNet.mtr_valid_reaching` (theorem, [line 140](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/Basic.lean#L140))

> Valid DetOneCounterNet.mtr resulting configuration includes `reaching`

```lean
theorem mtr_valid_reaching
    {q q' : State} {c c' : Nat} {μs : List Symbol}
    (h : docn.toNatFLTS.mtr (some (q, c)) μs = some (q', c'))
    : docn.reaching q μs = q'
```

`Cslib.DetOneCounterNet.mtr_valid_effect` (theorem, [line 153](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/Basic.lean#L153))

> Valid DetOneCounterNet.mtr resulting configuration includes `effect`

```lean
theorem mtr_valid_effect
    {q q' : State} {c c' : Nat} {μs : List Symbol}
    (h : docn.toNatFLTS.mtr (some (q, c)) μs = some (q', c'))
    : c' = c + (docn.effect q μs)
```

`Cslib.DetOneCounterNet.effect_bound` (theorem, [line 166](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/Basic.lean#L166))

> In a valid run, the overall effect cannot be lower than the initial counter value

```lean
theorem effect_bound
    {q : State} {c : Nat} {μs : List Symbol} (h : (docn.toNatFLTS.mtr (some (q, c)) μs).isSome)
    : -c ≤ (docn.effect q μs)
```

`Cslib.DetOneCounterNet.monotonicity` (theorem, [line 175](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/Basic.lean#L175))

> A greater initial counter value cannot limit the validity of runs

```lean
theorem monotonicity
    {q q' : State} {c c' : Nat} {μs : List Symbol}
    (h : docn.toNatFLTS.mtr (some (q, c)) μs = some (q', c'))
    (d : Nat)
    : docn.toNatFLTS.mtr (some (q, c + d)) μs = some (q', c' + d)
```

`Cslib.DetOneCounterNet.FinAcc` (structure, [line 195](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/Basic.lean#L195))

> A deterministic one counter net that accepts finite strings (lists of symbols).

```lean
structure FinAcc (State Symbol : Type*) extends DetOneCounterNet State Symbol where
  /-- The set of accepting states. -/
  accept : Set State
```

`Cslib.DetOneCounterNet.FinAcc.accepts_valid` (theorem, [line 216](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/Basic.lean#L216))

```lean
theorem accepts_valid
    (docn : DetOneCounterNet.FinAcc State Symbol) (w : List Symbol) (wacc : Acceptor.Accepts docn w)
    : (docn.toNatFLTS.mtr (some (docn.start, 0)) w).isSome
```

## Depends on

- [Acceptor](../acceptors/acceptor.md)
- [Functional Labelled Transition System (FLTS)](../../../foundations/semantics/flts/basic.md)

## Sources

- [Cslib/Computability/Automata/DetOneCounterNet/Basic.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/DetOneCounterNet/Basic.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Computability.Automata.DetOneCounterNet.Basic.json)
