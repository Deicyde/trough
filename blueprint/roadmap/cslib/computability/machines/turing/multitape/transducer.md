---
catalog: module
lean: Turing.MultiTapeTM.computableInTimeAndSpace_of_subsequential, Turing.MultiTapeTM.computableInTimeAndSpace_of_sequential
statement: formalized
proof: formalized
---

# Turing machine simulation of finite sequential and subsequential transducers

`Cslib.Computability.Machines.Turing.MultiTape.Transducer`, in [Cslib/Computability/Machines/Turing/MultiTape/Transducer.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/Turing/MultiTape/Transducer.lean), by Christian Reitwiessner.

> A function on Boolean words computed by a finite sequential or
> subsequential transducer is computable by a multitape Turing machine in zero work space
> and at most one step per input and output symbol, plus one step to halt.
>
> The construction reads the input with the identity machine and transduces its output.
> Sequential transducers use the same construction with empty final output.

`Turing.MultiTapeTM.computableInTimeAndSpace_of_subsequential` (theorem, [line 31](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/Turing/MultiTape/Transducer.lean#L31))

> A function on binary words realized by a finite subsequential transducer is computable
> in time linear in the input and output lengths and in zero work space.

```lean
theorem computableInTimeAndSpace_of_subsequential {State : Type} [Finite State]
    (transducer : SubsequentialTransducer State Bool Bool) (f : List Bool → List Bool)
    (h : ∀ w, transducer.eval w = f w) :
    ComputableInTimeAndSpace f (Function.Embedding.refl _) (Function.Embedding.refl _)
      (fun w => w.length + (f w).length + 1) (fun _ => 0)
```

`Turing.MultiTapeTM.computableInTimeAndSpace_of_sequential` (theorem, [line 42](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/Turing/MultiTape/Transducer.lean#L42))

> A function realized by a finite sequential transducer has the same time and space bounds
> as its subsequential extension with empty final output.

```lean
theorem computableInTimeAndSpace_of_sequential {State : Type} [Finite State]
    (transducer : SequentialTransducer State Bool Bool) (f : List Bool → List Bool)
    (h : ∀ w, transducer.eval w = f w) :
    ComputableInTimeAndSpace f (Function.Embedding.refl _) (Function.Embedding.refl _)
      (fun w => w.length + (f w).length + 1) (fun _ => 0)
```

## Depends on

- [Sequential and subsequential transducers](../../../automata/da/transducer.md)
- [Deterministic Multi-Tape Turing Machines](deterministic.md)

## Proof depends on

- [Complexity of the identity function](combinators/id.md)
- [Transducing the output of a machine](combinators/transduceoutput.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Transducer.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/Turing/MultiTape/Transducer.lean)
- [Declaration ledger](../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Transducer.json)
