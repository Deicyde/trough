---
declaration: theorem
origin: cited
lean: Slopes.Projections.projection_theorem, Slopes.Projections.unrestricted_range, Slopes.Projections.extremal_bounds, Slopes.Projections.no_uniform_constant, Slopes.Projections.relative_example
statement: formalized
proof: formalized
---

# Sum-difference exponents and rational complexity

> For finite rational slope sets containing zero, one and infinity, the least exponent bounding the size of a rational output projection in terms of the largest input projection is also the least entropy exponent. For k additional slopes and least positive rational complexity D of the output, its deficit from two is bounded above and below by explicit positive constants depending on k times 1/D. The development also proves quantitative extremal estimates for power-sum outputs and shows why the lower constant cannot be uniform in k.

*Quoted from the card [LeanPool/projects/rational-slope-exponents.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/rational-slope-exponents.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Slopes.Projections.projection_theorem`](https://leanpool.github.io/lean-pool/LeanPool/RationalSlopeExponents/PaperStatements.html#Slopes.Projections.projection_theorem) (theorem; a main declaration), declared in [LeanPool/RationalSlopeExponents/PaperStatements.lean, line 24](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/RationalSlopeExponents/PaperStatements.lean#L24): “For k additional slopes, the least cardinality and entropy exponents coincide at σ, and 1/(360000(k+1)^2(floor(log₂(4k+2))+3)D) ≤ 2−σ ≤ 6(3k+1)log(2)/D where D is the least positive rational complexity of the output.” Its source, as the card gives it: “Li, Theorem 1 and Proposition 9.”
- [`Slopes.Projections.unrestricted_range`](https://leanpool.github.io/lean-pool/LeanPool/RationalSlopeExponents/PaperStatements.html#Slopes.Projections.unrestricted_range) (theorem; a main declaration), declared in [LeanPool/RationalSlopeExponents/PaperStatements.lean, line 43](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/RationalSlopeExponents/PaperStatements.lean#L43): “For positive k and D, the infimum of the deficits at that number of slopes and complexity is between the general lower bound and 2/(kD+1).” Its source, as the card gives it: “Li, Theorem 8.”
- [`Slopes.Projections.extremal_bounds`](https://leanpool.github.io/lean-pool/LeanPool/RationalSlopeExponents/ProjectionBounds.html#Slopes.Projections.extremal_bounds) (theorem; a main declaration), declared in [LeanPool/RationalSlopeExponents/ProjectionBounds.lean, line 144](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/RationalSlopeExponents/ProjectionBounds.lean#L144): “The infimum of deficits for the power-sum family lies between 1/(92kD) and 2/(kD+1), and is at least the unrestricted infimum.” Its source, as the card gives it: “Li, Theorem 8.”
- [`Slopes.Projections.no_uniform_constant`](https://leanpool.github.io/lean-pool/LeanPool/RationalSlopeExponents/PaperStatements.html#Slopes.Projections.no_uniform_constant) (theorem; a main declaration), declared in [LeanPool/RationalSlopeExponents/PaperStatements.lean, line 54](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/RationalSlopeExponents/PaperStatements.lean#L54): “No positive lower-bound constant multiplying 1/D works uniformly in the number of additional slopes.” Its source, as the card gives it: “Li, Theorem 8.”
- [`Slopes.Projections.relative_example`](https://leanpool.github.io/lean-pool/LeanPool/RationalSlopeExponents/RelativeExample.html#Slopes.Projections.relative_example) (theorem; a main declaration), declared in [LeanPool/RationalSlopeExponents/RelativeExample.lean, line 48](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/RationalSlopeExponents/RelativeExample.lean#L48): “For each positive m, the slope 2^(2m) has complexity m when the additional input is 2, and complexity one when it is 2^(2m)−1.” Its source, as the card gives it: “Li, Section 1.1.”

## Project

- Authors: Eric Li.
- Source: *A proof of Tao's conjecture on sum-difference exponents and rational complexity* by Eric Li, [https://github.com/ericlisg/sum-difference-exponents-lean/blob/6e49e976ed5a6e70f8c7c5b726cc3ec2c50dbd8d/sum-difference-exponents-paper.pdf](https://github.com/ericlisg/sum-difference-exponents-lean/blob/6e49e976ed5a6e70f8c7c5b726cc3ec2c50dbd8d/sum-difference-exponents-paper.pdf).
- Project repository: [ericlisg/sum-difference-exponents-lean](https://github.com/ericlisg/sum-difference-exponents-lean), at commit [6e49e976](https://github.com/ericlisg/sum-difference-exponents-lean/tree/6e49e976ed5a6e70f8c7c5b726cc3ec2c50dbd8d).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 11B30, 28A78, 94A17.
- In Lean Pool: [LeanPool/RationalSlopeExponents](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/RationalSlopeExponents), from the card [LeanPool/projects/rational-slope-exponents.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/rational-slope-exponents.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/rational-slope-exponents.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/rational-slope-exponents.yaml)
- [Lean Pool at 51313807: LeanPool/RationalSlopeExponents](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/RationalSlopeExponents)
