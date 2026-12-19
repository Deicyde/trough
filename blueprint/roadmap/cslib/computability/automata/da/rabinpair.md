---
catalog: module
lean: Cslib.Automata.DA.RabinPair, Cslib.Automata.DA.RabinPair.toBuchiNA, Cslib.Automata.DA.RabinPair.toBuchiNA_run_fst, Cslib.Automata.DA.RabinPair.toBuchiNA_fst_notMem_pair_snd, Cslib.Automata.DA.RabinPair.toBuchiNA.to_rabinPair_accepts, Cslib.Automata.DA.RabinPair.toBuchiNA.of_rabinPair_accepts, Cslib.Automata.DA.RabinPair.toBuchiNA_language_eq, Cslib.Automata.DA.Rabin.rabin_language_eq_iSup_rabinPair
statement: formalized
proof: formalized
---

# Deterministic Rabin automaton with a single pair of accept-reject states

`Cslib.Computability.Automata.DA.RabinPair`, in [Cslib/Computability/Automata/DA/RabinPair.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/DA/RabinPair.lean), by Ching-Tsun Chou.

> The results in this file are a stepping stone for proving that finite-state deterministic
> Rabin automata accept only ω-regular languages.

`Cslib.Automata.DA.RabinPair` (structure, [line 27](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/DA/RabinPair.lean#L27))

> Deterministic Rabin automaton with a single pair of accept/reject states.

```lean
structure RabinPair (State Symbol : Type*) extends DA State Symbol where
  /-- The set of accepting states. -/
  accept : Set State
  /-- The set of rejecting states. -/
  reject : Set State
```

`Cslib.Automata.DA.RabinPair.toBuchiNA` (definition, [line 46](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/DA/RabinPair.lean#L46))

> Converting a Rabin automaton with a single pair of accept/reject states to a Büchi automaton
> accepting the same language.  The idea is to nondeterministically guess when the reject states
> will stop appearing and record that guess in the `.snd` boolean component of the state. The
> `.fst` component of the state follows the state transitions of the original Rabin automaton.

```lean
def toBuchiNA (da : DA.RabinPair State Symbol) : NA.Buchi (State × Bool) Symbol
```

`Cslib.Automata.DA.RabinPair.toBuchiNA_run_fst` (lemma, [line 52](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/DA/RabinPair.lean#L52))

```lean
lemma toBuchiNA_run_fst {da : DA.RabinPair State Symbol} {as : ωSequence Symbol}
    {ss : ωSequence (State × Bool)} (hrun : da.toBuchiNA.Run as ss) (k : ℕ) :
    (ss k).1 = da.run as k
```

`Cslib.Automata.DA.RabinPair.toBuchiNA_fst_notMem_pair_snd` (lemma, [line 59](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/DA/RabinPair.lean#L59))

```lean
lemma toBuchiNA_fst_notMem_pair_snd {da : DA.RabinPair State Symbol} {as : ωSequence Symbol}
    {ss : ωSequence (State × Bool)} (hrun : da.toBuchiNA.Run as ss) {k : ℕ}
    (hk : (ss k).snd = true) : (ss k).fst ∉ da.reject
```

`Cslib.Automata.DA.RabinPair.toBuchiNA.to_rabinPair_accepts` (theorem, [line 66](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/DA/RabinPair.lean#L66))

```lean
theorem toBuchiNA.to_rabinPair_accepts {da : DA.RabinPair State Symbol} {as : ωSequence Symbol}
    (h : Accepts da.toBuchiNA as) : Accepts da as
```

`Cslib.Automata.DA.RabinPair.toBuchiNA.of_rabinPair_accepts` (theorem, [line 78](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/DA/RabinPair.lean#L78))

```lean
theorem toBuchiNA.of_rabinPair_accepts {da : DA.RabinPair State Symbol} {as : ωSequence Symbol}
    (h : Accepts da as) : Accepts da.toBuchiNA as
```

`Cslib.Automata.DA.RabinPair.toBuchiNA_language_eq` (theorem, [line 91](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/DA/RabinPair.lean#L91))

> A Rabin automaton `da` and the Büchi automaton `da.toBuchiNA` accept the same language.

```lean
theorem toBuchiNA_language_eq (da : DA.RabinPair State Symbol) :
    language da.toBuchiNA = language da
```

`Cslib.Automata.DA.Rabin.rabin_language_eq_iSup_rabinPair` (theorem, [line 103](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/DA/RabinPair.lean#L103))

> The language accepted by a deterministic Rabin automaton is the union of the languages
> accepted by the single-pair Rabin automata derived from its pairs of accept/reject states.

```lean
theorem rabin_language_eq_iSup_rabinPair (da : DA.Rabin State Symbol) :
    language da = ⨆ p ∈ da.pairs, language (DA.RabinPair.mk da.toDA p.fst p.snd)
```

## Depends on

- [Deterministic Automata](basic.md)
- [Nondeterministic Automaton](../na/basic.md)

## Sources

- [Cslib/Computability/Automata/DA/RabinPair.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/DA/RabinPair.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Computability.Automata.DA.RabinPair.json)
