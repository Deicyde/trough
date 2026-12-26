---
catalog: module
lean: Cslib.PetriNet.WeightedNet, Cslib.PetriNet.Marking, Cslib.PetriNet.WeightedNet.Enabled, Cslib.PetriNet.WeightedNet.firingResult, Cslib.PetriNet.WeightedNet.firingResult_apply, Cslib.PetriNet.WeightedNet.firingResult_add, Cslib.PetriNet.WeightedNet.IsDead, Cslib.PetriNet.WeightedNet.Fires, Cslib.PetriNet.WeightedNet.Fires.eq_firingResult, Cslib.PetriNet.WeightedNet.enabled_iff_fires_firingResult, Cslib.PetriNet.WeightedNet.fires_is_deterministic
statement: formalized
proof: formalized
---

# Weighted P/T nets

`Cslib.Computability.PetriNet.Basic`, in [Cslib/Computability/PetriNet/Basic.lean](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/Basic.lean), by Franck Cassez.

> Provides basic definitions for a weighted place/transition net (weighted P/T
> net for short)
>
> `N = (P, T, pre, post)`,
>
> where `P` and `T` are the types of places and transitions, and
> `pre, post : P → T → ℕ` are the pre- and post-incidence functions.
> A zero value of `pre` or `post` denotes the absence of the corresponding arc;
> it does not represent an existing arc of weight zero.
>
> A state of the net is given by a *marking*, which assigns a natural number of
> tokens to each place, i.e. a function `P → ℕ`.
>
> The state of the net changes by *firing* transitions.
>
> If a marking contains at least `pre p t` tokens in each place `p`, then the
> transition `t` is *enabled* and can *fire*.
>
> Firing a transition `t` consumes `pre p t` tokens from each place `p` and
> produces `post p t` tokens in each place `p`.
> The result of firing a transition `t` at a marking `M` is the marking `M'`
> given by
>
> ```text
> forall p, M' p = M p - pre p t + post p t.
> ```
>
> This module contains only the one-step semantics of a net. Firing
> sequences and reachability are defined in `PetriNets.Reachability`.
>
> ## Example
>
> A net is usually depicted as a bipartite graph with places (circles) and
> transitions (squares), and weighted arcs connecting them.
> Consider a net with two places `p₁`, `p₂` and one transition `t`:
>
> ```text
>                2          1
>        ( p₁ ) ───▶ [ t ] ───▶ ( p₂ )
> ```
>
> The transition `t` consumes two tokens from `p₁` and produces one token in
> `p₂`. It is enabled in any marking `(x, y)` with `x ≥ 2`, and firing it
> produces the marking `(x - 2, y + 1)`. It is not enabled at `(1, 0)`, because
> `p₁` does not contain enough tokens.
>
> This net corresponds to the tuple `(P, T, pre, post)` with:
>
> - `P = {p₁, p₂}`
> - `T = {t}`
> - `pre` and `post` given by
>
> ```text
> pre p₁ t = 2      post p₁ t = 0
> pre p₂ t = 0      post p₂ t = 1.
> ```
>
> ## References
>
> * W. Reisig, *Understanding Petri Nets: Modeling Techniques, Analysis Methods,
>   Case Studies*, Springer, 2013, especially "The Basic Concepts", pp. 13–24.
>   DOI: 10.1007/978-3-642-33278-4.
> * T. Murata, "Petri Nets: Properties, Analysis and Applications",
>   *Proceedings of the IEEE* 77(4), 1989, pp. 541–580, especially Section II
>   for weighted nets, markings, enabling, and firing.
>   DOI: 10.1109/5.24143.

> ## Nets and markings

`Cslib.PetriNet.WeightedNet` (structure, [line 95](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/Basic.lean#L95))

> A weighted P/T net represented by its pre- and post-incidence functions.
>
> `pre p t` is the number of tokens consumed from place `p` when transition `t`
> fires. `post p t` is the number of tokens produced in `p`.
> In either function, zero denotes the absence of consumption or production of tokens.

```lean
structure WeightedNet (P : Type*) (T : Type*) where
  /-- The number of tokens consumed at each place by each transition. -/
  pre : P → T → ℕ
  /-- The number of tokens produced at each place by each transition. -/
  post : P → T → ℕ
```

`Cslib.PetriNet.Marking` (abbreviation, [line 104](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/Basic.lean#L104))

> A marking assigns a token count to each place.
>
> It is the state of a net: the distribution of tokens across its places.

```lean
abbrev Marking (P : Type*)
```

> ## Enabledness and firing

`Cslib.PetriNet.WeightedNet.Enabled` (definition, [line 114](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/Basic.lean#L114))

> A transition `t` is enabled when every place `p` contains at least the number of
> tokens required by `pre p t`.

```lean
def Enabled (net : WeightedNet P T) (m : Marking P) (t : T) : Prop
```

`Cslib.PetriNet.WeightedNet.firingResult` (definition, [line 127](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/Basic.lean#L127))

> The marking obtained by applying the token update of transition `t` to
> `src`.
>
> This is a total function. It represents the marking that would result
> from firing `t` at `src`, regardless of whether `t` is actually enabled.
>
> If `t` is not enabled, natural-number subtraction may truncate values to zero,
> so the result may not represent a valid firing.
> The relation `net.Fires src t tgt` additionally requires enabledness, in which
> case no truncation occurs.

```lean
def firingResult (net : WeightedNet P T) (src : Marking P) (t : T) : Marking P
```

`Cslib.PetriNet.WeightedNet.firingResult_apply` (theorem, [line 131](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/Basic.lean#L131))

```lean
theorem firingResult_apply (net : WeightedNet P T) (src : Marking P) (t : T) (p : P) :
    net.firingResult src t p = src p - net.pre p t + net.post p t
```

`Cslib.PetriNet.WeightedNet.firingResult_add` (theorem, [line 138](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/Basic.lean#L138))

> For an enabled transition, adding tokens to the source adds the same
> tokens to the firing result.
> note: this is not true if the transition is not enabled.

```lean
theorem firingResult_add (h : net.Enabled m t) (d : Marking P) :
    net.firingResult (m + d) t = net.firingResult m t + d
```

`Cslib.PetriNet.WeightedNet.IsDead` (definition, [line 146](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/Basic.lean#L146))

> A marking `m` is dead when no transition is enabled in `m`.

```lean
def IsDead (net : WeightedNet P T) (m : Marking P) : Prop
```

`Cslib.PetriNet.WeightedNet.Fires` (definition, [line 153](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/Basic.lean#L153))

> The one-step firing relation of the `net`.
>
> `net.Fires m t m'` means that `t` is enabled at `m` and
> `m'` is the marking computed by `net.firingResult m t`.

```lean
def Fires (net : WeightedNet P T) (m : Marking P) (t : T) (m' : Marking P) : Prop
```

`Cslib.PetriNet.WeightedNet.Fires.eq_firingResult` (theorem, [line 158](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/Basic.lean#L158))

> The target of a valid firing is the marking computed by
> `firingResult`.

```lean
theorem Fires.eq_firingResult {m' : Marking P} {t : T}
    (h : net.Fires m t m') : m' = net.firingResult m t
```

`Cslib.PetriNet.WeightedNet.enabled_iff_fires_firingResult` (theorem, [line 164](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/Basic.lean#L164))

> A transition is enabled exactly when it can fire to its computed result.

```lean
theorem enabled_iff_fires_firingResult (net : WeightedNet P T) (m : Marking P) (t : T) :
    net.Enabled m t ↔ net.Fires m t (net.firingResult m t)
```

`Cslib.PetriNet.WeightedNet.fires_is_deterministic` (theorem, [line 173](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/Basic.lean#L173))

> Firing a transition from a marking has a unique result.

```lean
theorem fires_is_deterministic {m₁ m₂ : Marking P} {t : T}
    (h₁ : net.Fires m t m₁) (h₂ : net.Fires m t m₂) : m₁ = m₂
```

## Depends on

Its statements use no other CSLib module's declarations.

## Sources

- [Cslib/Computability/PetriNet/Basic.lean at 2fd7d778](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/PetriNet/Basic.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Computability.PetriNet.Basic.json)
