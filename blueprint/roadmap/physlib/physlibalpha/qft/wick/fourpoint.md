---
declaration: module
origin: cited
lean: QFT.Wick.FourPoint.FullFour, QFT.Wick.FourPoint.direct, QFT.Wick.FourPoint.crossed, QFT.Wick.FourPoint.nested, QFT.Wick.FourPoint.fullFour_univ, QFT.Wick.FourPoint.sign_direct, QFT.Wick.FourPoint.sign_crossed, QFT.Wick.FourPoint.sign_nested
statement: formalized
proof: formalized
---

# Four-point Wick expansion

The module `PhyslibAlpha.QFT.Wick.FourPoint`, [PhyslibAlpha/QFT/Wick/FourPoint.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/FourPoint.lean): 9 declarations, 5 with a docstring; 1 private, not shown.

> Compute the three contributions with their exchange signs.

## i. Overview

> The direct pairing requires no exchanges. The crossed pairing moves the third
> operator past the second. The nested pairing moves the fourth past both.

## ii. Key results

> - `Vacuum.fourPoint` evaluates a time-ordered four-field word.

## iv. References

> - Physlib, `WickContraction.sign` and `WickContraction.card_of_isfull_even`.

## A. Full pairings of four slots

**`QFT.Wick.FourPoint.FullFour`**, an abbrev, [line 45](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/FourPoint.lean#L45).

> A complete pairing of four ordered slots.

```lean
abbrev FullFour
```

**`QFT.Wick.FourPoint.direct`**, a def, [line 48](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/FourPoint.lean#L48).

> Consecutive pairs.

```lean
def direct : FullFour
```

**`QFT.Wick.FourPoint.crossed`**, a def, [line 51](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/FourPoint.lean#L51).

> Interleaved pairs.

```lean
def crossed : FullFour
```

**`QFT.Wick.FourPoint.nested`**, a def, [line 54](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/FourPoint.lean#L54).

> The outer pair encloses the inner pair.

```lean
def nested : FullFour
```

**`QFT.Wick.FourPoint.fullFour_univ`**, a lemma, [line 56](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/FourPoint.lean#L56).

```lean
lemma fullFour_univ : (Finset.univ : Finset FullFour) = {direct, crossed, nested}
```

## B. Exchange signs

**`QFT.Wick.FourPoint.sign_direct`**, a lemma, [line 85](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/FourPoint.lean#L85).

```lean
lemma sign_direct :
    WickContraction.sign [a, b, c, d] direct.val = 1
```

**`QFT.Wick.FourPoint.sign_crossed`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/FourPoint.lean#L94).

```lean
lemma sign_crossed :
    WickContraction.sign [a, b, c, d] crossed.val = 𝓢(𝓕 |>ₛ c, 𝓕 |>ₛ b)
```

**`QFT.Wick.FourPoint.sign_nested`**, a lemma, [line 103](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/FourPoint.lean#L103).

```lean
lemma sign_nested :
    WickContraction.sign [a, b, c, d] nested.val = 𝓢(𝓕 |>ₛ d, (𝓕 |>ₛ b) * (𝓕 |>ₛ c))
```

## C. Four-point function

**`QFT.Wick.Vacuum.fourPoint`**, a lemma, [line 123](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/FourPoint.lean#L123).

> Wick expansion for four fields of arbitrary statistics.

```lean
lemma Vacuum.fourPoint {𝓕 : FieldSpecification} (v : Vacuum 𝓕) (a b c d : 𝓕.FieldOp) :
    v.expect (𝓣(ofFieldOpList [a, b, c, d])) =
      v.twoPoint a b * v.twoPoint c d +
      𝓢(𝓕 |>ₛ c, 𝓕 |>ₛ b) * (v.twoPoint a c * v.twoPoint b d) +
      𝓢(𝓕 |>ₛ d, (𝓕 |>ₛ b) * (𝓕 |>ₛ c)) * (v.twoPoint a d * v.twoPoint b c)
```

## Depends on

- [Vacuum expectation of Wick terms](vacuum.md)

## Sources

- [PhyslibAlpha/QFT/Wick/FourPoint.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/FourPoint.lean)
