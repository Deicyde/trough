---
declaration: module
origin: cited
lean: QFT.Wick.Slot, QFT.Wick.Word, QFT.Wick.word, QFT.Wick.Partners, QFT.Wick.compatible
statement: formalized
proof: formalized
---

# Ordered fields of a Wick expansion

The module `PhyslibAlpha.QFT.Wick.Word`, [PhyslibAlpha/QFT/Wick/Word.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Word.lean): 5 declarations, 5 with a docstring.

> Record the field and interaction site of each slot in the ordered product.

## i. Overview

> External observables precede the fields of the interaction vertices.
> Positions distinguish identical fields and retain their original operator order.

## ii. Key results

> - `word` keeps field labels and insertion sites.
> - `compatible` tests the normal-ordered selection rule.

## iv. References

> - Chen, Wang and Xianyu, [Schwinger-Keldysh Diagrammatics for
>   Primordial Perturbations](https://arxiv.org/pdf/1703.10166v2#page=15),
>   Sec. 2.3. [ref: chen2017]

## A. Ordered field positions

**`QFT.Wick.Slot`**, a structure, [line 46](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Word.lean#L46).

> A field position at a vertex. The value none indicates an external insertion.

```lean
structure Slot (α : Type) (n : ℕ) where
  /-- Insertion vertex, or none for an external position. -/
  site : Option (Fin n)
  /-- Field and derivative data at this position. -/
  field : α
  deriving DecidableEq, Repr
```

**`QFT.Wick.Word`**, an abbrev, [line 54](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Word.lean#L54).

> Slots indexed by their place in the Wick word.

```lean
abbrev Word (α : Type) (n : ℕ)
```

**`QFT.Wick.word`**, a def, [line 57](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Word.lean#L57).

> The Wick word for external legs and an ordered choice of monomials.

```lean
def word (ext : List α) (V : Fin n → List α) : Word α n
```

**`QFT.Wick.Partners`**, an abbrev, [line 62](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Word.lean#L62).

> A partner position for every slot. Pairing rules certify validity.

```lean
abbrev Partners (w : Word α n)
```

**`QFT.Wick.compatible`**, a def, [line 65](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Word.lean#L65).

> Test labels only for distinct sites. External insertions share one site.

```lean
def compatible (ok : α → α → Bool) (w : Word α n) (i j : Fin w.length) : Bool
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [PhyslibAlpha/QFT/Wick/Word.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Word.lean)
