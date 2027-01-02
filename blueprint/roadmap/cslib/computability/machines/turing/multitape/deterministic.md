---
catalog: module
lean: Turing.MultiTapeNTM.IsDeterministic, Turing.MultiTapeTM, Turing.MultiTapeTM.tr, Turing.MultiTapeTM.tr_iff, Turing.MultiTapeTM.ofTr, Turing.MultiTapeTM.q₀_ofTr, Turing.MultiTapeTM.tr_ofTr, Turing.MultiTapeTM.adaptedTr, Turing.MultiTapeTM.adapt, Turing.MultiTapeTM.follows_adapt, Turing.MultiTapeTM.combine, Turing.MultiTapeTM.handOver, Turing.MultiTapeTM.handOver_some, Turing.MultiTapeTM.handOver_none, Turing.MultiTapeTM.follows_combine_left, Turing.MultiTapeTM.follows_combine_right, Turing.MultiTapeTM.combineLeftHom, Turing.MultiTapeTM.combineRightHom, Turing.MultiTapeTM.step, Turing.MultiTapeTM.step_iff, Turing.MultiTapeTM.mem_stepRel_iff, Turing.MultiTapeTM.step_of_state, Turing.MultiTapeTM.step_inputPos_of_state, Turing.MultiTapeTM.step_workTapes_of_state, Turing.MultiTapeTM.step_workTapePos_of_state, Turing.MultiTapeTM.step_of_halt, Turing.MultiTapeNTM.RunPath.ofDeterministic, Turing.MultiTapeNTM.RunPath.eq_ofDeterministic, Turing.MultiTapeNTM.ComputationPath.ofDeterministic, Turing.MultiTapeNTM.ComputationPath.eq_ofDeterministic, Turing.MultiTapeNTM.RunPath.eq_take, Turing.MultiTapeNTM.ComputationPath.spaceUsedByTape_le_of_space_le, Turing.MultiTapeTM.runFrom, Turing.MultiTapeTM.runPath_apply_eq_runFrom, Turing.MultiTapeTM.runPath_last_eq_runFrom, Turing.MultiTapeTM.computationPath_last_eq_runFrom, Turing.MultiTapeTM.runFrom_eq_of_halt, Turing.MultiTapeTM.runsInTime_of_halted, Turing.MultiTapeTM.inputPos_runFrom_le, Turing.MultiTapeTM.inputPos_last_runPath_le, Turing.MultiTapeTM.Computes, Turing.MultiTapeTM.ComputesInTimeAndSpace, Turing.MultiTapeTM.ComputesInTimeAndSpace.mono, Turing.MultiTapeTM.computesInTimeAndSpace_iff_exists_runPath, Turing.MultiTapeTM.ComputesFunInTimeAndSpace, Turing.MultiTapeTM.ComputesFunInTimeAndSpace.mono, Turing.MultiTapeTM.ComputableInTimeAndSpace, Turing.MultiTapeTM.ComputableInTimeAndSpaceOfLength, Turing.MultiTapeTM.ComputableInTimeAndSpace.mono, Turing.MultiTapeTM.indicator, Turing.MultiTapeTM.DecidableInTimeAndSpace, Turing.MultiTapeTM.not_halts_of_repeat_nonhalt
statement: formalized
proof: formalized
---

# Deterministic Multi-Tape Turing Machines

`Cslib.Computability.Machines.Turing.MultiTape.Deterministic`, in [Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean), by Christian Reitwiessner, Samuel Schlesinger, Aviv Bar Natan.

> A deterministic Turing machine is a nondeterministic machine whose transition relation has exactly
> one action for every combination of state and symbols read. From the transition relation it derives
> a transition function `tr` and a function `step` which maps each configuration to its unique
> successor configuration (a halted configuration maps to itself).
>
> The design choices for configurations and actions are documented in
> `Cslib.Computability.Machines.Turing.MultiTape.Configuration`.
>
> ## Important Declarations
>
> We define a number of structures and concepts related to multi-tape Turing machine computation:
>
> * `MultiTapeNTM.IsDeterministic`: the transition relation relates every state and tuple of read
>     symbols to exactly one action
> * `MultiTapeTM`: the TM itself
> * `tr`, `ofTr`: the derived transition function and construction from a function
> * `adapt`: the machine run through an adapter
> * `combine`: two machines on the same tapes combined into one
> * `step`, `runFrom`: the successor configuration and iteration of this function
> * `MultiTapeNTM.RunPath.ofDeterministic`, `MultiTapeNTM.ComputationPath.ofDeterministic`:
>     paths of a given length from an arbitrary or initial configuration
> * `Computes`: the machine halts with the given output on an input
> * `ComputesInTimeAndSpace`: the machine produces an output within the shared resource bounds
> * `ComputesFunInTimeAndSpace`: function computation with the shared time and space bounds
> * `ComputableInTimeAndSpace`: such a machine exists with binary alphabet and finitely many states.
> * `ComputableInTimeAndSpaceOfLength`: the specialization to bounds on encoded input length.
> * `DecidableInTimeAndSpace`: a proof that a TM decides a language within a certain time
>     and space bound.

`Turing.MultiTapeNTM.IsDeterministic` (definition, [line 55](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L55))

> Every state and tuple of read symbols is related to exactly one action by `ntm`'s transition
> relation.

```lean
def MultiTapeNTM.IsDeterministic (ntm : MultiTapeNTM k Symbol State) : Prop
```

`Turing.MultiTapeTM` (structure, [line 65](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L65))

> A multi-tape Turing machine with `k` work tapes over the alphabet of `Option Symbol` (where `none`
> is the blank tape symbol). Note that it is not required that `Symbol` or `State` are finite
> to keep the definition more general. The restriction will be introduced once we start talking about
> computability by Turing machines in general.

```lean
structure MultiTapeTM (k : ℕ) (Symbol State : Type*)
    extends MultiTapeNTM k Symbol State where
  /-- Every state and tuple of read symbols is related to exactly one action by the transition
  relation. -/
  deterministic : toMultiTapeNTM.IsDeterministic
```

`Turing.MultiTapeTM.tr` (definition, [line 79](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L79))

> The unique action related to the given state and read symbols by `Tr`.

```lean
noncomputable def tr (tm : MultiTapeTM k Symbol State) (q : State) (input : Option Symbol)
    (work : Fin k → Option Symbol) : Action k Symbol State
```

`Turing.MultiTapeTM.tr_iff` (lemma, [line 85](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L85))

> `Tr` relates a state and read symbols to an action exactly when `tr` returns that action.

```lean
lemma tr_iff {q : State} {input : Option Symbol} {work : Fin k → Option Symbol}
    {action : Action k Symbol State} : tm.Tr q input work action ↔ tm.tr q input work = action
```

`Turing.MultiTapeTM.ofTr` (definition, [line 91](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L91))

> Construct a deterministic machine from an initial state and transition function.

```lean
def ofTr (q₀ : State)
    (tr : State → Option Symbol → (Fin k → Option Symbol) → Action k Symbol State) :
    MultiTapeTM k Symbol State
```

`Turing.MultiTapeTM.q₀_ofTr` (lemma, [line 100](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L100))

> The initial state of `ofTr` is the supplied one.

```lean
lemma q₀_ofTr (q₀ : State)
    (tr : State → Option Symbol → (Fin k → Option Symbol) → Action k Symbol State) :
    (ofTr q₀ tr).q₀ = q₀
```

`Turing.MultiTapeTM.tr_ofTr` (lemma, [line 107](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L107))

> Extracting the transition of `ofTr` recovers the supplied function.

```lean
lemma tr_ofTr (q₀ : State)
    (tr : State → Option Symbol → (Fin k → Option Symbol) → Action k Symbol State)
    (q : State) (input : Option Symbol) (work : Fin k → Option Symbol) :
    (ofTr q₀ tr).tr q input work = tr q input work
```

`Turing.MultiTapeTM.adaptedTr` (definition, [line 115](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L115))

> The transitions of `tm` performed through `adapter`: it reads what `tm` reads through `adapter`
> and performs the adaptation of the action of `tm`.

```lean
noncomputable def adaptedTr {k' : ℕ} {State' : Type*} (tm : MultiTapeTM k Symbol State)
    (adapter : MultiTapeNTM.Adapter k k' Symbol State State') (q : State) (inp : Option Symbol)
    (work : Fin k' → Option Symbol) : Action k' Symbol State'
```

`Turing.MultiTapeTM.adapt` (definition, [line 125](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L125))

> `tm` run through `adapter`, a `MultiTapeNTM.Adapter`: the adapter computes what `tm` reads
> from the symbols under the heads of the new machine, and gives the action of the new machine
> performing each action of `tm`. In state `q`, `tm.adapt adapter` performs the adaptation of the
> action of `tm` in `q` on what the adapter reads.

```lean
noncomputable def adapt {k' : ℕ} (tm : MultiTapeTM k Symbol State)
    (adapter : MultiTapeNTM.Adapter k k' Symbol State State) : MultiTapeTM k' Symbol State
```

`Turing.MultiTapeTM.follows_adapt` (lemma, [line 130](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L130))

> `tm.adapt adapter` follows `tm`.

```lean
lemma follows_adapt {k' : ℕ} {adapter : MultiTapeNTM.Adapter k k' Symbol State State} :
    (tm.adapt adapter).Follows tm id adapter
```

`Turing.MultiTapeTM.combine` (definition, [line 138](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L138))

> `tm₀` and `tm₁` combined into one machine on their shared tapes, which starts in `q₀`: in a
> state `inl q` it performs the transition of `tm₀` in `q`, and in `inr q` that of `tm₁`. The maps
> `next₀` and `next₁` say where the steps of each machine lead: within the same machine, to the other
> machine, or to halting.

```lean
noncomputable def combine {State₀ State₁ : Type*} (tm₀ : MultiTapeTM k Symbol State₀)
    (tm₁ : MultiTapeTM k Symbol State₁) (next₀ : Option State₀ → Option (State₀ ⊕ State₁))
    (next₁ : Option State₁ → Option (State₀ ⊕ State₁)) (q₀ : State₀ ⊕ State₁) :
    MultiTapeTM k Symbol (State₀ ⊕ State₁)
```

`Turing.MultiTapeTM.handOver` (definition, [line 146](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L146))

> Where the steps of a first machine lead when it runs in its own states: halting hands over to
> the second machine in its state `q₁`.

```lean
def handOver {State₀ State₁ : Type*} (q₁ : State₁) (state : Option State₀) :
    Option (State₀ ⊕ State₁)
```

`Turing.MultiTapeTM.handOver_some` (lemma, [line 150](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L150))

```lean
lemma handOver_some {State₀ State₁ : Type*} (q₁ : State₁) (q : State₀) :
    handOver q₁ (some q) = some (.inl q)
```

`Turing.MultiTapeTM.handOver_none` (lemma, [line 153](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L153))

```lean
lemma handOver_none {State₀ State₁ : Type*} (q₁ : State₁) :
    handOver (State₀ := State₀) q₁ none = some (.inr q₁)
```

`Turing.MultiTapeTM.follows_combine_left` (lemma, [line 163](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L163))

> In its states `inl q`, the combined machine follows `tm₀`, its steps leading along `next₀`.

```lean
lemma follows_combine_left : (combine tm₀ tm₁ next₀ next₁ q₀).Follows tm₀ .inl (.mapState next₀)
```

`Turing.MultiTapeTM.follows_combine_right` (lemma, [line 167](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L167))

> In its states `inr q`, the combined machine follows `tm₁`, its steps leading along `next₁`.

```lean
lemma follows_combine_right : (combine tm₀ tm₁ next₀ next₁ q₀).Follows tm₁ .inr (.mapState next₁)
```

`Turing.MultiTapeTM.combineLeftHom` (definition, [line 174](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L174))

> If `next₀` keeps the live states of `tm₀` in `tm₀`, the combined machine mirrors the running
> steps of `tm₀`, its states relabeled along `next₀`. The target is `SetRel.id ∪ stepRel` because a
> halted configuration of `tm₀` may become a running configuration of the combined machine.

```lean
noncomputable def combineLeftHom {input : List Symbol} (h : ∀ q, next₀ (some q) = some (.inl q)) :
    (tm₀.stepRel input).Hom (SetRel.id ∪ (combine tm₀ tm₁ next₀ next₁ q₀).stepRel input)
```

`Turing.MultiTapeTM.combineRightHom` (definition, [line 181](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L181))

> If the steps of `tm₁` stay in `tm₁`, the combined machine mirrors them.

```lean
noncomputable def combineRightHom {input : List Symbol} :
    (tm₁.stepRel input).Hom ((combine tm₀ tm₁ next₀ (Option.map .inr) q₀).stepRel input)
```

> ## Stepping a Turing Machine
>
> The step function lets the machine transition from one configuration to the next, and `runFrom`
> gives the configuration reached after a number of steps. Configurations themselves are defined in
> `Cslib.Computability.Machines.Turing.MultiTape.Configuration`.

`Turing.MultiTapeTM.step` (definition, [line 202](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L202))

> The unique successor configuration related to `cfg` by the inherited step relation.

```lean
noncomputable def step (cfg : Cfg k Symbol State input) : Cfg k Symbol State input
```

`Turing.MultiTapeTM.step_iff` (lemma, [line 207](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L207))

> `Step` relates `c` to `c'` exactly when `step c = c'`.

```lean
lemma step_iff {c c' : Cfg k Symbol State input} : tm.Step c c' ↔ tm.step c = c'
```

`Turing.MultiTapeTM.mem_stepRel_iff` (lemma, [line 212](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L212))

> `stepRel` relates `c` to `c'` exactly when `step c = c'`.

```lean
lemma mem_stepRel_iff {c c' : Cfg k Symbol State input} :
    (c, c') ∈ tm.stepRel input ↔ tm.step c = c'
```

`Turing.MultiTapeTM.step_of_state` (lemma, [line 217](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L217))

> A running configuration takes the action selected by the transition function.

```lean
lemma step_of_state {cfg : Cfg k Symbol State input} {q : State} (h : cfg.state = some q) :
    tm.step cfg = (tm.tr q cfg.inputSymbol cfg.workTapeSymbols).apply cfg
```

`Turing.MultiTapeTM.step_inputPos_of_state` (lemma, [line 223](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L223))

> The input head after a live step.

```lean
public lemma step_inputPos_of_state {cfg : Cfg k Symbol State input} {q : State}
    (h : cfg.state = some q) :
    (tm.step cfg).inputPos =
      moveInputPos cfg.inputPos (tm.tr q cfg.inputSymbol cfg.workTapeSymbols).inputTape
```

`Turing.MultiTapeTM.step_workTapes_of_state` (lemma, [line 230](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L230))

> A work tape after a live step.

```lean
public lemma step_workTapes_of_state {cfg : Cfg k Symbol State input} {q : State}
    (h : cfg.state = some q) (i : Fin k) :
    (tm.step cfg).workTapes i =
      match (tm.tr q cfg.inputSymbol cfg.workTapeSymbols).workTapes i |>.1 with
      | none => cfg.workTapes i
      | some s => Function.update (cfg.workTapes i) (cfg.workTapePos i) s
```

`Turing.MultiTapeTM.step_workTapePos_of_state` (lemma, [line 240](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L240))

> A work tape head after a live step.

```lean
public lemma step_workTapePos_of_state {cfg : Cfg k Symbol State input} {q : State}
    (h : cfg.state = some q) (i : Fin k) :
    (tm.step cfg).workTapePos i =
      cfg.workTapePos i + ((tm.tr q cfg.inputSymbol cfg.workTapeSymbols).workTapes i).2
```

`Turing.MultiTapeTM.step_of_halt` (lemma, [line 248](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L248))

```lean
lemma step_of_halt {cfg : Cfg k Symbol State input} (h : cfg.state = none) :
    tm.step cfg = cfg
```

`Turing.MultiTapeNTM.RunPath.ofDeterministic` (definition, [line 259](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L259))

> The path of the first `t` steps from `cfg`.

```lean
noncomputable def RunPath.ofDeterministic (tm : MultiTapeTM k Symbol State)
    (cfg : Cfg k Symbol State input) (t : ℕ) : tm.RunPath input
```

`Turing.MultiTapeNTM.RunPath.eq_ofDeterministic` (lemma, [line 266](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L266))

> Every deterministic run path is the canonical path from its head for its duration.

```lean
lemma RunPath.eq_ofDeterministic (p : tm.RunPath input) :
    p = .ofDeterministic tm p.head p.time
```

`Turing.MultiTapeNTM.ComputationPath.ofDeterministic` (definition, [line 275](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L275))

> The path of the first `t` steps on `input`, starting at the initial configuration.

```lean
noncomputable def ComputationPath.ofDeterministic (tm : MultiTapeTM k Symbol State)
    (input : List Symbol) (t : ℕ) : tm.ComputationPath input
```

`Turing.MultiTapeNTM.ComputationPath.eq_ofDeterministic` (lemma, [line 280](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L280))

> Every deterministic computation path is the canonical path for its duration.

```lean
lemma ComputationPath.eq_ofDeterministic (p : tm.ComputationPath input) :
    p = .ofDeterministic tm input p.time
```

`Turing.MultiTapeNTM.RunPath.eq_take` (lemma, [line 288](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L288))

> Deterministic run paths from the same configuration are prefixes of one another: the shorter one
> is the longer one, cut at its length.

```lean
lemma RunPath.eq_take {p q : tm.RunPath input} (hhead : p.head = q.head) (h : p.length ≤ q.length) :
    p = q.take ⟨p.length, Nat.lt_succ_of_le h⟩
```

`Turing.MultiTapeNTM.ComputationPath.spaceUsedByTape_le_of_space_le` (lemma, [line 296](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L296))

> The computation paths of a deterministic machine are prefixes of one another, so a path visiting
> at most as many cells as another visits at most as many on each tape.

```lean
lemma ComputationPath.spaceUsedByTape_le_of_space_le (p : tm.ComputationPath input)
    {q : tm.ComputationPath input} (h : p.space ≤ q.space) :
    p.spaceUsedByTape ≤ q.spaceUsedByTape
```

`Turing.MultiTapeTM.runFrom` (definition, [line 320](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L320))

> The configuration reached by running the Turing machine for `t` steps from `cfg`.
> If the Turing machine halts, it will stay at the halting configuration.

```lean
noncomputable def runFrom (cfg : Cfg k Symbol State input) (t : ℕ) : Cfg k Symbol State input
```

`Turing.MultiTapeTM.runPath_apply_eq_runFrom` (lemma, [line 324](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L324))

> Every path of a deterministic machine follows its iterated step function.

```lean
lemma runPath_apply_eq_runFrom (p : tm.RunPath input) (i : Fin (p.length + 1)) :
    p i = tm.runFrom p.head i
```

`Turing.MultiTapeTM.runPath_last_eq_runFrom` (lemma, [line 331](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L331))

> Every path of a deterministic machine ends at the iterate given by its length.

```lean
lemma runPath_last_eq_runFrom (p : tm.RunPath input) : p.last = tm.runFrom p.head p.length
```

`Turing.MultiTapeTM.computationPath_last_eq_runFrom` (lemma, [line 335](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L335))

> A deterministic computation ends at the corresponding iterate.

```lean
lemma computationPath_last_eq_runFrom (p : tm.ComputationPath input) :
    p.last = tm.runFrom (tm.initCfg input) p.time
```

`Turing.MultiTapeTM.runFrom_eq_of_halt` (lemma, [line 341](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L341))

> Nothing changes after the machine has halted.

```lean
lemma runFrom_eq_of_halt
    (tm : MultiTapeTM k Symbol State)
    (cfg : Cfg k Symbol State input) {τ t : ℕ} (hle : τ ≤ t)
    (hhalt : (tm.runFrom cfg τ).state = none) :
    tm.runFrom cfg t = tm.runFrom cfg τ
```

`Turing.MultiTapeTM.runsInTime_of_halted` (lemma, [line 350](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L350))

> A deterministic machine halted after `t` steps satisfies the shared time bound.

```lean
lemma runsInTime_of_halted {input : List Symbol} {t : ℕ}
    (h : (tm.runFrom (tm.initCfg input) t).Halted) : tm.RunsInTime input t
```

`Turing.MultiTapeTM.inputPos_runFrom_le` (lemma, [line 357](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L357))

> In `t` steps the input head moves at most `t` positions to the right.

```lean
lemma inputPos_runFrom_le (tm : MultiTapeTM k Symbol State)
    (cfg : Cfg k Symbol State input) (t : ℕ) :
    ((tm.runFrom cfg t).inputPos : ℕ) ≤ (cfg.inputPos : ℕ) + t
```

`Turing.MultiTapeTM.inputPos_last_runPath_le` (lemma, [line 375](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L375))

> Along a run path the input head moves at most one position to the right per step.

```lean
lemma inputPos_last_runPath_le (p : tm.RunPath input) :
    (p.last.inputPos : ℕ) ≤ (p.head.inputPos : ℕ) + p.length
```

`Turing.MultiTapeTM.Computes` (definition, [line 381](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L381))

> The machine eventually halts on `input` with the given `output`.

```lean
def Computes (tm : MultiTapeTM k Symbol State) (input output : List Symbol) : Prop
```

`Turing.MultiTapeTM.ComputesInTimeAndSpace` (definition, [line 386](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L386))

> The machine computes `output` from `input` within the shared time and space bounds.

```lean
def ComputesInTimeAndSpace (tm : MultiTapeTM k Symbol State)
    (input output : List Symbol) (t s : ℕ) : Prop
```

`Turing.MultiTapeTM.ComputesInTimeAndSpace.mono` (theorem, [line 391](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L391))

> The time and space bounds of a computation can be weakened independently.

```lean
theorem ComputesInTimeAndSpace.mono {output : List Symbol} {t s t' s' : ℕ}
    (h : tm.ComputesInTimeAndSpace input output t s) (ht : t ≤ t') (hs : s ≤ s') :
    tm.ComputesInTimeAndSpace input output t' s'
```

`Turing.MultiTapeTM.computesInTimeAndSpace_iff_exists_runPath` (theorem, [line 398](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L398))

> A deterministic computation satisfies time and space bounds exactly when it has a halted
> run path with those bounds and the required output.

```lean
theorem computesInTimeAndSpace_iff_exists_runPath {output : List Symbol} {t s : ℕ} :
    tm.ComputesInTimeAndSpace input output t s ↔
      ∃ p : tm.RunPath input, p.head = tm.initCfg input ∧ p.last.Halted ∧
        p.last.output = output ∧ p.length ≤ t ∧ p.space ≤ s
```

`Turing.MultiTapeTM.ComputesFunInTimeAndSpace` (definition, [line 426](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L426))

> The machine computes `f` relative to given encodings within the given time and space bounds.

```lean
def ComputesFunInTimeAndSpace {α β : Type*} (tm : MultiTapeTM k Symbol State)
    (encIn : α ↪ List Symbol) (encOut : β ↪ List Symbol) (f : α → β) (t s : α → ℕ) : Prop
```

`Turing.MultiTapeTM.ComputesFunInTimeAndSpace.mono` (theorem, [line 431](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L431))

> Resource bounds can be weakened independently on every input.

```lean
theorem ComputesFunInTimeAndSpace.mono {α β : Type*}
    {encIn : α ↪ List Symbol} {encOut : β ↪ List Symbol} {f : α → β} {t s t' s' : α → ℕ}
    (h : tm.ComputesFunInTimeAndSpace encIn encOut f t s)
    (ht : ∀ a, t a ≤ t' a) (hs : ∀ a, s a ≤ s' a) :
    tm.ComputesFunInTimeAndSpace encIn encOut f t' s'
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace` (definition, [line 440](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L440))

> Computability by a deterministic machine with a binary tape alphabet and finitely many states,
> within the supplied input-indexed bounds.

```lean
def ComputableInTimeAndSpace {α β : Type*}
    (f : α → β) (encIn : α ↪ List Bool) (encOut : β ↪ List Bool)
    (t s : α → ℕ) : Prop
```

`Turing.MultiTapeTM.ComputableInTimeAndSpaceOfLength` (abbreviation, [line 449](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L449))

> There exists a binary Turing machine with finitely many states that, for every input `a`,
> computes `encOut (f a)` from `encIn a` in at most `t (encIn a).length` steps,
> using at most `s (encIn a).length` work-tape cells.

```lean
abbrev ComputableInTimeAndSpaceOfLength {α β : Type*}
    (f : α → β) (encIn : α ↪ List Bool) (encOut : β ↪ List Bool)
    (t s : ℕ → ℕ) : Prop
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.mono` (theorem, [line 456](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L456))

> Computability is monotone in the resource bounds.

```lean
theorem ComputableInTimeAndSpace.mono {α β : Type*}
    {f : α → β} {encIn : α ↪ List Bool} {encOut : β ↪ List Bool} {t s t' s' : α → ℕ}
    (h : ComputableInTimeAndSpace f encIn encOut t s)
    (ht : ∀ a, t a ≤ t' a) (hs : ∀ a, s a ≤ s' a) :
    ComputableInTimeAndSpace f encIn encOut t' s'
```

`Turing.MultiTapeTM.indicator` (definition, [line 466](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L466))

> The Boolean indicator function of a set.

```lean
noncomputable def indicator {α : Type*} (L : Set α) : α → Bool
```

`Turing.MultiTapeTM.DecidableInTimeAndSpace` (definition, [line 471](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L471))

> A set is decidable within the given input-indexed bounds when its Boolean indicator is
> computable in those bounds.

```lean
def DecidableInTimeAndSpace {α : Type*} (L : Set α) (enc : α ↪ List Bool)
    (t s : α → ℕ) : Prop
```

`Turing.MultiTapeTM.not_halts_of_repeat_nonhalt` (lemma, [line 479](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean#L479))

> If a deterministic machine repeats a non-halting configuration, it never halts,
> because the sequence between the two configurations will loop forever.
> Note that this can be applied to two arbitrary and different time steps `t` and `t + Δ`
> using `Function.iterate_add_apply`.

```lean
lemma not_halts_of_repeat_nonhalt
    (cfg : Cfg k Symbol State input)
    (h_not_halt : cfg.state ≠ none)
    (t : ℕ)
    (heq : tm.runFrom cfg (t + 1) = cfg) :
    ∀ t', (tm.runFrom cfg t').state ≠ none
```

## Depends on

- [Space usage of multi-tape Turing machines](space/basic.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Deterministic.lean)
- [Declaration ledger](../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Deterministic.json)
