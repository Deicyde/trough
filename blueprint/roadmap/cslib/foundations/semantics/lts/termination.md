---
catalog: module
lean: Cslib.LTS.Bounded.toTerminating, Cslib.LTS.bounded_terminating, Cslib.LTS.Terminating.toAcyclic, Cslib.LTS.terminating_acyclic, Cslib.LTS.Acyclic.toBoundedUpTo, Cslib.LTS.Acyclic.toBounded, Cslib.LTS.Acyclic.toTerminating, Cslib.LTS.MayTerminate, Cslib.LTS.Stuck
statement: formalized
proof: formalized
---

# Termination of LTS

`Cslib.Foundations.Semantics.LTS.Termination`, in [Cslib/Foundations/Semantics/LTS/Termination.lean](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Termination.lean), by Fabrizio Montesi.

> This module relates global execution bounds, well-founded termination, and acyclicity.

`Cslib.LTS.Bounded.toTerminating` (theorem, [line 32](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Termination.lean#L32))

> Bounded LTSs are terminating.

```lean
theorem Bounded.toTerminating (h : lts.Bounded) : lts.Terminating
```

`Cslib.LTS.bounded_terminating` (instance, [line 52](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Termination.lean#L52))

> A bounded LTS is available as a terminating LTS through typeclass inference.

```lean
instance bounded_terminating [lts.Bounded] : lts.Terminating
```

`Cslib.LTS.Terminating.toAcyclic` (theorem, [line 56](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Termination.lean#L56))

> Terminating LTSs are acyclic.

```lean
theorem Terminating.toAcyclic (h : lts.Terminating) : lts.Acyclic
```

`Cslib.LTS.terminating_acyclic` (instance, [line 60](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Termination.lean#L60))

> A terminating LTS is available as an acyclic LTS through typeclass inference.

```lean
instance terminating_acyclic [lts.Terminating] : lts.Acyclic
```

`Cslib.LTS.Acyclic.toBoundedUpTo` (theorem, [line 65](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Termination.lean#L65))

> On a finite state space, an acyclic LTS has execution length strictly less than the number of
> states.

```lean
theorem Acyclic.toBoundedUpTo [Finite State] (h : lts.Acyclic) :
    lts.BoundedUpTo (Nat.card State)
```

`Cslib.LTS.Acyclic.toBounded` (theorem, [line 78](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Termination.lean#L78))

> On a finite state space, acyclic LTSs are bounded.

```lean
theorem Acyclic.toBounded [Finite State] (h : lts.Acyclic) : lts.Bounded
```

`Cslib.LTS.Acyclic.toTerminating` (theorem, [line 82](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Termination.lean#L82))

> On a finite state space, acyclic LTSs are terminating.

```lean
theorem Acyclic.toTerminating [Finite State] (h : lts.Acyclic) : lts.Terminating
```

`Cslib.LTS.MayTerminate` (definition, [line 87](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Termination.lean#L87))

> A state 'may terminate' if it can reach a terminated state. The definition of `Terminated`
> is a parameter.

```lean
def MayTerminate (s : State) : Prop
```

`Cslib.LTS.Stuck` (definition, [line 91](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Termination.lean#L91))

> A state 'is stuck' if it is not terminated and cannot go forward. The definition of `Terminated`
> is a parameter.

```lean
def Stuck (s : State) : Prop
```

## Depends on

- [Labelled Transition System (LTS)](basic.md)

## Proof depends on

- [Termination (well-foundedness) properties of relations](../../relation/termination.md)
- [Finite executions of LTS](execution.md)

## Sources

- [Cslib/Foundations/Semantics/LTS/Termination.lean at 131fe0f9](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Semantics/LTS/Termination.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Foundations.Semantics.LTS.Termination.json)
