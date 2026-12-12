---
declaration: theorem
origin: cited
lean: ExactPacking.refute_conjecture_9_1, ExactPacking.unbounded_deficit, NormalizedPacking.unbounded_normalized_gap
statement: formalized
proof: formalized
---

# Unbounded additive gaps in exact-volume three-item bin packing

> Constructs bin-packing instances of total volume m with 3m labelled items of sizes strictly between 1/4 and 1/2. The configuration linear program has value m, but for any prescribed c there is an instance with no packing into m+c bins. The construction converts the five-item gap to exact-volume triples using fractional template rows, private tokens, and a matching-to-packing reduction.

*Quoted from the card [LeanPool/projects/exact-volume-bin-packing.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/exact-volume-bin-packing.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`ExactPacking.refute_conjecture_9_1`](https://leanpool.github.io/lean-pool/LeanPool/ExactVolumeBinPacking/ExactPacking.html#ExactPacking.refute_conjecture_9_1) (theorem; a main declaration), declared in [LeanPool/ExactVolumeBinPacking/ExactPacking.lean, line 67](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ExactVolumeBinPacking/ExactPacking.lean#L67): “Refutes the assertion that a fractional perfect matching of zero-sum triples on 3m labelled scores of total sum zero guarantees m-2 disjoint nonpositive triples.” Its source, as the card gives it: “Yuan–Teng–Sun, v1, Conjecture 9.1, matching formulation.”
- [`ExactPacking.unbounded_deficit`](https://leanpool.github.io/lean-pool/LeanPool/ExactVolumeBinPacking/ExactPacking.html#ExactPacking.unbounded_deficit) (theorem; a main declaration), declared in [LeanPool/ExactVolumeBinPacking/ExactPacking.lean, line 29](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ExactVolumeBinPacking/ExactPacking.lean#L29): “For every d, some zero-total-score instance with a fractional perfect matching of zero-sum triples admits no disjoint family of nonpositive triples of size at least m-d.” Its source, as the card gives it: “Mehta's proof, Steps 1–5, including the removal of ballast bins in Step 5.”
- [`NormalizedPacking.unbounded_normalized_gap`](https://leanpool.github.io/lean-pool/LeanPool/ExactVolumeBinPacking/NormalizedPacking.html#NormalizedPacking.unbounded_normalized_gap) (theorem; a main declaration), declared in [LeanPool/ExactVolumeBinPacking/NormalizedPacking.lean, line 244](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ExactVolumeBinPacking/NormalizedPacking.lean#L244): “For every c there is a labelled instance with 3m items of sizes in (1/4, 1/2) totaling m. A fractional cover of mass m is supported on exactly full triples, every feasible configuration cover has mass at least m, and no integral packing into m+c bins exists.” Its source, as the card gives it: “Mehta's Statement section, second paragraph, takes d = 2c. The explicit configuration LP certificate is in the pinned NormalizedPacking.unbounded_normalized_gap declaration (https://github.com/Kuberwastaken/exact-volume-bin-packing/blob/80b84fcf70206821afbdde6ea0bb24b51c5619f5/NormalizedPacking.lean\#L226).”

## Project

- Authors: Kuber Mehta, OpenAI.
- Source: *Unbounded additive gaps in exact-volume three-item bin packing (Lean 4)*, [doi:10.5281/zenodo.24869188](https://doi.org/10.5281/zenodo.24869188), [https://github.com/Kuberwastaken/exact-volume-bin-packing/blob/80b84fcf70206821afbdde6ea0bb24b51c5619f5/PROOF.md](https://github.com/Kuberwastaken/exact-volume-bin-packing/blob/80b84fcf70206821afbdde6ea0bb24b51c5619f5/PROOF.md).
- Project repository: [Kuberwastaken/exact-volume-bin-packing](https://github.com/Kuberwastaken/exact-volume-bin-packing), at commit [80b84fcf](https://github.com/Kuberwastaken/exact-volume-bin-packing/tree/80b84fcf70206821afbdde6ea0bb24b51c5619f5).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 90C27, 05C65, 68W25.
- In Lean Pool: [LeanPool/ExactVolumeBinPacking](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ExactVolumeBinPacking), from the card [LeanPool/projects/exact-volume-bin-packing.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/exact-volume-bin-packing.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/exact-volume-bin-packing.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/exact-volume-bin-packing.yaml)
- [Lean Pool at 96955412: LeanPool/ExactVolumeBinPacking](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/ExactVolumeBinPacking)
