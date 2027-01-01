---
declaration: theorem
origin: cited
lean: C19Jeans.native_jeans_pair, C19Jeans.unstable_below_unique_cutoff, C19Jeans.resolved_occupied_roots_close, C19Jeans.standard_wave_form
statement: formalized
proof: formalized
---

# Density instability and the cold-wave Jeans cutoff on a cubic lattice

> On a prepared polarized orbit of the exact centered two-field cubic-lattice update, the density first variation grows for a longer ripple and oscillates for a shorter ripple. A polynomial characterizes the real growing branch. In the weak-occupation limit, the rescaled temporal parameters of exact roots can approach the cold coherent-wave Jeans dispersion at nonzero resolved axis wave numbers.

*Quoted from the card [LeanPool/projects/c19-jeans-instability.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-jeans-instability.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C19Jeans.native_jeans_pair`](https://leanpool.github.io/lean-pool/LeanPool/C19JeansInstability/Witness.html#C19Jeans.native_jeans_pair) (theorem; a main declaration), declared in [LeanPool/C19JeansInstability/Witness.lean, line 115](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19JeansInstability/Witness.lean#L115): “On one exact orbit of a periodic 12 × 12 × 12 lattice, the longer density ripple grows and the shorter density ripple oscillates with bounded amplitude.”
- [`C19Jeans.unstable_below_unique_cutoff`](https://leanpool.github.io/lean-pool/LeanPool/C19JeansInstability/Threshold.html#C19Jeans.unstable_below_unique_cutoff) (theorem; a main declaration), declared in [LeanPool/C19JeansInstability/Threshold.lean, line 116](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19JeansInstability/Threshold.lean#L116): “On an admissible occupied background with well slope below one, the determinant has a positive real temporal root exactly when the positive spatial stencil symbol is below the unique positive cutoff.”
- [`C19Jeans.resolved_occupied_roots_close`](https://leanpool.github.io/lean-pool/LeanPool/C19JeansInstability/ResolvedLimit.html#C19Jeans.resolved_occupied_roots_close) (theorem; a main declaration), declared in [LeanPool/C19JeansInstability/ResolvedLimit.lean, line 194](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19JeansInstability/ResolvedLimit.lean#L194): “For each nonzero resolved axis wave number and each positive tolerance, all sufficiently weak occupations in the admissible family have an exact centered determinant root whose temporal parameter, divided by the squared matter amplitude, lies within that tolerance of the cold-wave spectral parameter.”
- [`C19Jeans.standard_wave_form`](https://leanpool.github.io/lean-pool/LeanPool/C19JeansInstability/ResolvedLimit.html#C19Jeans.standard_wave_form) (theorem; a main declaration), declared in [LeanPool/C19JeansInstability/ResolvedLimit.lean, line 72](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19JeansInstability/ResolvedLimit.lean#L72): “The limiting squared frequency is (48/361) ξ⁴ − 4/3 at resolved axis wave number ξ.”

## Project

- Authors: G. D. Partin.
- Source: *LeanJeansDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanJeansDerivation](https://github.com/gpartin/LeanJeansDerivation), at commit [2e951cf3](https://github.com/gpartin/LeanJeansDerivation/tree/2e951cf3c679f26bfd233023913093be4ff5c7f7).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 37M05, 39A30, 35Q55.
- In Lean Pool: [LeanPool/C19JeansInstability](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19JeansInstability), from the card [LeanPool/projects/c19-jeans-instability.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-jeans-instability.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/c19-jeans-instability.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-jeans-instability.yaml)
- [Lean Pool at e17b2049: LeanPool/C19JeansInstability](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19JeansInstability)
