---
declaration: theorem
origin: cited
lean: C19Talbot.gaussWeight_odd_normSq, C19Talbot.gaussWeight_even_normSq, C19Talbot.even_nonzero_weight_count, C19Talbot.native_spatial_rational_revival, C19Talbot.native_spatial_quarter_revival
statement: formalized
proof: formalized
---

# Fractional Talbot revivals on a cubic lattice

> At a fixed stable timestep, launch a fixed finite scalar Fourier band on the positive-frequency transverse branch of the centered cubic-lattice update. Removing the zero-mode carrier in the amplitude readout yields rational-time Talbot profiles in the long-wave limit. Reduced fractions have an exact Gauss-weight support rule, and the three-dimensional quarter-time profile has eight weighted translations. On sufficiently fine grids, the sampled amplitude error at committed ticks is bounded by a constant times the squared grid spacing, uniformly on bounded forward slow-time intervals.

*Quoted from the card [LeanPool/projects/fractional-talbot-revivals.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/fractional-talbot-revivals.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C19Talbot.gaussWeight_odd_normSq`](https://leanpool.github.io/lean-pool/LeanPool/C19Talbot/GaussSupport.html#C19Talbot.gaussWeight_odd_normSq) (theorem; a main declaration), declared in [LeanPool/C19Talbot/GaussSupport.lean, line 133](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Talbot/GaussSupport.lean#L133): “Reduced odd fractions have equal nonzero Gauss weights in magnitude.”
- [`C19Talbot.gaussWeight_even_normSq`](https://leanpool.github.io/lean-pool/LeanPool/C19Talbot/GaussSupport.html#C19Talbot.gaussWeight_even_normSq) (theorem; a main declaration), declared in [LeanPool/C19Talbot/GaussSupport.lean, line 216](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Talbot/GaussSupport.lean#L216): “Reduced even fractions have a parity rule for their Gauss weights.”
- [`C19Talbot.even_nonzero_weight_count`](https://leanpool.github.io/lean-pool/LeanPool/C19Talbot/GaussSupport.html#C19Talbot.even_nonzero_weight_count) (theorem; a main declaration), declared in [LeanPool/C19Talbot/GaussSupport.lean, line 291](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Talbot/GaussSupport.lean#L291): “Exactly half the residues have nonzero weight for reduced even denominators.”
- [`C19Talbot.native_spatial_rational_revival`](https://leanpool.github.io/lean-pool/LeanPool/C19Talbot/SpatialRate.html#C19Talbot.native_spatial_rational_revival) (theorem; a main declaration), declared in [LeanPool/C19Talbot/SpatialRate.lean, line 231](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Talbot/SpatialRate.lean#L231): “The carrier-removed amplitude of a fixed positive-frequency transverse packet approaches the three-dimensional rational revival at committed ticks with quadratic grid error.”
- [`C19Talbot.native_spatial_quarter_revival`](https://leanpool.github.io/lean-pool/LeanPool/C19Talbot/SpatialRate.html#C19Talbot.native_spatial_quarter_revival) (theorem; a main declaration), declared in [LeanPool/C19Talbot/SpatialRate.lean, line 251](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Talbot/SpatialRate.lean#L251): “The carrier-removed amplitude of a fixed positive-frequency transverse packet approaches the eight quarter-revival translates at committed ticks with quadratic grid error.”

## Project

- Authors: G. D. Partin.
- Source: *LeanTalbotDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanTalbotDerivation](https://github.com/gpartin/LeanTalbotDerivation), at commit [1a747f09](https://github.com/gpartin/LeanTalbotDerivation/tree/1a747f09e381de0f6479f3cd3bbd06c3958e70e8).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 81Q05, 39A14.
- In Lean Pool: [LeanPool/C19Talbot](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Talbot), from the card [LeanPool/projects/fractional-talbot-revivals.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/fractional-talbot-revivals.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/fractional-talbot-revivals.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/fractional-talbot-revivals.yaml)
- [Lean Pool at e17b2049: LeanPool/C19Talbot](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Talbot)
