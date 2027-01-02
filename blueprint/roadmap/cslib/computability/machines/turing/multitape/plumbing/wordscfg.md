---
catalog: module
lean: Turing.tapeOfList, Turing.tapeOfList_ofNat, Turing.tapeOfList_negSucc, Turing.tapeOfList_append_single, Turing.tapeOfList_eq_none_iff, Turing.tapeOfList_nil, Turing.tapeOfList_zero, Turing.Tapes.words
statement: formalized
proof: formalized
---

# Tapes holding words

`Cslib.Computability.Machines.Turing.MultiTape.Plumbing.WordsCfg`, in [Cslib/Computability/Machines/Turing/MultiTape/Plumbing/WordsCfg.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/WordsCfg.lean), by Christian Reitwiessner.

> The normal form in which "tape transformer" machines (cf. `TransformsTapes.lean`) start and finish:
> every work tape holds a word in the cells `0, 1, …` and is blank everywhere else, with every head
> at the start.
>
> ## Main definitions
>
> * `Turing.tapeOfList`: the tape holding exactly a given word.
> * `Turing.Tapes.words`: the tapes holding given words, with every head at the start.

`Turing.tapeOfList` (definition, [line 31](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/WordsCfg.lean#L31))

> A tape containing exactly the symbols of `xs` at positions `0, ..., xs.length - 1`.

```lean
def tapeOfList (xs : List Symbol) : ℤ → Option Symbol
```

`Turing.tapeOfList_ofNat` (lemma, [line 36](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/WordsCfg.lean#L36))

```lean
lemma tapeOfList_ofNat (xs : List Symbol) (n : ℕ) : tapeOfList xs n = xs[n]?
```

`Turing.tapeOfList_negSucc` (lemma, [line 39](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/WordsCfg.lean#L39))

```lean
lemma tapeOfList_negSucc (xs : List Symbol) (n : ℕ) :
    tapeOfList xs (.negSucc n) = none
```

`Turing.tapeOfList_append_single` (lemma, [line 43](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/WordsCfg.lean#L43))

> Appending one symbol writes precisely the cell after the existing word.

```lean
lemma tapeOfList_append_single (xs : List Symbol) (x : Symbol) :
    tapeOfList (xs ++ [x]) = Function.update (tapeOfList xs) (xs.length : ℤ) (some x)
```

`Turing.tapeOfList_eq_none_iff` (lemma, [line 51](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/WordsCfg.lean#L51))

> A cell of `tapeOfList xs` is blank exactly outside the positions `0, …, xs.length - 1`.

```lean
lemma tapeOfList_eq_none_iff (xs : List Symbol) (z : ℤ) :
    tapeOfList xs z = none ↔ z < 0 ∨ (xs.length : ℤ) ≤ z
```

`Turing.tapeOfList_nil` (lemma, [line 57](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/WordsCfg.lean#L57))

> The blank tape holds the empty word.

```lean
lemma tapeOfList_nil : tapeOfList ([] : List Symbol) = fun _ => none
```

`Turing.tapeOfList_zero` (lemma, [line 62](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/WordsCfg.lean#L62))

> The cell at position `0` holds the first symbol of the word.

```lean
lemma tapeOfList_zero (xs : List Symbol) : tapeOfList xs 0 = xs.head?
```

`Turing.Tapes.words` (definition, [line 70](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/WordsCfg.lean#L70))

> The tapes whose work tape `i` holds exactly the word `ws i` with its head at the start, whose
> input head is at the start of the input, with output `out`.

```lean
def Tapes.words (input : List Symbol) (ws : Fin k → List Symbol) (out : List Symbol) :
    Tapes k Symbol input
```

## Depends on

- [Configurations of Multi-Tape Turing Machines](../configuration.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Plumbing/WordsCfg.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/WordsCfg.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Plumbing.WordsCfg.json)
