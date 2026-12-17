---
declaration: module
origin: cited
lean: QFT.Wick.toInvolution_mem_pairings_iff, QFT.Wick.wickEquiv, QFT.Wick.wickEquiv_symm_val, QFT.Wick.wickEquiv_toInvolution, QFT.Wick.toFullContraction, QFT.Wick.toFullContraction_isFull, QFT.Wick.toFullContraction_toInvolution, QFT.Wick.toFullContraction_of_toInvolution
statement: formalized
proof: formalized
---

# Complete Wick contractions of labelled slots

The module `PhyslibAlpha.QFT.Wick.WickEquiv`, [PhyslibAlpha/QFT/Wick/WickEquiv.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickEquiv.lean): 13 declarations, 5 with a docstring.

> Connect the executable enumeration with Physlib Wick contractions.

## i. Overview

> The equivalence in the main library identifies a full contraction with a
> fixed-point-free involution. This file restricts it to the specified pairing rule.

## ii. Key results

> - `wickEquiv` identifies the generated partner maps with all eligible full contractions.
> - `toFullContraction` gives the native Wick contraction of an eligible partner map.
> - `length_pairings_of_even` and `length_pairings_of_odd` count unrestricted full contractions
>   of n labelled fields. There are (n − 1)!! for even n and none for odd n.

## iv. References

> - Chen, Wang and Xianyu, [Schwinger-Keldysh Diagrammatics for
>   Primordial Perturbations](https://arxiv.org/pdf/1703.10166v2#page=15),
>   Sec. 2.3. [ref: chen2017]

## A. The dictionary

**`QFT.Wick.toInvolution_mem_pairings_iff`**, a lemma, [line 52](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickEquiv.lean#L52).

> A native contraction occurs in the full enumeration exactly when every slot
> is paired and every pair is allowed in both orientations.

```lean
lemma toInvolution_mem_pairings_iff (ok : Fin n → Fin n → Bool) (c : WickContraction n) :
    c.toInvolution.val ∈ pairings ok ↔
      c.IsFull ∧ ∀ i j, {i, j} ∈ c.val → ok i j = true
```

**`QFT.Wick.wickEquiv`**, a def, [line 60](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickEquiv.lean#L60).

> Eligible matchings with their native Physlib full-contraction data.

```lean
def wickEquiv (ok : Fin n → Fin n → Bool) :
    {p // p ∈ pairings ok} ≃
      {c : {w : WickContraction n // w.IsFull} //
        ∀ i, ok i (WickContraction.isFullInvolutionEquiv c |>.1 i) = true}
```

**`QFT.Wick.wickEquiv_symm_val`**, a lemma, [line 84](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickEquiv.lean#L84).

```lean
lemma wickEquiv_symm_val
    (c : {c : {w : WickContraction n // w.IsFull} //
      ∀ i, ok i (WickContraction.isFullInvolutionEquiv c |>.1 i) = true}) :
    ((wickEquiv ok).symm c).val = c.val.val.toInvolution.val
```

**`QFT.Wick.wickEquiv_toInvolution`**, a lemma, [line 89](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickEquiv.lean#L89).

```lean
lemma wickEquiv_toInvolution (q : {q // q ∈ pairings ok}) :
    (wickEquiv ok q).val.val.toInvolution.val = q.val
```

**`QFT.Wick.toFullContraction`**, a def, [line 94](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickEquiv.lean#L94).

> Forget the eligibility and fullness certificates to use Physlib's Wick operations.

```lean
def toFullContraction (hp : p ∈ pairings ok) : WickContraction n
```

**`QFT.Wick.toFullContraction_isFull`**, a lemma, [line 97](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickEquiv.lean#L97).

```lean
lemma toFullContraction_isFull (hp : p ∈ pairings ok) :
    (toFullContraction hp).IsFull
```

**`QFT.Wick.toFullContraction_toInvolution`**, a lemma, [line 101](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickEquiv.lean#L101).

```lean
lemma toFullContraction_toInvolution (hp : p ∈ pairings ok) :
    (toFullContraction hp).toInvolution.val = p
```

**`QFT.Wick.toFullContraction_of_toInvolution`**, a lemma, [line 105](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickEquiv.lean#L105).

```lean
lemma toFullContraction_of_toInvolution (c : WickContraction n)
    (h : c.toInvolution.val ∈ pairings ok) : toFullContraction h = c
```

**`QFT.Wick.partialWickEquiv_of_pairing`**, a lemma, [line 110](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickEquiv.lean#L110).

> A full pairing represents the same native contraction in both enumerations.

```lean
lemma partialWickEquiv_of_pairing (hp : p ∈ pairings ok) :
    (partialWickEquiv ok ⟨p, (mem_pairings_iff_mem_partialPairings.mp hp).1⟩).val =
      toFullContraction hp
```

## B. Counting contractions

**`QFT.Wick.unrestrictedEquiv`**, a def, [line 119](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickEquiv.lean#L119).

> Without species restrictions every full contraction is allowed.

```lean
def unrestrictedEquiv (n : ℕ) :
    {p // p ∈ pairings (n := n) (fun _ _ => true)} ≃
      {w : WickContraction n // w.IsFull}
```

**`QFT.Wick.length_pairings_eq_card_isFull`**, a lemma, [line 124](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickEquiv.lean#L124).

```lean
lemma length_pairings_eq_card_isFull (n : ℕ) :
    (pairings (n := n) (fun _ _ => true)).length =
      Fintype.card {w : WickContraction n // w.IsFull}
```

**`QFT.Wick.length_pairings_of_even`**, a lemma, [line 130](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickEquiv.lean#L130).

```lean
lemma length_pairings_of_even (h : Even n) :
    (pairings (n := n) (fun _ _ => true)).length = (n - 1)‼
```

**`QFT.Wick.length_pairings_of_odd`**, a lemma, [line 134](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickEquiv.lean#L134).

```lean
lemma length_pairings_of_odd (h : Odd n) :
    (pairings (n := n) (fun _ _ => true)).length = 0
```

## Depends on

- [Full contraction](../../../physlib/qft/perturbationtheory/part-03/wickcontraction-isfull.md)
- [Partial partner maps and native Wick contractions](partialwickequiv.md)

## Sources

- [PhyslibAlpha/QFT/Wick/WickEquiv.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/WickEquiv.lean)
