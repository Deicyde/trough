---
catalog: module
lean: Cslib.PetriNet.WeightedNet.FiresSequence, Cslib.PetriNet.WeightedNet.Reachable
statement: formalized
proof: formalized
---

# Petri net reachability

`Cslib.Computability.PetriNet.Reachability`, in [Cslib/Computability/PetriNet/Reachability.lean](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/Reachability.lean), by Franck Cassez.

> Provides finite firing sequences and reachability for weighted P/T nets,
> together with their correspondence to multistep transitions and reachability
> in the marking LTS.

`Cslib.PetriNet.WeightedNet.FiresSequence` (abbreviation, [line 27](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/Reachability.lean#L27))

> `net.FiresSequence src ts tgt` means that firing the transitions in `ts`
> from first to last takes marking `src` to marking `tgt`.

```lean
abbrev WeightedNet.FiresSequence (net : WeightedNet P T) :
    Marking P → List T → Marking P → Prop
```

`Cslib.PetriNet.WeightedNet.Reachable` (abbreviation, [line 33](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/Reachability.lean#L33))

> A marking `tgt` is reachable from `src` if a finite firing sequence
> takes `src` to `tgt`.

```lean
abbrev WeightedNet.Reachable (net : WeightedNet P T) :
    Marking P → Marking P → Prop
```

## Depends on

- [Marking transition systems](markinglts.md)

## Sources

- [Cslib/Computability/PetriNet/Reachability.lean at 2fd7d778](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/Reachability.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Computability.PetriNet.Reachability.json)
