---
declaration: theorem
origin: cited
lean: KimLiu2401.exists_hypercube_witness, KimLiu2401.no_sublinear_threshold
statement: formalized
proof: formalized
---

# Average-degree lower bounds for hypercube subdivisions

> Answers Problem D of Kim, Liu, Tang, Wang, Yang, and Yang in the negative. For every dimension d ≥ 4, a finite simple graph of average degree at least (15/32768) d 2^d contains no subdivision of the d-dimensional hypercube. The proof counts the edges that cannot be subdivided when the host has few vertices and uses a finite binomially weighted existence argument.

*Quoted from the card [LeanPool/projects/hypercube-subdivisions.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/hypercube-subdivisions.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`KimLiu2401.exists_hypercube_witness`](https://leanpool.github.io/lean-pool/LeanPool/HypercubeSubdivisions/Main.html#KimLiu2401.exists_hypercube_witness) (theorem; a main declaration), declared in [LeanPool/HypercubeSubdivisions/Main.lean, line 688](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/HypercubeSubdivisions/Main.lean#L688): “For every d ≥ 4, there is a nonempty finite simple graph of average degree at least (15/32768) d 2^d with no subdivision of Q_d.” Its source, as the card gives it: “Le’s pinned Solution.lean, exists_hypercube_subdivision_free. Corollary 2 of the research note gives the stronger quantitative bounds in prose.”
- [`KimLiu2401.no_sublinear_threshold`](https://leanpool.github.io/lean-pool/LeanPool/HypercubeSubdivisions/Main.html#KimLiu2401.no_sublinear_threshold) (theorem; a main declaration), declared in [LeanPool/HypercubeSubdivisions/Main.lean, line 741](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/HypercubeSubdivisions/Main.lean#L741): “No function q(d) = o(d 2^d) forces a subdivision of Q_d in every nonempty finite graph of average degree at least q(d).” Its source, as the card gives it: “Kim, Liu, Tang, Wang, Yang, and Yang, Section 1.3, Problem D. The negative answer is in Corollary 2 of Le’s note.”

## Project

- Authors: Linh V. H. Le.
- Source: *Linear extremal average degree for hypercube subdivisions*, [https://github.com/linh-math-proofs/kim-liu-2401-15403-pfdba8942/blob/b9cca5ea1419c2274c53809298b726655faafc18/RESEARCH_NOTE.pdf](https://github.com/linh-math-proofs/kim-liu-2401-15403-pfdba8942/blob/b9cca5ea1419c2274c53809298b726655faafc18/RESEARCH_NOTE.pdf).
- Project repository: [linh-math-proofs/kim-liu-2401-15403-pfdba8942](https://github.com/linh-math-proofs/kim-liu-2401-15403-pfdba8942), at commit [b9cca5ea](https://github.com/linh-math-proofs/kim-liu-2401-15403-pfdba8942/tree/b9cca5ea1419c2274c53809298b726655faafc18).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C35, 05C83, 05C80.
- In Lean Pool: [LeanPool/HypercubeSubdivisions](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/HypercubeSubdivisions), from the card [LeanPool/projects/hypercube-subdivisions.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/hypercube-subdivisions.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/hypercube-subdivisions.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/hypercube-subdivisions.yaml)
- [Lean Pool at 51313807: LeanPool/HypercubeSubdivisions](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/HypercubeSubdivisions)
