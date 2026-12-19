---
catalog: module
lean: Cslib.Automata.TwoWayDA.Direction.toSignType, Cslib.Automata.TwoWayDA.toTwoWayNA, Cslib.Automata.TwoWayDA.tapeWord, Cslib.Automata.TwoWayDA.accepts_iff_toTwoWayNA
statement: formalized
proof: formalized
---

# Deterministic Two-Way Automata as Nondeterministic Two-Way Automata

`Cslib.Computability.Automata.TwoWayDA.ToTwoWayNA`, in [Cslib/Computability/Automata/TwoWayDA/ToTwoWayNA.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/TwoWayDA/ToTwoWayNA.lean), by Ehab Saade, Mohamd Assi.

> This file bridges the endmarker-based deterministic model (`TwoWayDA`, following [Kozen1997]) and
> the endmarker-free nondeterministic model (`TwoWayNA`, following [Vardi1989]).
>
> A `TwoWayDA` running on `input` behaves identically to its nondeterministic rendering
> `TwoWayDA.toTwoWayNA` over the tape alphabet `TwoWayDA.TapeSymbol Symbol` running on the delimited
> word `TwoWayDA.tapeWord input`:
> - because `TwoWayDA.tr_leftEnd` forces a rightward move on `leftEnd`, the head never attempts to
>   leave the delimited word to the left;
> - stepping right off `rightEnd` moves the head to `Fin.last _`, matching `TwoWayNA`'s halting and
>   acceptance condition (`TwoWayDA.accepts_iff_toTwoWayNA`).
>
> ## Main definitions
>
> * `TwoWayDA.Direction.toSignType`, maps `TwoWayDA.Direction` (`left`/`right`) to `SignType`
>   (`neg`/`pos`).
> * `TwoWayDA.toTwoWayNA`, embeds a `TwoWayDA` as a `TwoWayNA` over `TwoWayDA.TapeSymbol Symbol`.
> * `TwoWayDA.tapeWord`, wraps an input word in `leftEnd` and `rightEnd`.
>
> ## Main statements
>
> * `TwoWayDA.accepts_iff_toTwoWayNA`, a `TwoWayDA` accepts `input` iff `a.toTwoWayNA` accepts
>   `TwoWayDA.tapeWord input`.
>
> ## References
>
> * [Dexter C. Kozen, *Automata and Computability*, Lectures 17–18][Kozen1997]
> * [Moshe Y. Vardi, *A Note on the Reduction of Two-Way Automata to One-Way Automata*][Vardi1989]

`Cslib.Automata.TwoWayDA.Direction.toSignType` (definition, [line 50](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/TwoWayDA/ToTwoWayNA.lean#L50))

> Maps a `TwoWayDA` head direction to the corresponding `SignType` move of a `TwoWayNA`.

```lean
def Direction.toSignType : Direction → SignType
```

`Cslib.Automata.TwoWayDA.toTwoWayNA` (definition, [line 58](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/TwoWayDA/ToTwoWayNA.lean#L58))

> Views a deterministic two-way automaton `a` as a `TwoWayNA` over
> `TwoWayDA.TapeSymbol Symbol`.

```lean
def toTwoWayNA (a : TwoWayDA State Symbol) : TwoWayNA State (TapeSymbol Symbol)
```

`Cslib.Automata.TwoWayDA.tapeWord` (definition, [line 66](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/TwoWayDA/ToTwoWayNA.lean#L66))

> The endmarker-delimited tape word `⊢ input ⊣`.

```lean
def tapeWord (input : List Symbol) : List (TapeSymbol Symbol)
```

`Cslib.Automata.TwoWayDA.accepts_iff_toTwoWayNA` (theorem, [line 152](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/TwoWayDA/ToTwoWayNA.lean#L152))

> A `TwoWayDA` accepts `input` iff `a.toTwoWayNA` accepts `tapeWord input`.

```lean
theorem accepts_iff_toTwoWayNA (a : TwoWayDA State Symbol) (input : List Symbol) :
    Accepts a input ↔ Accepts a.toTwoWayNA (tapeWord input)
```

## Depends on

- [Deterministic Two-Way Automaton](basic.md)
- [Nondeterministic Two-Way Automaton](../twowayna/basic.md)

## Sources

- [Cslib/Computability/Automata/TwoWayDA/ToTwoWayNA.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Automata/TwoWayDA/ToTwoWayNA.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Computability.Automata.TwoWayDA.ToTwoWayNA.json)
