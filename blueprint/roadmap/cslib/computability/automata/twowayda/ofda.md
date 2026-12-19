---
catalog: module
lean: Cslib.Automata.DA.FinAcc.toTwoWayDA, Cslib.Automata.TwoWayDA.run_toTwoWayDA_prefix, Cslib.Automata.TwoWayDA.run_toTwoWayDA_halt, Cslib.Automata.TwoWayDA.accepts_toTwoWayDA_iff, Cslib.Automata.TwoWayDA.language_toTwoWayDA
statement: formalized
proof: formalized
---

# Deterministic Finite Automata as Two-Way Deterministic Automata

`Cslib.Computability.Automata.TwoWayDA.OfDA`, in [Cslib/Computability/Automata/TwoWayDA/OfDA.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/TwoWayDA/OfDA.lean), by Ehab Saade, Mohamd Assi.

> Every one-way deterministic finite automaton (`DA.FinAcc`) embeds directly into a `TwoWayDA`
> (`DA.FinAcc.toTwoWayDA`) with the exact same state type by always moving the head one cell to the
> right:
> - on the left endmarker `⊢`, it preserves its state and moves right to the first input symbol;
> - on an input symbol `x`, it applies `da.tr` and moves right;
> - on the right endmarker `⊣`, it preserves its state and moves right to halt.
>
> This file proves that the two automata recognise the exact same language
> (`TwoWayDA.accepts_toTwoWayDA_iff`, `TwoWayDA.language_toTwoWayDA`).

`Cslib.Automata.DA.FinAcc.toTwoWayDA` (definition, [line 33](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/TwoWayDA/OfDA.lean#L33))

> Embeds a one-way deterministic finite automaton `da` as a `TwoWayDA` with the same state type,
> always moving its head one cell to the right.

```lean
def DA.FinAcc.toTwoWayDA (da : DA.FinAcc State Symbol) : TwoWayDA State Symbol
```

`Cslib.Automata.TwoWayDA.run_toTwoWayDA_prefix` (theorem, [line 46](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/TwoWayDA/OfDA.lean#L46))

> After `i + 1` steps on `input` (for `i ≤ input.length`), `da.toTwoWayDA` is at position
> `i + 1` in the state reached by `da` after reading the first `i` symbols of `input`.

```lean
theorem run_toTwoWayDA_prefix (da : DA.FinAcc State Symbol) (input : List Symbol)
    {i : ℕ} (hi : i ≤ input.length) :
    da.toTwoWayDA.run input (i + 1) = ⟨da.mtr da.start (input.take i), ⟨i + 1, by lia⟩⟩
```

`Cslib.Automata.TwoWayDA.run_toTwoWayDA_halt` (theorem, [line 60](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/TwoWayDA/OfDA.lean#L60))

> After `input.length + 2` steps, `da.toTwoWayDA` halts in the state `da.mtr da.start input`.

```lean
theorem run_toTwoWayDA_halt (da : DA.FinAcc State Symbol) (input : List Symbol) :
    da.toTwoWayDA.run input (input.length + 2) = ⟨da.mtr da.start input, Fin.last _⟩
```

`Cslib.Automata.TwoWayDA.accepts_toTwoWayDA_iff` (theorem, [line 68](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/TwoWayDA/OfDA.lean#L68))

> A one-way DFA and its two-way embedding accept the same words.

```lean
theorem accepts_toTwoWayDA_iff (da : DA.FinAcc State Symbol) (input : List Symbol) :
    Accepts da.toTwoWayDA input ↔ Accepts da input
```

`Cslib.Automata.TwoWayDA.language_toTwoWayDA` (theorem, [line 76](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/TwoWayDA/OfDA.lean#L76))

> A one-way DFA and its two-way embedding recognise the same language.

```lean
theorem language_toTwoWayDA (da : DA.FinAcc State Symbol) :
    language da.toTwoWayDA = language da
```

## Depends on

- [Deterministic Automata](../da/basic.md)
- [Deterministic Two-Way Automaton](basic.md)

## Sources

- [Cslib/Computability/Automata/TwoWayDA/OfDA.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/TwoWayDA/OfDA.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Computability.Automata.TwoWayDA.OfDA.json)
