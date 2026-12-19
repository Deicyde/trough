---
catalog: module
lean: Cslib.Automata.NA.Buchi.histStart, Cslib.Automata.NA.Buchi.interAcc, Cslib.Automata.NA.Buchi.histTrans, Cslib.Automata.NA.Buchi.interNA, Cslib.Automata.NA.Buchi.interAccept, Cslib.Automata.NA.Buchi.inter_freq_acc_freq_acc, Cslib.Automata.NA.Buchi.inter_freq_comp_acc_freq_acc, Cslib.Automata.NA.Buchi.inter_language_eq
statement: formalized
proof: formalized
---

# Intersection of nondeterministic Buchi automata

`Cslib.Computability.Automata.NA.BuchiInter`, in [Cslib/Computability/Automata/NA/BuchiInter.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/BuchiInter.lean), by Ching-Tsun Chou.

> The intersection automaton consists of the product of the two automata to be intersected
> plus a history state which is a pointer to one of the two automata. It waits for the
> accepting condition of the automaton being pointed to by the history state. Once it sees that,
> it toggles the history state to wait for the accepting condition of the other automaton.
> The intersection automaton accepts iff the toggling happens infinitely many times.
>
> The two automata to be intersected are indexed by the type `Bool`.  We choose `Bool`
> simply because toggling can be easily modeled by the boolean operation `not`.

`Cslib.Automata.NA.Buchi.histStart` (definition, [line 37](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/BuchiInter.lean#L37))

> The initial history state.

```lean
def histStart (_ : Π i, State i) : Bool
```

`Cslib.Automata.NA.Buchi.interAcc` (definition, [line 41](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/BuchiInter.lean#L41))

> The two accepting conditions of the intersection automaton.

```lean
def interAcc (j : Bool) (acc : (i : Bool) → Set (State i)) : Set ((Π i, State i) × Bool)
```

`Cslib.Automata.NA.Buchi.histTrans` (definition, [line 47](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/BuchiInter.lean#L47))

> The transition function of the history state.

```lean
noncomputable def histTrans (acc : (i : Bool) → Set (State i))
    (s : (Π i, State i) × Bool) (_ : Symbol) (_ : Π i, State i) : Bool
```

`Cslib.Automata.NA.Buchi.interNA` (definition, [line 54](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/BuchiInter.lean#L54))

> The intersection automaton.

```lean
noncomputable def interNA (na : (i : Bool) → NA (State i) Symbol)
    (acc : (i : Bool) → Set (State i)) : NA ((Π i, State i) × Bool) Symbol
```

`Cslib.Automata.NA.Buchi.interAccept` (definition, [line 60](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/BuchiInter.lean#L60))

> The overall accepting condition of the intersection automaton.

```lean
def interAccept (acc : (i : Bool) → Set (State i)) : Set ((Π i, State i) × Bool)
```

`Cslib.Automata.NA.Buchi.inter_freq_acc_freq_acc` (lemma, [line 67](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/BuchiInter.lean#L67))

> If the intersection automaton sees one accepting condition infinitely many times,
> then it sees the other accepting condition infinitely many times as well.

```lean
lemma inter_freq_acc_freq_acc {xs : ωSequence Symbol} {ss : ωSequence ((Π i, State i) × Bool)}
    {i : Bool} (h_run : (interNA na acc).Run xs ss) (h_inf : ∃ᶠ k in atTop, ss k ∈ interAcc i acc) :
    ∃ᶠ k in atTop, ss k ∈ interAcc (!i) acc
```

`Cslib.Automata.NA.Buchi.inter_freq_comp_acc_freq_acc` (lemma, [line 81](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/BuchiInter.lean#L81))

> If the intersection automaton sees the accepting conditions of both component automata
> infinitely many times, then its own accepting condition also happens infinitely many times.

```lean
lemma inter_freq_comp_acc_freq_acc {xs : ωSequence Symbol} {ss : ωSequence ((Π i, State i) × Bool)}
    (h_run : (interNA na acc).Run xs ss)
    (h_inf_f : ∃ᶠ k in atTop, ss k ∈ {s | s.fst false ∈ acc false})
    (h_inf_t : ∃ᶠ k in atTop, ss k ∈ {s | s.fst true ∈ acc true}) :
    ∃ᶠ k in atTop, ss k ∈ interAccept acc
```

`Cslib.Automata.NA.Buchi.inter_language_eq` (theorem, [line 100](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/BuchiInter.lean#L100))

> The language accepted by the intersection automaton is the intersection of
> the languages accepted by the two component automata.

```lean
theorem inter_language_eq :
    language (Buchi.mk (interNA na acc) (interAccept acc)) =
    ⨅ i, language (Buchi.mk (na i) (acc i))
```

## Depends on

- [Adding a history states to a nondeterministic automaton](hist.md)
- [Product of nondeterministic automata](prod.md)

## Proof depends on

- [Temporal reasoning over infinite sequences](../../../foundations/data/omegasequence/temporal.md)

## Sources

- [Cslib/Computability/Automata/NA/BuchiInter.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/BuchiInter.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Computability.Automata.NA.BuchiInter.json)
