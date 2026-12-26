---
catalog: module
lean: Cslib.PetriNet.WeightedNet.toMarkingLTS, Cslib.PetriNet.WeightedNet.toMarkingLTS_tr_iff, Cslib.PetriNet.WeightedNet.toMarkingLTS_enabled_iff_exists_tr, Cslib.PetriNet.WeightedNet.isDead_iff_toMarkingLTS_isTerminal
statement: formalized
proof: formalized
---

# Marking transition systems

`Cslib.Computability.PetriNet.MarkingLTS`, in [Cslib/Computability/PetriNet/MarkingLTS.lean](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/MarkingLTS.lean), by Franck Cassez.

> Provides the labelled transition system of a weighted P/T net. Its states
> are markings, its labels are net transitions, and its steps are valid firings.

`Cslib.PetriNet.WeightedNet.toMarkingLTS` (definition, [line 28](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/MarkingLTS.lean#L28))

> The semantics of `net` is a labelled transition system over all
> markings. Transitions of the weighted P/T net are the labels of the transition
> system.

```lean
def toMarkingLTS : Cslib.LTS (Marking P) T
```

`Cslib.PetriNet.WeightedNet.toMarkingLTS_tr_iff` (theorem, [line 33](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/MarkingLTS.lean#L33))

> A transition of the semantics is exactly a firing of the weighted P/T net.

```lean
theorem toMarkingLTS_tr_iff (src : Marking P) (t : T) (tgt : Marking P) :
    net.toMarkingLTS.Tr src t tgt ↔ net.Fires src t tgt
```

`Cslib.PetriNet.WeightedNet.toMarkingLTS_enabled_iff_exists_tr` (theorem, [line 39](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/MarkingLTS.lean#L39))

> A transition is enabled at a marking exactly when the marking LTS has an
> outgoing edge carrying that transition as its label.

```lean
theorem toMarkingLTS_enabled_iff_exists_tr :
    net.Enabled m t ↔ ∃ m', net.toMarkingLTS.Tr m t m'
```

`Cslib.PetriNet.WeightedNet.isDead_iff_toMarkingLTS_isTerminal` (theorem, [line 53](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/MarkingLTS.lean#L53))

> A marking is dead in the weighted P/T net exactly when it is terminal in the
> marking LTS.

```lean
theorem isDead_iff_toMarkingLTS_isTerminal :
    net.IsDead m ↔ net.toMarkingLTS.IsTerminal m
```

## Depends on

- [Weighted P/T nets](basic.md)
- [Labelled Transition System (LTS)](../../foundations/semantics/lts/basic.md)

## Sources

- [Cslib/Computability/PetriNet/MarkingLTS.lean at 2fd7d778](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/MarkingLTS.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Computability.PetriNet.MarkingLTS.json)
