---
declaration: module
origin: cited
lean: GlobalGaugeGroup, GlobalGaugeGroup.ofSubmonoid, GlobalGaugeGroup.mem_ofSubmonoid_iff, GlobalGaugeGroup.mem_ofSubmonoid_iff_of_star_mem
statement: formalized
proof: formalized
---

# Global gauge groups

The module `Physlib.ClassicalFieldTheory.GaugeTheory.GlobalGaugeGroup.Basic`, [Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Basic.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Basic.lean): 4 declarations, 3 with a docstring.

> A global gauge group as a closed group of invertible matrices.

## i. Overview

> In a gauge theory, a gauge transformation may vary from one spacetime point to the next, while
> its value at each point lies in one fixed group. In an `SU(2)` gauge theory, for instance, it is
> a function `U(x)` whose value at every point is a unitary `2 × 2` matrix of determinant one.
> That fixed group is the global gauge group of the theory, so called because its own elements
> are the gauge transformations which take the same value at every point.
>
> We take a global gauge group to be a matrix Lie group, a closed subgroup `G` of the invertible
> complex matrices `GL(κ, ℂ)`. This is general enough to include every compact Lie group, and
> with them the gauge groups of the Standard Model.

## ii. Key results

> - `GlobalGaugeGroup` : a closed subgroup of a general linear group.
> - `GlobalGaugeGroup.ofSubmonoid` : the group of units of a closed matrix submonoid.
> - `GlobalGaugeGroup.mem_ofSubmonoid_iff_of_star_mem` : for unitary `S` stable under `†`,
>   membership in the group is membership in `S`.

## iv. References

> * yang-mills-group, *OpenAI-YM-20261028*, `PublicTheory.lean`, the structure `GaugeGroup`,
>   https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicTheory.lean#L22-L33

## A. Global gauge groups

**`GlobalGaugeGroup`**, an abbrev, [line 62](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Basic.lean#L62).

> A global gauge group, a closed subgroup of the general linear group `GL(κ, ℂ)`.

```lean
abbrev GlobalGaugeGroup (κ : Type) [Fintype κ] [DecidableEq κ] : Type
```

## B. Global gauge groups from closed submonoids of matrices

> Groups such as `SU(2)` are specified by matrix equations. When their solutions form a closed
> submonoid, its units form a global gauge group.

**`GlobalGaugeGroup.ofSubmonoid`**, a def, [line 80](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Basic.lean#L80).

> The global gauge group of invertible matrices `g` with `g` and `g⁻¹` in a closed
> submonoid `S`.

```lean
def ofSubmonoid (S : Submonoid (Matrix κ κ ℂ)) (hS : IsClosed (S : Set (Matrix κ κ ℂ))) :
    GlobalGaugeGroup κ
```

**`GlobalGaugeGroup.mem_ofSubmonoid_iff`**, a lemma, [line 85](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Basic.lean#L85).

```lean
lemma mem_ofSubmonoid_iff {S : Submonoid (Matrix κ κ ℂ)} {hS : IsClosed (S : Set (Matrix κ κ ℂ))}
    {g : GeneralLinearGroup κ ℂ} :
    g ∈ (ofSubmonoid S hS).toSubgroup ↔ (g : Matrix κ κ ℂ) ∈ S ∧ (↑g⁻¹ : Matrix κ κ ℂ) ∈ S
```

**`GlobalGaugeGroup.mem_ofSubmonoid_iff_of_star_mem`**, a lemma, [line 91](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Basic.lean#L91).

> For unitary `S` stable under `†`, `g` lies in the group exactly when `g ∈ S`.

```lean
lemma mem_ofSubmonoid_iff_of_star_mem {S : Submonoid (Matrix κ κ ℂ)}
    {hS : IsClosed (S : Set (Matrix κ κ ℂ))} (hU : S ≤ unitaryGroup κ ℂ)
    (hstar : ∀ A ∈ S, star A ∈ S) {g : GeneralLinearGroup κ ℂ} :
    g ∈ (ofSubmonoid S hS).toSubgroup ↔ (g : Matrix κ κ ℂ) ∈ S
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Basic.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Basic.lean)
