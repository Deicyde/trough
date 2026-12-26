---
catalog: module
lean: Turing.MultiTapeTM.ComputableInTimeAndSpace.list_cons, Turing.MultiTapeTM.ComputableInTimeAndSpace.list_append, Turing.MultiTapeTM.ComputableInTimeAndSpace.list_singleton, Turing.MultiTapeTM.ComputableInTimeAndSpace.list_tail, Turing.MultiTapeTM.ComputableInTimeAndSpace.list_headD, Turing.MultiTapeTM.ComputableInTimeAndSpace.list_flatten, Turing.MultiTapeTM.ComputableInTimeAndSpace.list_isEmpty, Turing.MultiTapeTM.computableInTimeAndSpace_list_isEmpty
statement: formalized
proof: formalized
---

# Complexity of lists

`Cslib.Computability.Machines.Turing.MultiTape.Encodings.List`, in [Cslib/Computability/Machines/Turing/MultiTape/Encodings/List.lean](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/List.lean), by Christian Reitwiessner.

> The accessors of the list encoding `Cslib.Encoding.encList` are computable in linear time and zero
> space, independently of the encoding of the elements. Lists are built from machines that compute
> their parts from the same input.
>
> ## Main results
>
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.list_cons`,
>   `Turing.MultiTapeTM.ComputableInTimeAndSpace.list_append`,
>   `Turing.MultiTapeTM.ComputableInTimeAndSpace.list_singleton`: building lists from computable
>   functions.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.list_tail`,
>   `Turing.MultiTapeTM.ComputableInTimeAndSpace.list_headD`,
>   `Turing.MultiTapeTM.ComputableInTimeAndSpace.list_flatten`: accessors of a computable list.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.list_isEmpty`: the emptiness test.
> * `Turing.MultiTapeTM.computableInTimeAndSpace_list_isEmpty`: the emptiness test of the input, in
>   constant time.

> ### Constructors

`Turing.MultiTapeTM.ComputableInTimeAndSpace.list_cons` (theorem, [line 50](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/List.lean#L50))

> Prepending a computable element to a computable list is computable in time `4 * t₁ + t₂ + 4`
> and space `3 * (s₁ + s₂)`: the machine for the element runs with its output delimited, the input
> is rewound, and the machine for the list appends its output.

```lean
theorem ComputableInTimeAndSpace.list_cons {f₁ : γ → α} {f₂ : γ → List α} {t₁ t₂ s₁ s₂ : γ → ℕ}
    (h₁ : ComputableInTimeAndSpace f₁ encIn enc t₁ s₁)
    (h₂ : ComputableInTimeAndSpace f₂ encIn (encList enc) t₂ s₂) :
    ComputableInTimeAndSpace (fun x => f₁ x :: f₂ x) encIn (encList enc)
      (fun x => 4 * t₁ x + t₂ x + 4) (fun x => 3 * (s₁ x + s₂ x))
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.list_append` (theorem, [line 59](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/List.lean#L59))

> Concatenating two computable lists is computable in time `2 * t₁ + t₂ + 2` and space
> `3 * (s₁ + s₂)`: the codes of the lists are concatenated.

```lean
theorem ComputableInTimeAndSpace.list_append {f₁ f₂ : γ → List α} {t₁ t₂ s₁ s₂ : γ → ℕ}
    (h₁ : ComputableInTimeAndSpace f₁ encIn (encList enc) t₁ s₁)
    (h₂ : ComputableInTimeAndSpace f₂ encIn (encList enc) t₂ s₂) :
    ComputableInTimeAndSpace (fun x => f₁ x ++ f₂ x) encIn (encList enc)
      (fun x => 2 * t₁ x + t₂ x + 2) (fun x => 3 * (s₁ x + s₂ x))
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.list_singleton` (theorem, [line 68](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/List.lean#L68))

> The list with one computable element is computable in time `2 * t + 1` and space `s`: its
> code is the delimited code of the element.

```lean
theorem ComputableInTimeAndSpace.list_singleton {f : γ → α} {t s : γ → ℕ}
    (h : ComputableInTimeAndSpace f encIn enc t s) :
    ComputableInTimeAndSpace (fun x => [f x]) encIn (encList enc) (fun x => 2 * t x + 1) s
```

> ### Accessors

`Turing.MultiTapeTM.ComputableInTimeAndSpace.list_tail` (theorem, [line 76](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/List.lean#L76))

> Taking the tail of a computable list preserves both bounds.

```lean
theorem ComputableInTimeAndSpace.list_tail {f : γ → List α} {t s : γ → ℕ}
    (h : ComputableInTimeAndSpace f encIn (encList enc) t s := by
      exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => (f x).tail) encIn (encList enc) t s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.list_headD` (theorem, [line 84](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/List.lean#L84))

> Taking the head of a computable list adds at most the length of the code of the default
> `d` to the time bound and uses the same space.

```lean
theorem ComputableInTimeAndSpace.list_headD {f : γ → List α} {t s : γ → ℕ} (d : α)
    (h : ComputableInTimeAndSpace f encIn (encList enc) t s := by
      exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => (f x).headD d) encIn enc
      (fun x => t x + (enc d).length) s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.list_flatten` (theorem, [line 92](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/List.lean#L92))

> Flattening a computable list of lists preserves both bounds.

```lean
theorem ComputableInTimeAndSpace.list_flatten {f : γ → List (List α)} {t s : γ → ℕ}
    (h : ComputableInTimeAndSpace f encIn (encList (encList enc)) t s := by
      exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => (f x).flatten) encIn (encList enc) t s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.list_isEmpty` (theorem, [line 100](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/List.lean#L100))

> Testing a computable list for emptiness adds at most one step and uses the same space: only
> the first bit of its code is inspected.

```lean
theorem ComputableInTimeAndSpace.list_isEmpty {f : γ → List α} {t s : γ → ℕ}
    (h : ComputableInTimeAndSpace f encIn (encList enc) t s := by
      exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => (f x).isEmpty) encIn encBool (fun x => t x + 1) s
```

`Turing.MultiTapeTM.computableInTimeAndSpace_list_isEmpty` (theorem, [line 114](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/List.lean#L114))

> The emptiness test is computable in constant time and zero space, since it is constant except
> on the empty list.

```lean
theorem computableInTimeAndSpace_list_isEmpty :
    ComputableInTimeAndSpaceOfLength (List.isEmpty : List α → Bool) (encList enc) encBool
      (fun _ => 4) 0
```

## Depends on

- [Default encodings](../../../../encoding/basic.md)
- [Deterministic Multi-Tape Turing Machines](../deterministic.md)

## Proof depends on

- [Complexity of Almost Constant Functions](../combinators/almostconstant.md)
- [Concatenating the outputs of two machines on the same input](../combinators/concatenate.md)
- [Machines on encoded values](basic.md)
- [Complexity of operations on delimited Boolean words](delimit.md)
- [Complexity of operations on the first bit of a Boolean word](headcases.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Encodings/List.lean at 2fd7d778](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/List.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Encodings.List.json)
