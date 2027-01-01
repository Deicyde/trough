---
declaration: theorem
origin: cited
lean: ParityRaw.uniform_iff, ParityRaw.uncapped_iff, ParityExactSplit.good_iff_packets, ParityExactSplit.good_iff_counts, ParitySplitMinimum.fits_iff, ParitySplitMinimum.minimum_iff_irredundant, ParityProduct.Split.unordered_count
statement: formalized
proof: formalized
---

# Sharp simple-path parity certificates under mixed vertex and edge failures

> Given a finite undirected multigraph, choose one spanning subgraph before failures. For every surviving pair it must preserve exactly the length parities of vertex-simple paths after at most f vertex and named-edge failures in total. We prove sharp worst-case sizes. For the join of a d-clique and a nonempty independent set as nonloop support, with 2 ≤ d ≤ f+2, we characterize and count minimum certificates.

*Quoted from the card [LeanPool/projects/mixed-parity-certificates.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/mixed-parity-certificates.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`ParityRaw.uniform_iff`](https://leanpool.github.io/lean-pool/LeanPool/MixedParityCertificates/ParityRaw.html#ParityRaw.uniform_iff) (theorem; a main declaration), declared in [LeanPool/MixedParityCertificates/ParityRaw.lean, line 282](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MixedParityCertificates/ParityRaw.lean#L282): “For r vertices and total budget f, the least size sufficient uniformly over all multigraphs with nonloop multiplicity at most μ is max min(μ,f+3−d)·(dr−d(d+1)/2) over 2 ≤ d ≤ min(r,f+2). It is zero for an empty range. The cap μ may be zero.” Its source, as the card gives it: “https://github.com/Ranbaixin/split-parity-quotas/blob/c90191b1daaa6d270f3a4d2abca7abdc36625482/ParityRaw.lean (ParityRaw.uniform_iff)”
- [`ParityRaw.uncapped_iff`](https://leanpool.github.io/lean-pool/LeanPool/MixedParityCertificates/ParityRaw.html#ParityRaw.uncapped_iff) (theorem; a main declaration), declared in [LeanPool/MixedParityCertificates/ParityRaw.lean, line 294](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MixedParityCertificates/ParityRaw.lean#L294): “With no multiplicity cap the same worst-case formula holds with coefficient f+3−d. Loops are allowed in either model.” Its source, as the card gives it: “https://github.com/Ranbaixin/split-parity-quotas/blob/c90191b1daaa6d270f3a4d2abca7abdc36625482/ParityRaw.lean (ParityRaw.uncapped_iff)”
- [`ParityExactSplit.good_iff_packets`](https://leanpool.github.io/lean-pool/LeanPool/MixedParityCertificates/ParityExactSplit.html#ParityExactSplit.good_iff_packets) (theorem; a main declaration), declared in [LeanPool/MixedParityCertificates/ParityExactSplit.lean, line 132](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MixedParityCertificates/ParityExactSplit.lean#L132): “Suppose the nonloop support is the join of a d-clique and a nonempty independent set, with 2 ≤ d ≤ f+2. Let m(e) count the identities on each supported pair e in a duplicate-free enumeration of all input edge identities. A duplicate-free choice is valid exactly when it retains at least min(m(e),f+3−d) identities per pair.” Its source, as the card gives it: “https://github.com/Ranbaixin/split-parity-quotas/blob/c90191b1daaa6d270f3a4d2abca7abdc36625482/ParityExactSplit.lean (ParityExactSplit.good_iff_packets)”
- [`ParityExactSplit.good_iff_counts`](https://leanpool.github.io/lean-pool/LeanPool/MixedParityCertificates/ParityExactSplit.html#ParityExactSplit.good_iff_counts) (theorem; a main declaration), declared in [LeanPool/MixedParityCertificates/ParityExactSplit.lean, line 143](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MixedParityCertificates/ParityExactSplit.lean#L143): “Under the same split-support and fault assumptions, validity is equivalent to the distinct identity quotas for all pairs of different vertices. No input enumeration is supplied as a parameter. Repeated output identities count only once.” Its source, as the card gives it: “https://github.com/Ranbaixin/split-parity-quotas/blob/c90191b1daaa6d270f3a4d2abca7abdc36625482/ParityExactSplit.lean (ParityExactSplit.good_iff_counts)”
- [`ParitySplitMinimum.fits_iff`](https://leanpool.github.io/lean-pool/LeanPool/MixedParityCertificates/ParitySplitMinimum.html#ParitySplitMinimum.fits_iff) (theorem; a main declaration), declared in [LeanPool/MixedParityCertificates/ParitySplitMinimum.lean, line 366](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MixedParityCertificates/ParitySplitMinimum.lean#L366): “The minimum size for each such split-supported input equals the sum of the pair quotas.” Its source, as the card gives it: “https://github.com/Ranbaixin/split-parity-quotas/blob/c90191b1daaa6d270f3a4d2abca7abdc36625482/ParitySplitMinimum.lean (ParitySplitMinimum.fits_iff)”
- [`ParitySplitMinimum.minimum_iff_irredundant`](https://leanpool.github.io/lean-pool/LeanPool/MixedParityCertificates/ParitySplitMinimum.html#ParitySplitMinimum.minimum_iff_irredundant) (theorem; a main declaration), declared in [LeanPool/MixedParityCertificates/ParitySplitMinimum.lean, line 350](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MixedParityCertificates/ParitySplitMinimum.lean#L350): “Under the same fixed-input assumptions, for any candidate list, being a duplicate-free valid certificate of minimum length is equivalent to being valid with no proper valid subsequence.” Its source, as the card gives it: “https://github.com/Ranbaixin/split-parity-quotas/blob/c90191b1daaa6d270f3a4d2abca7abdc36625482/ParitySplitMinimum.lean (ParitySplitMinimum.minimum_iff_irredundant)”
- [`ParityProduct.Split.unordered_count`](https://leanpool.github.io/lean-pool/LeanPool/MixedParityCertificates/ParityProduct.html#ParityProduct.Split.unordered_count) (theorem; a main declaration), declared in [LeanPool/MixedParityCertificates/ParityProduct.lean, line 487](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MixedParityCertificates/ParityProduct.lean#L487): “For such inputs the number of minimum certificates as sets of named edge identities is the product over supported pairs e of the binomial coefficient choosing min(m(e),f+3−d) copies from m(e).” Its source, as the card gives it: “https://github.com/Ranbaixin/split-parity-quotas/blob/c90191b1daaa6d270f3a4d2abca7abdc36625482/ParityProduct.lean (ParityProduct.Split.unordered_count)”

## Project

- Authors: Ran Baixin.
- Source: *Minimum certificates for simple-path parity on complete split supports*.
- Project repository: [Ranbaixin/split-parity-quotas](https://github.com/Ranbaixin/split-parity-quotas), at commit [c90191b1](https://github.com/Ranbaixin/split-parity-quotas/tree/c90191b1daaa6d270f3a4d2abca7abdc36625482).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 05C35, 05C40.
- In Lean Pool: [LeanPool/MixedParityCertificates](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MixedParityCertificates), from the card [LeanPool/projects/mixed-parity-certificates.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/mixed-parity-certificates.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/mixed-parity-certificates.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/mixed-parity-certificates.yaml)
- [Lean Pool at e17b2049: LeanPool/MixedParityCertificates](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MixedParityCertificates)
