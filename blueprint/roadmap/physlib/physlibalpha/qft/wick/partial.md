---
declaration: module
origin: cited
lean: QFT.Wick.enumeratePartial, QFT.Wick.partialPairings, QFT.Wick.partialPairings_nodup, QFT.Wick.mem_partialPairings, QFT.Wick.mem_pairings_iff_mem_partialPairings, QFT.Wick.pairings_perm_filter_partialPairings
statement: formalized
proof: formalized
---

# Partial Wick contractions

The module `PhyslibAlpha.QFT.Wick.Partial`, [PhyslibAlpha/QFT/Wick/Partial.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Partial.lean): 6 declarations, 6 with a docstring; 6 private, not shown.

> Enumerate labelled contractions with any number of uncontracted fields.

## i. Overview

> A partner map fixes each uncontracted position. The first unused position chooses
> itself or an eligible partner, and recursion removes the chosen positions.
> The value at that first position distinguishes the branches, so enumeration
> requires no comparison of completed maps.

## ii. Key results

> - `enumeratePartial` can leave a position unpaired. `partialPairings` starts with all slots.
> - `mem_partialPairings` characterizes the output by involutivity and compatibility.
> - `partialPairings_nodup` gives multiplicity one for every labelled contraction.
> - `pairings_perm_filter_partialPairings` recovers the full terms with their multiplicities.

## iv. References

> - Physlib, `Physlib.QFT.PerturbationTheory.WickContraction.Basic`, disjoint pairs of positions.

## A. Choosing a partner

## B. Enumeration without repetition

**`QFT.Wick.enumeratePartial`**, a def, [line 101](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Partial.lean#L101).

> Allow k choices, counting each pair and each field left uncontracted once.

```lean
def enumeratePartial (ok : α → α → Bool) : ℕ → List α → List (α → α)
```

## C. Partial and complete contractions

**`QFT.Wick.partialPairings`**, a def, [line 171](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Partial.lean#L171).

> Labelled partial contractions. A fixed point denotes an uncontracted field.

```lean
def partialPairings (ok : Fin n → Fin n → Bool) : List (Fin n → Fin n)
```

**`QFT.Wick.partialPairings_nodup`**, a lemma, [line 175](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Partial.lean#L175).

> Each labelled choice of disjoint pairs occurs at most once.

```lean
lemma partialPairings_nodup (ok : Fin n → Fin n → Bool) : (partialPairings ok).Nodup
```

**`QFT.Wick.mem_partialPairings`**, a lemma, [line 181](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Partial.lean#L181).

> Eligibility is tested at both ends of each pair and ignored at uncontracted fields.

```lean
lemma mem_partialPairings :
    p ∈ partialPairings ok ↔ Function.Involutive p ∧ ∀ i, p i ≠ i → ok i (p i) = true
```

**`QFT.Wick.mem_pairings_iff_mem_partialPairings`**, a lemma, [line 187](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Partial.lean#L187).

> A fully contracted term is a partial contraction with no uncontracted fields.

```lean
lemma mem_pairings_iff_mem_partialPairings :
    p ∈ pairings ok ↔ p ∈ partialPairings ok ∧ ∀ i, p i ≠ i
```

**`QFT.Wick.pairings_perm_filter_partialPairings`**, a lemma, [line 194](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Partial.lean#L194).

> Discarding terms with uncontracted fields recovers the complete pairings up to list order.

```lean
lemma pairings_perm_filter_partialPairings (ok : Fin n → Fin n → Bool) :
    (pairings ok).Perm ((partialPairings ok).filter fun p => decide (∀ i, p i ≠ i))
```

## Depends on

- [Complete Wick pairings](pairing.md)

## Sources

- [PhyslibAlpha/QFT/Wick/Partial.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Partial.lean)
