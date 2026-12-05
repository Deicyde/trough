---
catalog: module
lean: Cslib.Automata.DA, Cslib.Automata.DA.run', Cslib.Automata.DA.run, Cslib.Automata.DA.run_zero, Cslib.Automata.DA.run_succ, Cslib.Automata.DA.mtr_extract_eq_run, Cslib.Automata.DA.mtr_run_extract_eq_run, Cslib.Automata.DA.FinAcc, Cslib.Automata.DA.Buchi, Cslib.Automata.DA.Muller, Cslib.Automata.DA.Rabin
statement: formalized
proof: formalized
---

# Deterministic Automata

`Cslib.Computability.Automata.DA.Basic`, in [Cslib/Computability/Automata/DA/Basic.lean](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Automata/DA/Basic.lean), by Fabrizio Montesi, Ching-Tsun Chou.

> A Deterministic Automaton (`DA`) is an automaton defined by a transition function equipped with an
> initial state.
>
> Automata with different accepting conditions are then defined as extensions of `DA`.
> These include, for example, a generalised version of DFA as found in the literature (without
> finiteness assumptions), deterministic Buchi automata, deterministic Muller automata, and
> deterministic Rabin automata.
>
> ## References
>
> * [Hopcroft2006] J. E. Hopcroft, R. Motwani, J. D. Ullman,
>   *Introduction to Automata Theory, Languages, and Computation*
>
> * [Thomas1990] W. Thomas, Automata on Infinite Objects

`Cslib.Automata.DA` (structure, [line 40](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Automata/DA/Basic.lean#L40))

> A deterministic automaton extends a `FLTS` with a unique initial state.

```lean
structure DA (State Symbol : Type*) extends FLTS State Symbol where
  /-- The initial state of the automaton. -/
  start : State
```

`Cslib.Automata.DA.run'` (definition, [line 50](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Automata/DA/Basic.lean#L50))

> Helper function for defining `run` below.

```lean
def run' (da : DA State Symbol) (xs : ωSequence Symbol) : ℕ → State
```

`Cslib.Automata.DA.run` (definition, [line 56](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Automata/DA/Basic.lean#L56))

> Infinite run.

```lean
def run (da : DA State Symbol) (xs : ωSequence Symbol) : ωSequence State
```

`Cslib.Automata.DA.run_zero` (theorem, [line 59](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Automata/DA/Basic.lean#L59))

```lean
theorem run_zero {da : DA State Symbol} {xs : ωSequence Symbol} :
    da.run xs 0 = da.start
```

`Cslib.Automata.DA.run_succ` (theorem, [line 64](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Automata/DA/Basic.lean#L64))

```lean
theorem run_succ {da : DA State Symbol} {xs : ωSequence Symbol} {n : ℕ} :
    da.run xs (n + 1) = da.tr (da.run xs n) (xs n)
```

`Cslib.Automata.DA.mtr_extract_eq_run` (theorem, [line 69](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Automata/DA/Basic.lean#L69))

```lean
theorem mtr_extract_eq_run {da : DA State Symbol} {xs : ωSequence Symbol} {n : ℕ} :
    da.mtr da.start (xs.extract 0 n) = da.run xs n
```

`Cslib.Automata.DA.mtr_run_extract_eq_run` (theorem, [line 75](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Automata/DA/Basic.lean#L75))

```lean
theorem mtr_run_extract_eq_run {da : DA State Symbol} {xs : ωSequence Symbol} {m n : ℕ}
    (h : m ≤ n) : da.mtr (da.run xs m) (xs.extract m n) = da.run xs n
```

`Cslib.Automata.DA.FinAcc` (structure, [line 81](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Automata/DA/Basic.lean#L81))

> A deterministic automaton that accepts finite strings (lists of symbols).

```lean
structure FinAcc (State Symbol : Type*) extends DA State Symbol where
  /-- The set of accepting states. -/
  accept : Set State
```

`Cslib.Automata.DA.Buchi` (structure, [line 99](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Automata/DA/Basic.lean#L99))

> Deterministic Buchi automaton.

```lean
structure Buchi (State Symbol : Type*) extends DA State Symbol where
  /-- The set of accepting states. -/
  accept : Set State
```

`Cslib.Automata.DA.Muller` (structure, [line 114](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Automata/DA/Basic.lean#L114))

> Deterministic Muller automaton.

```lean
structure Muller (State Symbol : Type*) extends DA State Symbol where
  /-- The set of sets of accepting states. -/
  accept : Set (Set State)
```

`Cslib.Automata.DA.Rabin` (structure, [line 130](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Automata/DA/Basic.lean#L130))

> Deterministic Rabin automaton.

```lean
structure Rabin (State Symbol : Type*) extends DA State Symbol where
  /-- The set of (accepting states, rejecting states) pairs. -/
  pairs : Set (Set State × Set State)
```

## Depends on

- [Acceptor](../acceptors/acceptor.md)
- [OmegaAcceptor](../acceptors/omegaacceptor.md)
- [Functional Labelled Transition System (FLTS)](../../../foundations/semantics/flts/basic.md)

## Proof depends on

- [Infinite occurrences](../../../foundations/data/omegasequence/infocc.md)

## Sources

- [Cslib/Computability/Automata/DA/Basic.lean at 63e8565c](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Automata/DA/Basic.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Computability.Automata.DA.Basic.json)
