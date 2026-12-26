---
catalog: module
lean: Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_inl, Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_inr, Turing.MultiTapeTM.ComputableInTimeAndSpace.option_some, Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_isLeft, Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_isRight, Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_swap, Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_getLeft?, Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_getRight?, Turing.MultiTapeTM.ComputableInTimeAndSpace.option_isSome, Turing.MultiTapeTM.ComputableInTimeAndSpace.option_isNone, Turing.MultiTapeTM.computableInTimeAndSpace_option_isSome, Turing.MultiTapeTM.computableInTimeAndSpace_option_isNone, Turing.MultiTapeTM.ComputableInTimeAndSpace.option_getD
statement: formalized
proof: formalized
---

# Complexity of sums and options

`Cslib.Computability.Machines.Turing.MultiTape.Encodings.Sum`, in [Cslib/Computability/Machines/Turing/MultiTape/Encodings/Sum.lean](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Sum.lean), by Christian Reitwiessner.

> The accessors of the sum and option encodings `Cslib.Encoding.encSum` and
> `Cslib.Encoding.encOption` only inspect or change the tag bit of a code word. They are computable
> in linear time and zero space, independently of the encodings of the components. The constructors
> prepend a tag bit to the output of a machine computing the component. All accessors also apply to
> computed outputs, so they can be chained.
>
> ## Main results
>
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_inl`,
>   `Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_inr`,
>   `Turing.MultiTapeTM.ComputableInTimeAndSpace.option_some`: the constructors, applied to a
>   computable function.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_isLeft`,
>   `Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_isRight`,
>   `Turing.MultiTapeTM.ComputableInTimeAndSpace.option_isSome`,
>   `Turing.MultiTapeTM.ComputableInTimeAndSpace.option_isNone`: the tests.
> * `Turing.MultiTapeTM.computableInTimeAndSpace_option_isSome`,
>   `Turing.MultiTapeTM.computableInTimeAndSpace_option_isNone`: the tests of the input, in constant
>   time.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_swap`: swapping the components of a sum.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_getLeft?`,
>   `Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_getRight?`,
>   `Turing.MultiTapeTM.ComputableInTimeAndSpace.option_getD`: the partial accessors.

> ### Constructors

`Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_inl` (theorem, [line 55](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Sum.lean#L55))

> `Sum.inl` of a computable function prepends the left tag to its output, in time at
> most `2 * t + 1` and the same space.

```lean
theorem ComputableInTimeAndSpace.sum_inl {f : γ → α}
    (h : ComputableInTimeAndSpace f encIn enc₁ t s) :
    ComputableInTimeAndSpace (fun x => (Sum.inl (f x) : α ⊕ β)) encIn (encSum enc₁ enc₂)
      (fun x => 2 * t x + 1) s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_inr` (theorem, [line 63](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Sum.lean#L63))

> `Sum.inr` of a computable function prepends the right tag to its output, in time at
> most `2 * t + 1` and the same space.

```lean
theorem ComputableInTimeAndSpace.sum_inr {f : γ → β}
    (h : ComputableInTimeAndSpace f encIn enc₂ t s) :
    ComputableInTimeAndSpace (fun x => (Sum.inr (f x) : α ⊕ β)) encIn (encSum enc₁ enc₂)
      (fun x => 2 * t x + 1) s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.option_some` (theorem, [line 71](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Sum.lean#L71))

> `some` of a computable function prepends the presence tag to its output, in time at most
> `2 * t + 1` and the same space.

```lean
theorem ComputableInTimeAndSpace.option_some {f : γ → α}
    (h : ComputableInTimeAndSpace f encIn enc₁ t s) :
    ComputableInTimeAndSpace (fun x => some (f x)) encIn (encOption enc₁)
      (fun x => 2 * t x + 1) s
```

> ### Sums

`Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_isLeft` (theorem, [line 80](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Sum.lean#L80))

> Applying `Sum.isLeft` to a computable sum adds at most one step and uses the same space.

```lean
theorem ComputableInTimeAndSpace.sum_isLeft {f : γ → α ⊕ β}
    (h : ComputableInTimeAndSpace f encIn (encSum enc₁ enc₂) t s := by
      exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => (f x).isLeft) encIn encBool (fun x => t x + 1) s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_isRight` (theorem, [line 88](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Sum.lean#L88))

> Applying `Sum.isRight` to a computable sum adds at most one step and uses the same space.

```lean
theorem ComputableInTimeAndSpace.sum_isRight {f : γ → α ⊕ β}
    (h : ComputableInTimeAndSpace f encIn (encSum enc₁ enc₂) t s := by
      exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => (f x).isRight) encIn encBool (fun x => t x + 1) s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_swap` (theorem, [line 96](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Sum.lean#L96))

> Applying `Sum.swap` to a computable sum preserves both bounds.

```lean
theorem ComputableInTimeAndSpace.sum_swap {f : γ → α ⊕ β}
    (h : ComputableInTimeAndSpace f encIn (encSum enc₁ enc₂) t s := by
      exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => (f x).swap) encIn (encSum enc₂ enc₁) t s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_getLeft?` (theorem, [line 104](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Sum.lean#L104))

> Applying `Sum.getLeft?` to a computable sum adds at most one step and uses the same space.

```lean
theorem ComputableInTimeAndSpace.sum_getLeft? {f : γ → α ⊕ β}
    (h : ComputableInTimeAndSpace f encIn (encSum enc₁ enc₂) t s := by
      exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => (f x).getLeft?) encIn (encOption enc₁)
      (fun x => t x + 1) s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.sum_getRight?` (theorem, [line 113](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Sum.lean#L113))

> Applying `Sum.getRight?` to a computable sum adds at most one step and uses the same space.

```lean
theorem ComputableInTimeAndSpace.sum_getRight? {f : γ → α ⊕ β}
    (h : ComputableInTimeAndSpace f encIn (encSum enc₁ enc₂) t s := by
      exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => (f x).getRight?) encIn (encOption enc₂)
      (fun x => t x + 1) s
```

> ### Options

`Turing.MultiTapeTM.ComputableInTimeAndSpace.option_isSome` (theorem, [line 125](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Sum.lean#L125))

> Applying `Option.isSome` to a computable option adds at most one step and uses the same
> space.

```lean
theorem ComputableInTimeAndSpace.option_isSome {f : γ → Option α}
    (h : ComputableInTimeAndSpace f encIn (encOption enc₁) t s := by
      exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => (f x).isSome) encIn encBool (fun x => t x + 1) s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.option_isNone` (theorem, [line 134](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Sum.lean#L134))

> Applying `Option.isNone` to a computable option adds at most one step and uses the same
> space.

```lean
theorem ComputableInTimeAndSpace.option_isNone {f : γ → Option α}
    (h : ComputableInTimeAndSpace f encIn (encOption enc₁) t s := by
      exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => (f x).isNone) encIn encBool (fun x => t x + 1) s
```

`Turing.MultiTapeTM.computableInTimeAndSpace_option_isSome` (theorem, [line 143](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Sum.lean#L143))

> `Option.isSome` is computable in constant time and zero space, since it is constant except on
> `none`.

```lean
theorem computableInTimeAndSpace_option_isSome :
    ComputableInTimeAndSpaceOfLength (Option.isSome : Option α → Bool) (encOption enc₁) encBool
      (fun _ => 5) 0
```

`Turing.MultiTapeTM.computableInTimeAndSpace_option_isNone` (theorem, [line 151](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Sum.lean#L151))

> `Option.isNone` is computable in constant time and zero space, since it is constant except on
> `none`.

```lean
theorem computableInTimeAndSpace_option_isNone :
    ComputableInTimeAndSpaceOfLength (Option.isNone : Option α → Bool) (encOption enc₁) encBool
      (fun _ => 5) 0
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.option_getD` (theorem, [line 159](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Sum.lean#L159))

> Applying `Option.getD` to a computable option adds at most the length of the code of the
> default `d` to the time bound and uses the same space.

```lean
theorem ComputableInTimeAndSpace.option_getD {f : γ → Option α} (d : α)
    (h : ComputableInTimeAndSpace f encIn (encOption enc₁) t s := by
      exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => (f x).getD d) encIn enc₁
      (fun x => t x + (enc₁ d).length) s
```

## Depends on

- [Default encodings](../../../../encoding/basic.md)
- [Deterministic Multi-Tape Turing Machines](../deterministic.md)

## Proof depends on

- [Complexity of Almost Constant Functions](../combinators/almostconstant.md)
- [Complexity of operations on the first bit of a Boolean word](headcases.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Encodings/Sum.lean at 2fd7d778](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Sum.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Encodings.Sum.json)
