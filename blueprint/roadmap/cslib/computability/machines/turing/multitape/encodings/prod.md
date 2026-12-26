---
catalog: module
lean: Turing.MultiTapeTM.ComputableInTimeAndSpace.prod_fst, Turing.MultiTapeTM.ComputableInTimeAndSpace.prod_snd, Turing.MultiTapeTM.ComputableInTimeAndSpace.sigma_fst, Turing.MultiTapeTM.ComputableInTimeAndSpace.prod_mk
statement: formalized
proof: formalized
---

# Complexity of pairs

`Cslib.Computability.Machines.Turing.MultiTape.Encodings.Prod`, in [Cslib/Computability/Machines/Turing/MultiTape/Encodings/Prod.lean](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Prod.lean), by Christian Reitwiessner.

> The components of a pair and the first component of a dependent pair are obtained from the code of
> the pair in linear time and zero space, independently of the encodings of the components. A pair
> is formed from two machines that compute its components from the same input.
>
> ## Main results
>
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.prod_fst`,
>   `Turing.MultiTapeTM.ComputableInTimeAndSpace.prod_snd`: the components of a computable pair,
>   within the bounds of the pair.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.sigma_fst`: the first component of a
>   computable dependent pair.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.prod_mk`: pairing two computable functions.

`Turing.MultiTapeTM.ComputableInTimeAndSpace.prod_fst` (theorem, [line 39](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Prod.lean#L39))

> The first component of a computable pair is computable within the same bounds.

```lean
theorem ComputableInTimeAndSpace.prod_fst {f : γ → α × β} {encIn : γ ↪ List Bool} {t s : γ → ℕ}
    (h : ComputableInTimeAndSpace f encIn (encProd enc₁ enc₂) t s := by
      exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => (f x).1) encIn enc₁ t s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.prod_snd` (theorem, [line 46](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Prod.lean#L46))

> The second component of a computable pair is computable within the same bounds.

```lean
theorem ComputableInTimeAndSpace.prod_snd {f : γ → α × β} {encIn : γ ↪ List Bool} {t s : γ → ℕ}
    (h : ComputableInTimeAndSpace f encIn (encProd enc₁ enc₂) t s := by
      exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => (f x).2) encIn enc₂ t s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.sigma_fst` (theorem, [line 53](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Prod.lean#L53))

> The first component of a computable dependent pair is computable within the same bounds.

```lean
theorem ComputableInTimeAndSpace.sigma_fst {δ : α → Type*} {encδ : ∀ a, δ a ↪ List Bool}
    {f : γ → Sigma δ} {encIn : γ ↪ List Bool} {t s : γ → ℕ}
    (h : ComputableInTimeAndSpace f encIn (encSigma enc₁ encδ) t s := by
      exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => (f x).1) encIn enc₁ t s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.prod_mk` (theorem, [line 63](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Prod.lean#L63))

> Pairing two computable functions is computable in time `4 * t₁ + t₂ + 4` and space
> `3 * (s₁ + s₂)`: the first machine runs with its output delimited, the input is rewound, and the
> second machine appends its output.

```lean
theorem ComputableInTimeAndSpace.prod_mk {f₁ : γ → α} {f₂ : γ → β} {encIn : γ ↪ List Bool}
    {t₁ t₂ s₁ s₂ : γ → ℕ} (h₁ : ComputableInTimeAndSpace f₁ encIn enc₁ t₁ s₁)
    (h₂ : ComputableInTimeAndSpace f₂ encIn enc₂ t₂ s₂) :
    ComputableInTimeAndSpace (fun x => (f₁ x, f₂ x)) encIn (encProd enc₁ enc₂)
      (fun x => 4 * t₁ x + t₂ x + 4) (fun x => 3 * (s₁ x + s₂ x))
```

## Depends on

- [Default encodings](../../../../encoding/basic.md)
- [Deterministic Multi-Tape Turing Machines](../deterministic.md)

## Proof depends on

- [Concatenating the outputs of two machines on the same input](../combinators/concatenate.md)
- [Complexity of operations on delimited Boolean words](delimit.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Encodings/Prod.lean at 2fd7d778](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Prod.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Encodings.Prod.json)
