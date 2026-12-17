---
declaration: module
origin: cited
lean: QFT.Wick.slotSymmetries, QFT.Wick.mem_slotSymmetries, QFT.Wick.slotSymmetries_faithful, QFT.Wick.allowedPermutations, QFT.Wick.allowedPermutations_nodup, QFT.Wick.destinations, QFT.Wick.assignSlots, QFT.Wick.slotPermutations
statement: formalized
proof: formalized
---

# Automorphisms of Wick contractions with named external legs

The module `PhyslibAlpha.QFT.Wick.Automorphism`, [PhyslibAlpha/QFT/Wick/Automorphism.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean): 23 declarations (3 instances with no name), 14 with a docstring; 3 private, not shown.

> Construct the allowed relabellings from the fields and interaction types.

## i. Overview

> A slot permutation fixes every external position and transports the fields at each
> interaction vertex together to a vertex of the same type. The vertex type can encode
> the coupling, the contour branch and other insertion data. A vertex permutation serves
> as a witness, so exchanges of empty vertices leave the slot group unchanged.

## ii. Key results

> - `slotSymmetries` gives the faithful group of allowed relabellings.
> - `mem_slotPermutations` characterizes the enumeration by vertex and field.
> - `card_image_stabilizer` removes the multiplicity from an action with a kernel.
> - `PairingRule.slotSymmetries_mem_select` transports connected contractions across vertices.
> - `PairingRule.sum_automorphism_weights` divides each representative by its stabilizer order.

## iv. References

> - Chen, Wang and Xianyu, [Schwinger-Keldysh Diagrammatics for
>   Primordial Perturbations](https://arxiv.org/pdf/1703.10166v2#page=15),
>   Sec. 2.3. [ref: chen2017]

## A. The permutation group of a Wick word

**`QFT.Wick.slotSymmetries`**, a def, [line 55](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L55).

> Permutations fixing named legs and transporting every vertex as a whole.

```lean
def slotSymmetries : Subgroup (Equiv.Perm (Fin w.length))
```

**`QFT.Wick.mem_slotSymmetries`**, a lemma, [line 83](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L83).

```lean
lemma mem_slotSymmetries (e : Equiv.Perm (Fin w.length)) :
    e ∈ slotSymmetries w kind ↔ (∀ i, (w.get i).site = none → e i = i) ∧
    (∀ i, (w.get (e i)).field = (w.get i).field) ∧
    ∃ σ : Equiv.Perm (Fin n), (∀ v, kind (σ v) = kind v) ∧
      ∀ i, (w.get (e i)).site = (w.get i).site.map σ
```

**An instance with no name**, [line 89](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L89).

```lean
instance [DecidableEq α] [DecidableEq β] :
    DecidablePred (· ∈ slotSymmetries w kind)
```

**`QFT.Wick.slotSymmetries_faithful`**, a lemma, [line 93](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L93).

```lean
lemma slotSymmetries_faithful : Function.Injective (slotSymmetries w kind).subtype
```

## B. Enumerating allowed relabellings

**`QFT.Wick.allowedPermutations`**, a def, [line 104](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L104).

> At each step send the first remaining index to an allowed target. Swapping that
> target with the first index reduces the unused positions to the tail of the list.

```lean
def allowedPermutations {ι : Type} [DecidableEq ι] :
    List ι → (ι → ι → Bool) → List (Perm ι)
```

**`QFT.Wick.allowedPermutations_nodup`**, a lemma, [line 155](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L155).

```lean
lemma allowedPermutations_nodup {ι : Type} [DecidableEq ι] {l : List ι}
    (hl : l.Nodup) (ok : ι → ι → Bool) : (allowedPermutations l ok).Nodup
```

**`QFT.Wick.destinations`**, a def, [line 176](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L176).

> Vertex relabellings determine a destination for each slot. Forgetting the permutation
> of empty vertices before assigning fields prevents duplicate slot permutations.

```lean
def destinations [DecidableEq β] : List (Fin w.length → Option (Fin n))
```

**`QFT.Wick.assignSlots`**, a def, [line 181](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L181).

> Assign slots to their prescribed vertices, fixing named legs and matching field labels.

```lean
def assignSlots [DecidableEq α] (d : Fin w.length → Option (Fin n))
```

**`QFT.Wick.slotPermutations`**, a def, [line 194](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L194).

> Each permutation determines its destinations, so the lists can be joined
> without a second duplicate check on permutations of the full word.

```lean
def slotPermutations [DecidableEq α] [DecidableEq β] : Finset (Perm (Fin w.length))
```

**`QFT.Wick.mem_slotPermutations`**, a lemma, [line 208](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L208).

> The constructive enumeration gives exactly the faithful slot group.

```lean
lemma mem_slotPermutations [DecidableEq α] [DecidableEq β] (e : Perm (Fin w.length)) :
    e ∈ slotPermutations w kind ↔ e ∈ slotSymmetries w kind
```

**An instance with no name**, [line 220](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L220).

> Enumerate the allowed slot permutations directly for diagram sums and stabilizers.

```lean
instance (priority := high) [DecidableEq α] [DecidableEq β] :
    Fintype (slotSymmetries w kind)
```

## C. Transporting lines and vertex cuts

**`QFT.Wick.PairingRule.allowed_slotSymmetries`**, a lemma, [line 231](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L231).

> Simultaneously transport both sites of a line and preserve its two field labels.

```lean
lemma PairingRule.allowed_slotSymmetries (r : PairingRule α) (e : slotSymmetries w kind)
    (i j : Fin w.length) : r.allowed w (e.val i) (e.val j) = r.allowed w i j
```

**`QFT.Wick.PairingRule.slotSymmetries_mem_select`**, a lemma, [line 239](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L239).

> Exchanges of entire identical vertices and local permutations of their fields
> preserve the connected sector at fixed loop order, including self-contractions.

```lean
lemma PairingRule.slotSymmetries_mem_select (hp : p ∈ r.select ℓ w)
    (e : slotSymmetries w kind) :
    relabel (slotSymmetries w kind).subtype e p ∈ r.select ℓ w
```

## D. Automorphism factors

**`QFT.Wick.automorphisms`**, a def, [line 253](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L253).

> The subgroup preserving the partner map under conjugation.

```lean
def automorphisms : Subgroup (slotSymmetries w kind)
```

**`QFT.Wick.mem_automorphisms`**, a lemma, [line 257](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L257).

```lean
lemma mem_automorphisms (e : slotSymmetries w kind) :
    e ∈ automorphisms kind p ↔ ∀ i, e.val (p i) = p (e.val i)
```

**An instance with no name**, [line 261](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L261).

```lean
instance : DecidablePred (· ∈ automorphisms kind p)
```

**`QFT.Wick.automorphismFactor`**, a def, [line 267](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L267).

> Order of the group of distinct slot permutations preserving the partner relation.

```lean
def automorphismFactor
```

**`QFT.Wick.automorphismFactor_pos`**, a lemma, [line 269](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L269).

```lean
lemma automorphismFactor_pos : 0 < automorphismFactor kind p
```

**`QFT.Wick.card_automorphisms`**, a lemma, [line 272](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L272).

```lean
lemma card_automorphisms :
    Fintype.card (automorphisms kind p) = automorphismFactor kind p
```

**`QFT.Wick.card_image_stabilizer`**, a lemma, [line 281](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L281).

> Any presentation of the allowed permutations gives the same factor after
> taking the image of the stabilizer, even when several group elements act identically.

```lean
lemma card_image_stabilizer {G : Type} [Group G] [Fintype G]
    (ρ : G →* Equiv.Perm (Fin w.length)) (hρ : ρ.range = slotSymmetries w kind) :
    ((Finset.univ.filter fun g => relabel ρ g p = p).image ρ).card =
      automorphismFactor kind p
```

**`QFT.Wick.card_diagram_mul_automorphismFactor`**, a lemma, [line 301](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L301).

```lean
lemma card_diagram_mul_automorphismFactor :
    (diagram (slotSymmetries w kind).subtype p).card * automorphismFactor kind p =
      Fintype.card (slotSymmetries w kind)
```

**`QFT.Wick.automorphismFactor_eq_of_mem`**, a lemma, [line 307](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L307).

> A diagram's factor is independent of its choice of Wick labelling.

```lean
lemma automorphismFactor_eq_of_mem (hq : q ∈ diagram (slotSymmetries w kind).subtype p) :
    automorphismFactor kind q = automorphismFactor kind p
```

**`QFT.Wick.PairingRule.sum_automorphism_weights`**, a lemma, [line 312](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean#L312).

> The normalized connected sum counts every diagram once with its automorphism divisor.

```lean
lemma PairingRule.sum_automorphism_weights {K : Type} [Field K] [CharZero K]
    (weight : Partners w → K)
    (hw : ∀ p ∈ r.select ℓ w, ∀ e, weight (relabel (slotSymmetries w kind).subtype e p) =
      weight p) :
    (∑ p ∈ (r.select ℓ w).toFinset, weight p) / (Fintype.card (slotSymmetries w kind) : K) =
      ∑ p ∈ diagramRepresentatives (slotSymmetries w kind).subtype (r.select ℓ w),
        weight p / automorphismFactor kind p
```

## Depends on

- [Sums over unlabelled Wick diagrams](diagramsum.md)
- [Wick contractions within interaction vertices](interaction.md)

## Proof depends on

- [Relabelling slots and vertices in Wick diagrams](relabel.md)

## Sources

- [PhyslibAlpha/QFT/Wick/Automorphism.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Automorphism.lean)
