---
declaration: theorem
origin: cited
lean: Halving.h_exponent, Halving.kSets_upper, Halving.packing_theorem
statement: formalized
proof: formalized
---

# Almost-linear bounds for halving lines and planar k-sets

> The extremal number of halving lines of an even set in general position has exponent one. The rank-dependent bound for planar k-sets follows from a packing estimate for rotating sweeps at a fixed rank.

*Quoted from the card [LeanPool/projects/planar-halving-lines.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/planar-halving-lines.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Halving.h_exponent`](https://leanpool.github.io/lean-pool/LeanPool/PlanarHalvingLines/Main.html#Halving.h_exponent) (theorem; a main declaration), declared in [LeanPool/PlanarHalvingLines/Main.lean, line 69](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PlanarHalvingLines/Main.lean#L69): “The logarithm of the maximum number of halving lines divided by the logarithm of the set size tends to one through even sizes.” Its source, as the card gives it: “Theorem 1.2”
- [`Halving.kSets_upper`](https://leanpool.github.io/lean-pool/LeanPool/PlanarHalvingLines/KSets.html#Halving.kSets_upper) (theorem; a main declaration), declared in [LeanPool/PlanarHalvingLines/KSets.lean, line 281](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PlanarHalvingLines/KSets.lean#L281): “For every positive ε, an n-point planar set with no three collinear has at most C n k^ε k-sets for every positive k at most n/2, with C depending only on ε.” Its source, as the card gives it: “Theorem 1.3”
- [`Halving.packing_theorem`](https://leanpool.github.io/lean-pool/LeanPool/PlanarHalvingLines/PaperPacking.html#Halving.packing_theorem) (theorem; a main declaration), declared in [LeanPool/PlanarHalvingLines/PaperPacking.lean, line 66](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PlanarHalvingLines/PaperPacking.lean#L66): “For every positive ε, among m intervals of slopes with pairwise disjoint interiors, some interval changes the mark of at most a C m^(-1+ε) proportion of points in a generic sweep at fixed rank.” Its source, as the card gives it: “Theorem 1.4”

## Project

- Authors: Qiyuan (Alex) Gu.
- Source: *Almost-linear upper bounds for halving lines and planar k-sets*, [https://github.com/FireflySentinel/halving-lines/tree/bbc78775fbae5b7fd84a0d43a3240e62ec404d15/lean](https://github.com/FireflySentinel/halving-lines/tree/bbc78775fbae5b7fd84a0d43a3240e62ec404d15/lean), [paper](https://hexagonmath.org/2612.02442v2).
- Project repository: [FireflySentinel/halving-lines](https://github.com/FireflySentinel/halving-lines), at commit [bbc78775](https://github.com/FireflySentinel/halving-lines/tree/bbc78775fbae5b7fd84a0d43a3240e62ec404d15).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 52C10, 52C35, 94A17.
- In Lean Pool: [LeanPool/PlanarHalvingLines](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PlanarHalvingLines), from the card [LeanPool/projects/planar-halving-lines.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/planar-halving-lines.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/planar-halving-lines.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/planar-halving-lines.yaml)
- [Lean Pool at e17b2049: LeanPool/PlanarHalvingLines](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PlanarHalvingLines)
