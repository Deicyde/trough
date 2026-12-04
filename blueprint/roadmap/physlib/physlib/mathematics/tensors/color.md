---
declaration: module
origin: cited
lean: Tensor.Variance, Tensor.Variance.up, Tensor.Variance.down, Tensor.Variance.dual, Tensor.Variance.recUpDown, Tensor.Variance.dual_up, Tensor.Variance.dual_down, Tensor.Color
statement: formalized
proof: formalized
---

# Colors of tensor indices

The module `Physlib.Mathematics.Tensors.Color`, [Physlib/Mathematics/Tensors/Color.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Color.lean): 13 declarations, 13 with a docstring.

> A color gives the kind of an index of a tensor and whether the index is up or down.

## i. Overview

> A color `⟨κ, v⟩` is a kind of index `κ : K` and a variance `v`, `up` or `down`. For real Lorentz
> tensors there is one kind, `()`. The vector index of `v^μ` has color `⟨(), up⟩`, written `.up`
> (`Color.up`), and the covector index of `w_μ` has color `⟨(), down⟩`, written `.down`. Complex
> Lorentz tensors have three kinds, for vectors and for left- and right-handed Weyl fermions.
>
> A tensor has one color per index. A species (`Species.lean`) gives each color a vector space, and a
> tensor is an element of the tensor product of the vector spaces of its indices. Each index has a
> color rather than a vector space, so that the contraction `S.contr c` (`Species.lean`) pairs `V c`
> with `V c.dual`, and an equation of written-out colors holds by `rfl`. When two colors are equal
> only through a proof, vectors are moved between their vector spaces by `S.cast` (`Species.lean`,
> §C).
>
> The dual of `⟨κ, v⟩` is `⟨κ, v.dual⟩`, the same kind with the other variance. A contraction such
> as `v^μ w_μ` pairs an index of color `c` with an index of color `c.dual`. `Color K` is a structure
> rather than the product `K × Variance`, so that a written-out color `⟨κ, up⟩` has the type
> `Color K` and `⟨κ, up⟩.dual` works as dot notation.

## ii. Key results

> - `Variance` : the variance of an index, with `Variance.up`, `Variance.down` and
>   `Variance.dual`.
> - `Variance.recUpDown` : `cases v` splits a variance into `up` and `down`.
> - `Color` : a kind of index and a variance.
> - `Color.dual` : the dual color, and `Color.dual_dual` : `c.dual.dual = c` by `rfl`.
> - `Color.dual_mk`, `Variance.dual_up`, `Variance.dual_down` : `simp` computes the dual of a
>   written-out color, `⟨κ, up⟩.dual = ⟨κ, down⟩`.
> - `dualColorUp`, `dualColorDown` : unification hints, so that Lean finds `c` from `c.dual`.
> - `Color.up`, `Color.down` : the two colors of a species with one kind, written `.up` and `.down`.

## iv. References

> There are no known references for the material in this module.

## A. Variance

> `Variance` is two booleans, and `dual` swaps them. So `c.dual.dual` is `c` by definition, also for
> a variable color `c`, and the vector spaces `V c.dual.dual` and `V c` of a species are the same
> type.

**`Tensor.Variance`**, a structure, [line 72](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Color.lean#L72).

> The variance of an index, up (contravariant, `v^μ`) or down (covariant, `w_μ`).

```lean
structure Variance where
  /-- Whether the index is up. -/
  isUp : Bool
  /-- Whether the index is down. -/
  isDown : Bool
  /-- An index is either up or down. -/
  ne : isUp ≠ isDown
deriving DecidableEq
```

**`Tensor.Variance.up`**, an abbrev, [line 85](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Color.lean#L85).

> An upper index, as in `v^μ`.

```lean
abbrev up : Variance
```

**`Tensor.Variance.down`**, an abbrev, [line 89](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Color.lean#L89).

> A lower index, as in `w_μ`.

```lean
abbrev down : Variance
```

**`Tensor.Variance.dual`**, an abbrev, [line 93](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Color.lean#L93).

> The dual variance, exchanging up and down. It is reducible, as is `Color.dual`, so that instance
> search and unification see `⟨κ, up⟩.dual` as `⟨κ, down⟩` and `c.dual.dual` as `c`.

```lean
abbrev dual (v : Variance) : Variance
```

**`Tensor.Variance.recUpDown`**, a def, [line 98](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Color.lean#L98).

> Case analysis on a variance, `up` or `down`. It is the eliminator of `cases v` and
> `induction v`, so a lemma over a variable variance is proved from its two cases.

```lean
def recUpDown {motive : Variance → Sort*} (up : motive Variance.up)
    (down : motive Variance.down) : (v : Variance) → motive v
```

**`Tensor.Variance.dual_up`**, a lemma, [line 107](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Color.lean#L107).

> The dual of an upper index is a lower index.

```lean
lemma dual_up : up.dual = down
```

**`Tensor.Variance.dual_down`**, a lemma, [line 111](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Color.lean#L111).

> The dual of a lower index is an upper index.

```lean
lemma dual_down : down.dual = up
```

## B. Colors

**`Tensor.Color`**, a structure, [line 123](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Color.lean#L123).

> A color `⟨κ, v⟩`, made of a kind of index `κ : K` and its variance `v`.

```lean
structure Color (K : Type) where
  /-- The kind of index, such as a Lorentz vector index or a left-handed Weyl spinor index. -/
  kind : K
  /-- Whether the index is up or down. -/
  variance : Variance
deriving DecidableEq
```

**`Tensor.Color.dual`**, an abbrev, [line 132](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Color.lean#L132).

> The dual color, with the same kind and the other variance. It is reducible, as is
> `Variance.dual`, so that instance search and unification see `⟨κ, up⟩.dual` as `⟨κ, down⟩`.

```lean
abbrev Color.dual {K : Type} (c : Color K) : Color K
```

**`Tensor.Color.dual_dual`**, a lemma, [line 135](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Color.lean#L135).

> Taking the dual twice gives back the color.

```lean
lemma Color.dual_dual {K : Type} (c : Color K) : c.dual.dual = c
```

**`Tensor.Color.dual_mk`**, a lemma, [line 140](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Color.lean#L140).

> The dual of `⟨κ, v⟩` is `⟨κ, v.dual⟩`. With `Variance.dual_up` and `Variance.dual_down`,
> `simp` computes the dual of a written-out color, `⟨κ, up⟩.dual = ⟨κ, down⟩`.

```lean
lemma Color.dual_mk {K : Type} (κ : K) (v : Variance) :
    (⟨κ, v⟩ : Color K).dual = ⟨κ, v.dual⟩
```

**`Tensor.Color.up`**, an abbrev, [line 155](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Color.lean#L155).

> The upper color of a species with one kind, `⟨(), up⟩`, written `.up` where a `Color Unit` is
> expected.

```lean
abbrev Color.up : Color Unit
```

**`Tensor.Color.down`**, an abbrev, [line 159](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Color.lean#L159).

> The lower color of a species with one kind, `⟨(), down⟩`, written `.down` where a `Color Unit`
> is expected.

```lean
abbrev Color.down : Color Unit
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/Mathematics/Tensors/Color.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Color.lean)
