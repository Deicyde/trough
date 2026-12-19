---
catalog: module
lean: Cslib.Automata.NA.reindex, Cslib.Automata.NA.symm_reindex, Cslib.Automata.NA.reindex_toLTS, Cslib.Automata.NA.reindex_start, Cslib.Automata.NA.reindex_run_iff, Cslib.Automata.NA.reindex_run_iff', Cslib.Automata.NA.FinAcc.reindex, Cslib.Automata.NA.FinAcc.reindex_toNA, Cslib.Automata.NA.FinAcc.reindex_accept, Cslib.Automata.NA.FinAcc.reindex_language_eq, Cslib.Automata.NA.Buchi.reindex, Cslib.Automata.NA.Buchi.reindex_toNA, Cslib.Automata.NA.Buchi.reindex_accept, Cslib.Automata.NA.Buchi.reindex_language_eq
statement: formalized
proof: formalized
---

# Reindexing of nondeterministic automata

`Cslib.Computability.Automata.NA.Reindex`, in [Cslib/Computability/Automata/NA/Reindex.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/Reindex.lean), by Ching-Tsun Chou, Fabrizio Montesi.

`Cslib.Automata.NA.reindex` (definition, [line 24](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/Reindex.lean#L24))

> Lifts an equivalence on states to an equivalence on nondeterministic automata.

```lean
def reindex (e : State ≃ State') : NA State Symbol ≃ NA State' Symbol
```

`Cslib.Automata.NA.symm_reindex` (theorem, [line 31](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/Reindex.lean#L31))

```lean
theorem symm_reindex (e : State ≃ State') :
    (reindex (Symbol := Symbol) e).symm = reindex e.symm
```

`Cslib.Automata.NA.reindex_toLTS` (theorem, [line 35](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/Reindex.lean#L35))

```lean
theorem reindex_toLTS (e : State ≃ State') (na : NA State Symbol) :
    (na.reindex e).toLTS = LTS.reindex e na.toLTS
```

`Cslib.Automata.NA.reindex_start` (theorem, [line 39](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/Reindex.lean#L39))

```lean
theorem reindex_start (e : State ≃ State') (na : NA State Symbol) :
    (na.reindex e).start = e.symm ⁻¹' na.start
```

`Cslib.Automata.NA.reindex_run_iff` (theorem, [line 42](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/Reindex.lean#L42))

```lean
theorem reindex_run_iff {e : State ≃ State'} {na : NA State Symbol}
    {xs : ωSequence Symbol} {ss' : ωSequence State'} :
    (na.reindex e).Run xs ss' ↔ na.Run xs (ss'.map e.symm)
```

`Cslib.Automata.NA.reindex_run_iff'` (theorem, [line 48](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/Reindex.lean#L48))

```lean
theorem reindex_run_iff' {e : State ≃ State'} {na : NA State Symbol}
    {xs : ωSequence Symbol} {ss : ωSequence State} :
    (na.reindex e).Run xs (ss.map e) ↔ na.Run xs ss
```

`Cslib.Automata.NA.FinAcc.reindex` (definition, [line 56](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/Reindex.lean#L56))

> Lifts an equivalence on states to an equivalence on `NA.FinAcc`s.

```lean
def reindex (e : State ≃ State') : FinAcc State Symbol ≃ FinAcc State' Symbol
```

`Cslib.Automata.NA.FinAcc.reindex_toNA` (theorem, [line 63](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/Reindex.lean#L63))

```lean
theorem reindex_toNA (e : State ≃ State') (a : FinAcc State Symbol) :
    (a.reindex e).toNA = a.toNA.reindex e
```

`Cslib.Automata.NA.FinAcc.reindex_accept` (theorem, [line 67](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/Reindex.lean#L67))

```lean
theorem reindex_accept (e : State ≃ State') (a : FinAcc State Symbol) :
    (a.reindex e).accept = e.symm ⁻¹' a.accept
```

`Cslib.Automata.NA.FinAcc.reindex_language_eq` (theorem, [line 72](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/Reindex.lean#L72))

> Reindexing preserves the accepted language.

```lean
theorem reindex_language_eq {e : State ≃ State'} {a : FinAcc State Symbol} :
    language (a.reindex e) = language a
```

`Cslib.Automata.NA.Buchi.reindex` (definition, [line 88](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/Reindex.lean#L88))

> Lifts an equivalence on states to an equivalence on `NA.Buchi`s.

```lean
def reindex (e : State ≃ State') : Buchi State Symbol ≃ Buchi State' Symbol
```

`Cslib.Automata.NA.Buchi.reindex_toNA` (theorem, [line 95](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/Reindex.lean#L95))

```lean
theorem reindex_toNA (e : State ≃ State') (a : Buchi State Symbol) :
    (a.reindex e).toNA = a.toNA.reindex e
```

`Cslib.Automata.NA.Buchi.reindex_accept` (theorem, [line 99](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/Reindex.lean#L99))

```lean
theorem reindex_accept (e : State ≃ State') (a : Buchi State Symbol) :
    (a.reindex e).accept = e.symm ⁻¹' a.accept
```

`Cslib.Automata.NA.Buchi.reindex_language_eq` (theorem, [line 104](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/Reindex.lean#L104))

> Reindexing preserves the accepted language.

```lean
theorem reindex_language_eq {e : State ≃ State'} {a : Buchi State Symbol} :
    language (a.reindex e) = language a
```

## Depends on

- [Nondeterministic Automaton](basic.md)
- [Isomorphisms of LTSs](../../../foundations/semantics/lts/iso.md)

## Sources

- [Cslib/Computability/Automata/NA/Reindex.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/NA/Reindex.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Computability.Automata.NA.Reindex.json)
