---
catalog: module
lean: Cslib.Automata.DA.reachable, Cslib.Automata.DA.run_reachable, Cslib.Automata.DA.reachable_tr, Cslib.Automata.DA.toReachableDA, Cslib.Automata.DA.toReachableDA_run, Cslib.Automata.DA.Rabin.toReachableDA, Cslib.Automata.DA.Rabin.toReachableDA_language_eq
statement: formalized
proof: formalized
---

# Restricting a deterministic automaton to its reachable states

`Cslib.Computability.Automata.DA.Reachable`, in [Cslib/Computability/Automata/DA/Reachable.lean](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/DA/Reachable.lean), by Ching-Tsun Chou.

> This file defines a construction on `Automata.DA` that restricts its state type to
> the subtype of its reachable states and proves that this construction preserves
> the notion of infinite runs and the language of a Rabin automaton.  Similar results
> for other automata types are of course possible, but are left to future work.  Here
> we limit ourselves to the results needed for the Safra construction.

`Cslib.Automata.DA.reachable` (definition, [line 29](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/DA/Reachable.lean#L29))

> The set of reachable states of a deterministic automaton.

```lean
def reachable (da : DA State Symbol) : Set State
```

`Cslib.Automata.DA.run_reachable` (theorem, [line 33](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/DA/Reachable.lean#L33))

> Every state in every infinite run is a reachable state.

```lean
theorem run_reachable (da : DA State Symbol) (as : ωSequence Symbol) (n : ℕ) :
    da.run as n ∈ da.reachable
```

`Cslib.Automata.DA.reachable_tr` (lemma, [line 37](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/DA/Reachable.lean#L37))

```lean
lemma reachable_tr {da : DA State Symbol} {s : State} (h : s ∈ da.reachable) (a : Symbol) :
    da.tr s a ∈ da.reachable
```

`Cslib.Automata.DA.toReachableDA` (definition, [line 45](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/DA/Reachable.lean#L45))

> Restricting the state space of a deterministic automaton to the subtype of
> its reachable states.

```lean
def toReachableDA (da : DA State Symbol) : DA (da.reachable) Symbol
```

`Cslib.Automata.DA.toReachableDA_run` (theorem, [line 51](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/DA/Reachable.lean#L51))

> Every state in every infinite run of the restricted automaton is essentially
> the same state in a run of the original automaton.

```lean
theorem toReachableDA_run (da : DA State Symbol) (as : ωSequence Symbol) (n : ℕ) :
    (da.toReachableDA.run as n : State) = da.run as n
```

`Cslib.Automata.DA.Rabin.toReachableDA` (definition, [line 63](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/DA/Reachable.lean#L63))

> Restricting the state space of a deterministic Rabin automaton to the subtype of
> its reachable states.

```lean
def toReachableDA (da : DA.Rabin State Symbol) : DA.Rabin (da.reachable) Symbol
```

`Cslib.Automata.DA.Rabin.toReachableDA_language_eq` (theorem, [line 69](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/DA/Reachable.lean#L69))

> Restricting to the subtype of reachable states does not change the language
> accepted by a deterministic Rabin automaton.

```lean
theorem toReachableDA_language_eq (da : DA.Rabin State Symbol) :
    language da.toReachableDA = language da
```

## Depends on

- [Deterministic Automata](basic.md)

## Sources

- [Cslib/Computability/Automata/DA/Reachable.lean at 131fe0f9](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/Automata/DA/Reachable.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Computability.Automata.DA.Reachable.json)
