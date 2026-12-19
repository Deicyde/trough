---
catalog: module
lean: Cslib.ωSequence.infOcc, Cslib.ωSequence.frequently_iff_strictMono, Cslib.ωSequence.frequently_in_finite_type, Cslib.ωSequence.frequently_in_strictMono, Cslib.ωSequence.strictMono_of_infinite
statement: formalized
proof: formalized
---

# Infinite occurrences

`Cslib.Foundations.Data.OmegaSequence.InfOcc`, in [Cslib/Foundations/Data/OmegaSequence/InfOcc.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/OmegaSequence/InfOcc.lean), by Ching-Tsun Chou.

`Cslib.ωSequence.infOcc` (definition, [line 31](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/OmegaSequence/InfOcc.lean#L31))

> The set of elements that appear infinitely often in an ω-sequence.

```lean
def infOcc (xs : ωSequence α) : Set α
```

`Cslib.ωSequence.frequently_iff_strictMono` (theorem, [line 35](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/OmegaSequence/InfOcc.lean#L35))

> An alternative characterization of "infinitely often".

```lean
theorem frequently_iff_strictMono {p : ℕ → Prop} :
    (∃ᶠ n in atTop, p n) ↔ ∃ f : ℕ → ℕ, StrictMono f ∧ ∀ m, p (f m)
```

`Cslib.ωSequence.frequently_in_finite_type` (theorem, [line 47](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/OmegaSequence/InfOcc.lean#L47))

> In a finite type, the elements of a set occurs infinitely often iff
> some element in the set occurs infinitely often.

```lean
theorem frequently_in_finite_type [Finite α] {s : Set α} {xs : ωSequence α} :
    (∃ᶠ k in atTop, xs k ∈ s) ↔ ∃ x ∈ s, ∃ᶠ k in atTop, xs k = x
```

`Cslib.ωSequence.frequently_in_strictMono` (theorem, [line 54](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/OmegaSequence/InfOcc.lean#L54))

> If `p` is true infinitely often, then `p` is true in infinitely many segments
> of any strictly monotonic function `f`.

```lean
theorem frequently_in_strictMono {p : ℕ → Prop} {f : ℕ → ℕ}
    (hm : StrictMono f) (hf : ∃ᶠ k in atTop, p k) :
    ∃ᶠ n in atTop, ∃ k, k < f (n + 1) - f n ∧ p (f n + k)
```

`Cslib.ωSequence.strictMono_of_infinite` (theorem, [line 71](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/OmegaSequence/InfOcc.lean#L71))

> Every infinite subset of ℕ is the range of a strictly monotonic function from ℕ to ℕ.

```lean
theorem strictMono_of_infinite {ns : Set ℕ} (h : ns.Infinite) :
    ∃ φ : ℕ → ℕ, StrictMono φ ∧ range φ = ns
```

## Depends on

- [Definition of `ωSequence` and functions on infinite sequences](defs.md)

## Proof depends on

- [Segments defined by a strictly monotonic function on Nat](../nat/segment.md)

## Sources

- [Cslib/Foundations/Data/OmegaSequence/InfOcc.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Foundations/Data/OmegaSequence/InfOcc.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Foundations.Data.OmegaSequence.InfOcc.json)
