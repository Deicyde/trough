---
catalog: module
lean: Cslib.FLP.Algorithm.ReachableNonUniform, Cslib.FLP.Algorithm.nonUniformInp, Cslib.FLP.OnePseudoConsensus.nonUniform_init, Cslib.FLP.OnePseudoConsensus.nonUniform_step_exists, Cslib.FLP.OnePseudoConsensus.nonUniform_step_aux, Cslib.FLP.Algorithm.nonUniformStep, Cslib.FLP.OnePseudoConsensus.fair_nonUniform_step, Cslib.FLP.OnePseudoConsensus.fair_nonUniform, Cslib.FLP.OnePseudoConsensus.not_terminating, Cslib.FLP.Consensus.one_not_exists, Cslib.FLP.Consensus.ge_one_not_exists
statement: formalized
proof: formalized
---

# Impossibility of asynchronous distributed consensus in the presence of a single fault

`Cslib.Computability.Distributed.FLP.Impossibility`, in [Cslib/Computability/Distributed/FLP/Impossibility.lean](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/FLP/Impossibility.lean), by Ching-Tsun Chou.

> This file formalizes the main theorem (Theorem 1) of [Volzer2004] and uses it to prove the
> impossibility of asynchronous distributed consensus in the presence of a single fault.

`Cslib.FLP.Algorithm.ReachableNonUniform` (abbreviation, [line 33](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/FLP/Impossibility.lean#L33))

> `a.ReachableNonUniform inp s` means that `s` is a reachable and non-uniform state of
> algorithm `a` on input `inp`.

```lean
abbrev Algorithm.ReachableNonUniform [Fintype P]
    (a : Algorithm P M S) (inp : P → Bool) (s : State P M S) : Prop
```

`Cslib.FLP.Algorithm.nonUniformInp` (definition, [line 38](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/FLP/Impossibility.lean#L38))

> Choose an arbitrary non-uniform input.

```lean
noncomputable def Algorithm.nonUniformInp [Fintype P] (a : Algorithm P M S)
    (hpc1 : a.PseudoConsensus 1) (hc : 2 ≤ card P) : P → Bool
```

`Cslib.FLP.OnePseudoConsensus.nonUniform_init` (theorem, [line 44](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/FLP/Impossibility.lean#L44))

> Assuming `a.PseudoConsensus 1` and there are at least 2 processes, the input chosen by
> `a.nonUniformInp` does indeed give rise to a non-uniform initial state.

```lean
theorem OnePseudoConsensus.nonUniform_init [Fintype P]
    (hpc1 : a.PseudoConsensus 1) (hc : 2 ≤ card P) :
    let inp := a.nonUniformInp hpc1 hc
    a.ReachableNonUniform inp (a.start inp)
```

`Cslib.FLP.OnePseudoConsensus.nonUniform_step_exists` (theorem, [line 53](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/FLP/Impossibility.lean#L53))

> Assuming `a.PseudoConsensus 1`, starting from any reachable non-uniform state of `a` and
> any message `m` that is in-flight in `s`, there exists a finite execution of `a` in which `m`
> is received and which ends in another non-uniform state.

```lean
theorem OnePseudoConsensus.nonUniform_step_exists [Fintype P] {inp : P → Bool}
    (hpc1 : a.PseudoConsensus 1) {s : State P M S} {m : Message P M}
    (hs : a.ReachableNonUniform inp s) (hm : m ∈ s.msgs) :
    ∃ xl t, a.lts.MTr s xl t ∧ some m ∈ xl ∧ a.ReachableNonUniform inp t
```

`Cslib.FLP.OnePseudoConsensus.nonUniform_step_aux` (lemma, [line 80](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/FLP/Impossibility.lean#L80))

```lean
lemma OnePseudoConsensus.nonUniform_step_aux [Fintype P] (inp : P → Bool)
    (hpc1 : a.PseudoConsensus 1) (s : State P M S) (m : Message P M) :
    ∃ xl_t, m ∈ s.msgs ∧ a.ReachableNonUniform inp s →
      let (xl, t) := xl_t
      a.lts.MTr s xl t ∧ some m ∈ xl ∧ a.ReachableNonUniform inp t
```

`Cslib.FLP.Algorithm.nonUniformStep` (definition, [line 95](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/FLP/Impossibility.lean#L95))

> Choose an arbitrary finite execution guaranteed to exist by the theorem
> `OnePseudoConsensus.nonUniform_step_exists`.

```lean
noncomputable def Algorithm.nonUniformStep [Fintype P] (a : Algorithm P M S) (inp : P → Bool)
    (hpc1 : a.PseudoConsensus 1) : DeliverMsg P M S
```

`Cslib.FLP.OnePseudoConsensus.fair_nonUniform_step` (theorem, [line 101](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/FLP/Impossibility.lean#L101))

> Assuming `a.PseudoConsensus 1`, `a.nonUniformStep` does have the property guaranteed by
> the theorem `OnePseudoConsensus.nonUniform_step_exists`.

```lean
theorem OnePseudoConsensus.fair_nonUniform_step [Fintype P] (inp : P → Bool)
    (hpc1 : a.PseudoConsensus 1) :
    a.FairDeliverMsg (a.nonUniformStep inp hpc1) univ (a.ReachableNonUniform inp)
```

`Cslib.FLP.OnePseudoConsensus.fair_nonUniform` (theorem, [line 110](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/FLP/Impossibility.lean#L110))

> Assuming `a.PseudoConsensus 1`, starting from any reachable non-uniform state `s0` of `a`,
> use the fair scheduler developed in `FairScheduler.lean` to construct an infinite fair execution
> in which there are infinitely many non-uniform states.

```lean
theorem OnePseudoConsensus.fair_nonUniform [Fintype P] (inp : P → Bool)
    (hpc1 : a.PseudoConsensus 1) (s0 : State P M S) (hs0 : a.ReachableNonUniform inp s0) :
    ∃ ss xs, a.lts.OmegaExecution ss xs ∧ ss 0 = s0 ∧ (∀ p, ProcFair p ss xs) ∧
      ∃ᶠ n in atTop, a.ReachableNonUniform inp (ss n)
```

`Cslib.FLP.OnePseudoConsensus.not_terminating` (theorem, [line 128](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/FLP/Impossibility.lean#L128))

> Assuming `a.PseudoConsensus 1` and there are at least 2 processes, there must exist an
> infinite admissible execution in which no process is faulty but no process terminates, either.
> This theorem formalizes Theorem 1 of [Volzer2004].

```lean
theorem OnePseudoConsensus.not_terminating [Fintype P]
    (hpc1 : a.PseudoConsensus 1) (hc : 2 ≤ card P) :
    ∃ inp ss xs, a.AdmissibleRun inp 0 ss xs ∧ ∀ p, ¬ ProcTermination p ss xs
```

`Cslib.FLP.Consensus.one_not_exists` (theorem, [line 157](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/FLP/Impossibility.lean#L157))

> As long as there are at least 2 processes, there does not exist a distributed consensus
> algorithm that can tolerate 1 fault.

```lean
theorem Consensus.one_not_exists [Fintype P] (hc : 2 ≤ card P) :
    ¬ ∃ a : Algorithm P M S, a.Consensus 1
```

`Cslib.FLP.Consensus.ge_one_not_exists` (theorem, [line 169](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/FLP/Impossibility.lean#L169))

> As long as there are at least 2 processes, there does not exist a distributed consensus
> algorithm that can tolerate `f` faults for any `f ≥ 1`.

```lean
theorem Consensus.ge_one_not_exists [Fintype P] {f : ℕ} (hc : 2 ≤ card P) (hf : f ≥ 1) :
    ¬ ∃ a : Algorithm P M S, a.Consensus f
```

## Depends on

- [1-tolerant pseudo-consensus](onepseudoconsensus.md)

## Proof depends on

- [Infinite occurrences](../../../foundations/data/omegasequence/infocc.md)

## Sources

- [Cslib/Computability/Distributed/FLP/Impossibility.lean at 131fe0f9](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Distributed/FLP/Impossibility.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Computability.Distributed.FLP.Impossibility.json)
