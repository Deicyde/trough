---
catalog: module
lean: Cslib.LTS.Example.countdownLTS, Cslib.LTS.Example.countdownLTS_terminating, Cslib.LTS.Example.countdownLTS_not_bounded, Cslib.LTS.Example.successorLTS, Cslib.LTS.Example.successorLTS_acyclic, Cslib.LTS.Example.successorLTS_not_terminating, Cslib.LTS.Example.selfLoopLTS, Cslib.LTS.Example.selfLoopLTS_not_acyclic
statement: formalized
proof: formalized
---

# Examples separating boundedness, termination, and acyclicity

`Cslib.Foundations.Semantics.LTS.ExampleTermination`, in [Cslib/Foundations/Semantics/LTS/ExampleTermination.lean](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/ExampleTermination.lean), by Samuel Schlesinger.

> On infinite state spaces, boundedness, termination, and acyclicity are distinct properties.
> This file gives concrete LTSs witnessing that the converses in
> `Bounded → Terminating → Acyclic` do not hold in general.

`Cslib.LTS.Example.countdownLTS` (definition, [line 27](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/ExampleTermination.lean#L27))

> The countdown LTS takes a natural number to its predecessor.

```lean
def countdownLTS : LTS ℕ Unit
```

`Cslib.LTS.Example.countdownLTS_terminating` (instance, [line 30](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/ExampleTermination.lean#L30))

```lean
instance countdownLTS_terminating : countdownLTS.Terminating
```

`Cslib.LTS.Example.countdownLTS_not_bounded` (theorem, [line 47](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/ExampleTermination.lean#L47))

> The countdown LTS is not bounded.

```lean
theorem countdownLTS_not_bounded : ¬ countdownLTS.Bounded
```

`Cslib.LTS.Example.successorLTS` (definition, [line 52](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/ExampleTermination.lean#L52))

> The successor LTS takes each natural number to its successor.

```lean
def successorLTS : LTS ℕ Unit
```

`Cslib.LTS.Example.successorLTS_acyclic` (instance, [line 63](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/ExampleTermination.lean#L63))

```lean
instance successorLTS_acyclic : successorLTS.Acyclic
```

`Cslib.LTS.Example.successorLTS_not_terminating` (theorem, [line 67](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/ExampleTermination.lean#L67))

> The successor LTS is not terminating.

```lean
theorem successorLTS_not_terminating : ¬ successorLTS.Terminating
```

`Cslib.LTS.Example.selfLoopLTS` (definition, [line 73](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/ExampleTermination.lean#L73))

> The self-loop LTS has a transition from its unique state to itself.

```lean
def selfLoopLTS : LTS Unit Unit
```

`Cslib.LTS.Example.selfLoopLTS_not_acyclic` (theorem, [line 77](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/ExampleTermination.lean#L77))

> The self-loop LTS is not acyclic.

```lean
theorem selfLoopLTS_not_acyclic : ¬ selfLoopLTS.Acyclic
```

## Depends on

- [Labelled Transition System (LTS)](basic.md)

## Proof depends on

- [Termination (well-foundedness) properties of relations](../../relation/termination.md)

## Sources

- [Cslib/Foundations/Semantics/LTS/ExampleTermination.lean at 131fe0f9](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/ExampleTermination.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Foundations.Semantics.LTS.ExampleTermination.json)
