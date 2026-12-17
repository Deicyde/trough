---
declaration: module
origin: cited
lean: QFT.Wick.PairingRule.integral_sum_automorphism_weights
statement: formalized
proof: formalized
---

# Symmetry factors after integration

The module `PhyslibAlpha.QFT.Wick.IntegratedWeight`, [PhyslibAlpha/QFT/Wick/IntegratedWeight.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/IntegratedWeight.lean): 1 declaration, 1 with a docstring.

> Identify diagram weights under measure-preserving changes of variables.

## i. Overview

> Exchanging two insertions can exchange their integration times or reroute loop momenta.
> Two labelled integrands may therefore agree only after a change of variables. A
> measure-preserving equivalence for each pair of labellings gives equal integrated weights.

## ii. Key results

> - `PairingRule.integral_sum_automorphism_weights` groups the integrated Wick sum by diagram.

## iv. References

> - Chen, Wang and Xianyu, [Schwinger-Keldysh Diagrammatics for
>   Primordial Perturbations](https://arxiv.org/pdf/1703.10166v2#page=15),
>   Sec. 2.3. [ref: chen2017]

## A. The integrated sum over diagrams

**`QFT.Wick.PairingRule.integral_sum_automorphism_weights`**, a lemma, [line 53](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/IntegratedWeight.lean#L53).

> Divide the integral of the labelled sum by the order of the slot group.
> Each representative then contributes its integral divided by its own automorphism count.
> The change of variables may depend on the contraction and the relabelling.

```lean
lemma PairingRule.integral_sum_automorphism_weights (kind : Fin n → β)
    (F : Partners w → X → K) (hint : ∀ p ∈ r.select ℓ w, Integrable (F p) μ)
    (hchange : ∀ p ∈ r.select ℓ w, ∀ e, ∃ τ : X ≃ᵐ X, MeasurePreserving τ μ μ ∧
      F (relabel (slotSymmetries w kind).subtype e p) =ᵐ[μ] F p ∘ τ) :
    (∫ x, ∑ p ∈ (r.select ℓ w).toFinset, F p x ∂μ) / (Fintype.card (slotSymmetries w kind) : K) =
      ∑ p ∈ diagramRepresentatives (slotSymmetries w kind).subtype (r.select ℓ w),
        (∫ x, F p x ∂μ) / automorphismFactor kind p
```

## Depends on

- [Automorphisms of Wick contractions with named external legs](automorphism.md)

## Sources

- [PhyslibAlpha/QFT/Wick/IntegratedWeight.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Wick/IntegratedWeight.lean)
