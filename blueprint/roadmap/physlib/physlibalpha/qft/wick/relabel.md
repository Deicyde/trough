---
declaration: module
origin: cited
lean: QFT.Wick.permute_pairing, QFT.Wick.countP_internal_map, QFT.Wick.countP_internal_eq, QFT.Wick.PairingRule.permute_vertices_mem_select, QFT.Wick.PairingRule.permute_mem_select, QFT.Wick.PairingRule.relabel_mem_select, QFT.Wick.PairingRule.sum_diagram_weights
statement: formalized
proof: formalized
---

# Relabelling slots and vertices in Wick diagrams

The module `PhyslibAlpha.QFT.Wick.Relabel`, [PhyslibAlpha/QFT/Wick/Relabel.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Relabel.lean): 7 declarations, 7 with a docstring; 3 private, not shown.

> Relabel slots and vertices while preserving connected contractions at fixed loop order.

## i. Overview

> An exchange of identical slots can reverse which endpoint of a line comes first.
> Counting both ends of each internal line removes this ordering dependence. The total
> number of internal lines and the number crossing each vertex cut are then invariant.
> The diagram sum applies to any group of such exchanges with invariant weights.

## ii. Key results

> - `countP_internal_eq` preserves every symmetric test on internal lines.
> - `PairingRule.permute_vertices_mem_select` transports contractions along vertex permutations.
> - `PairingRule.sum_diagram_weights` groups them by diagram at fixed loop order.

## iv. References

> - Chen, Wang and Xianyu, [Schwinger-Keldysh Diagrammatics for
>   Primordial Perturbations](https://arxiv.org/pdf/1703.10166v2#page=15),
>   Sec. 2.3. [ref: chen2017]

## A. Counting internal lines

**`QFT.Wick.permute_pairing`**, a lemma, [line 74](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Relabel.lean#L74).

> Transport a fixed-point-free involution along a permutation of its slots.

```lean
lemma permute_pairing (e : Equiv.Perm (Fin w.length)) (hq : ∀ i, q (e i) = e (p i))
    (hi : Function.Involutive p) (hf : ∀ i, p i ≠ i) :
    Function.Involutive q ∧ ∀ i, q i ≠ i
```

**`QFT.Wick.countP_internal_map`**, a lemma, [line 83](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Relabel.lean#L83).

> A vertex exchange pulls a symmetric test on internal lines back along the vertex map.

```lean
lemma countP_internal_map (e : Equiv.Perm (Fin w.length)) (σ : Equiv.Perm (Fin n))
    (he : ∀ i, (w.get (e i)).site = (w.get i).site.map σ) (hq : ∀ i, q (e i) = e (p i))
    (hi : Function.Involutive p) (hf : ∀ i, p i ≠ i)
    (f : Fin n × Fin n → Bool) (hs : ∀ a b, f (a, b) = f (b, a)) :
    (internal w q).countP f = (internal w p).countP (fun x => f (σ x.1, σ x.2))
```

**`QFT.Wick.countP_internal_eq`**, a lemma, [line 104](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Relabel.lean#L104).

> A slot permutation preserving the sites leaves all unoriented edge counts unchanged.

```lean
lemma countP_internal_eq (e : Equiv.Perm (Fin w.length))
    (he : ∀ i, (w.get (e i)).site = (w.get i).site) (hq : ∀ i, q (e i) = e (p i))
    (hi : Function.Involutive p) (hf : ∀ i, p i ≠ i)
    (f : Fin n × Fin n → Bool) (hs : ∀ a b, f (a, b) = f (b, a)) :
    (internal w q).countP f = (internal w p).countP f
```

## B. Connected contractions at fixed loop order

**`QFT.Wick.PairingRule.permute_vertices_mem_select`**, a lemma, [line 138](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Relabel.lean#L138).

> Transport connected contractions along compatible slot and vertex permutations.
> Pulling each cut back along σ preserves the number of lines crossing it.

```lean
lemma permute_vertices_mem_select (e : Equiv.Perm (Fin w.length)) (σ : Equiv.Perm (Fin n))
    (site : ∀ i, (w.get (e i)).site = (w.get i).site.map σ)
    (allowed : ∀ i j, r.allowed w (e i) (e j) = r.allowed w i j)
    (hq : ∀ i, q (e i) = e (p i)) (hp : p ∈ r.select ℓ w) : q ∈ r.select ℓ w
```

**`QFT.Wick.PairingRule.permute_mem_select`**, a lemma, [line 162](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Relabel.lean#L162).

> Exchanging identical slots at a fixed site preserves every connected contraction sector.

```lean
lemma permute_mem_select (e : Equiv.Perm (Fin w.length))
    (he : ∀ i, w.get (e i) = w.get i) (hq : ∀ i, q (e i) = e (p i))
    (hp : p ∈ r.select ℓ w) : q ∈ r.select ℓ w
```

**`QFT.Wick.PairingRule.relabel_mem_select`**, a lemma, [line 171](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Relabel.lean#L171).

> A group preserving the slot labels acts on the selected contractions.

```lean
lemma relabel_mem_select (he : ∀ g i, w.get (ρ g i) = w.get i)
    (hp : p ∈ r.select ℓ w) (g : G) : relabel ρ g p ∈ r.select ℓ w
```

**`QFT.Wick.PairingRule.sum_diagram_weights`**, a lemma, [line 176](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Relabel.lean#L176).

> At fixed loop order, sum over representatives under exchanges of identical slots.

```lean
lemma sum_diagram_weights [Fintype G] {K : Type} [Field K] [CharZero K]
    (he : ∀ g i, w.get (ρ g i) = w.get i) (weight : Partners w → K)
    (hw : ∀ p ∈ r.select ℓ w, ∀ g, weight (relabel ρ g p) = weight p) :
    (∑ p ∈ (r.select ℓ w).toFinset, weight p) / (Fintype.card G : K) =
      ∑ p ∈ diagramRepresentatives ρ (r.select ℓ w), weight p / symmetryFactor ρ p
```

## Depends on

- [Sums over unlabelled Wick diagrams](diagramsum.md)
- [Wick contractions within interaction vertices](interaction.md)

## Sources

- [PhyslibAlpha/QFT/Wick/Relabel.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/Relabel.lean)
