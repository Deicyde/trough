---
declaration: theorem
origin: cited
lean: PMF.BinaryTest.exists_likelihoodThresholdTest, LeanInfoTheory.Shannon.exists_blockChannelCode_errorProbability_le_of_infoDensityThreshold, LeanInfoTheory.Shannon.exists_sourceChannelCode_tendsto_errorProbability_zero, LeanInfoTheory.Shannon.entropy_le_channelCapacity_of_tendsto_sourceChannelErrorProbability, LeanInfoTheory.Shannon.optimalPrefixLength_iid_div_bounds, LeanInfoTheory.Shannon.iid_toOuterMeasure_typeClass
statement: formalized
proof: formalized
---

# Finite information theory, hypothesis testing, and coding

> Builds a finite information theory library on Mathlib's probability mass functions and measure-theoretic KL divergence. It includes exact-size randomized Neyman–Pearson tests, a one-shot bound for deterministic channel codes, lossless source–channel separation with its weak converse, optimal binary prefix length bounds on positive support, and exact iid probabilities for type classes.

*Quoted from the card [LeanPool/projects/lean-info-theory.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/lean-info-theory.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 6 main results, each with its informal statement quoted from the card. The scan finds 6 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`PMF.BinaryTest.exists_likelihoodThresholdTest`](https://leanpool.github.io/lean-pool/LeanPool/LeanInfoTheory/Probability/NeymanPearson.html#PMF.BinaryTest.exists_likelihoodThresholdTest) (theorem; a main declaration), declared in [LeanPool/LeanInfoTheory/Probability/NeymanPearson.lean, line 271](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LeanInfoTheory/Probability/NeymanPearson.lean#L271): “For two laws on a finite alphabet and any size in [0,1], a likelihood-threshold test with one shared randomization weight at ties attains that size and maximizes power among tests under the size cap.” Its source, as the card gives it: “LeanInfoTheory v0.3.0 release notes, section 1.”
- [`LeanInfoTheory.Shannon.exists_blockChannelCode_errorProbability_le_of_infoDensityThreshold`](https://leanpool.github.io/lean-pool/LeanPool/LeanInfoTheory/Shannon/ChannelCodingOneShot.html#LeanInfoTheory.Shannon.exists_blockChannelCode_errorProbability_le_of_infoDensityThreshold) (theorem; a main declaration), declared in [LeanPool/LeanInfoTheory/Shannon/ChannelCodingOneShot.lean, line 257](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LeanInfoTheory/Shannon/ChannelCodingOneShot.lean#L257): “At any block length and positive message count M there is a deterministic code whose average error is bounded by the probability of missing the information-density threshold plus (M − 1) exp(−t).” Its source, as the card gives it: “LeanInfoTheory v0.3.0 release notes, section 2.”
- [`LeanInfoTheory.Shannon.exists_sourceChannelCode_tendsto_errorProbability_zero`](https://leanpool.github.io/lean-pool/LeanPool/LeanInfoTheory/Shannon/SourceChannelSeparation.html#LeanInfoTheory.Shannon.exists_sourceChannelCode_tendsto_errorProbability_zero) (theorem; a main declaration), declared in [LeanPool/LeanInfoTheory/Shannon/SourceChannelSeparation.lean, line 34](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LeanInfoTheory/Shannon/SourceChannelSeparation.lean#L34): “Strictly below capacity, deterministic encoder and decoder families attain vanishing block reconstruction error using one channel use per iid source symbol.” Its source, as the card gives it: “LeanInfoTheory v0.3.0 release notes, section 4, direct theorem.”
- [`LeanInfoTheory.Shannon.entropy_le_channelCapacity_of_tendsto_sourceChannelErrorProbability`](https://leanpool.github.io/lean-pool/LeanPool/LeanInfoTheory/Shannon/SourceChannelConverse.html#LeanInfoTheory.Shannon.entropy_le_channelCapacity_of_tendsto_sourceChannelErrorProbability) (theorem; a main declaration), declared in [LeanPool/LeanInfoTheory/Shannon/SourceChannelConverse.lean, line 75](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LeanInfoTheory/Shannon/SourceChannelConverse.lean#L75): “Vanishing block reconstruction error at one channel use per iid source symbol implies that source entropy is at most channel capacity.” Its source, as the card gives it: “LeanInfoTheory v0.3.0 release notes, section 4, weak converse.”
- [`LeanInfoTheory.Shannon.optimalPrefixLength_iid_div_bounds`](https://leanpool.github.io/lean-pool/LeanPool/LeanInfoTheory/Shannon/PrefixCodeLengthIid.html#LeanInfoTheory.Shannon.optimalPrefixLength_iid_div_bounds) (theorem; a main declaration), declared in [LeanPool/LeanInfoTheory/Shannon/PrefixCodeLengthIid.lean, line 27](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LeanInfoTheory/Shannon/PrefixCodeLengthIid.lean#L27): “At positive block length n, the optimal expected binary prefix length per source symbol is at least entropy in bits and strictly less than entropy plus 1/n. The optimum ranges over codes on the positive-probability words of the iid block law and permits the empty codeword for singleton support.” Its source, as the card gives it: “LeanInfoTheory v0.3.0 release notes, section 5.”
- [`LeanInfoTheory.Shannon.iid_toOuterMeasure_typeClass`](https://leanpool.github.io/lean-pool/LeanPool/LeanInfoTheory/Shannon/TypeClassProbability.html#LeanInfoTheory.Shannon.iid_toOuterMeasure_typeClass) (theorem; a main declaration), declared in [LeanPool/LeanInfoTheory/Shannon/TypeClassProbability.lean, line 137](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LeanInfoTheory/Shannon/TypeClassProbability.lean#L137): “At positive block length n, the iid probability of a type class with law q under a law p that supports q equals its cardinality multiplied by exp(−n(H(q) + D(q‖p))), with information measured in nats.” Its source, as the card gives it: “LeanInfoTheory v0.3.0 release notes, section 6.”

## Project

- Authors: Serhat Emre Coban.
- Source: *LeanInfoTheory v0.3.0*.
- Project repository: [serhatemrecoban/LeanInfoTheory](https://github.com/serhatemrecoban/LeanInfoTheory), at commit [d12af2d3](https://github.com/serhatemrecoban/LeanInfoTheory/tree/d12af2d34d49ee493f55c8924cebff815b2953be).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 94A17, 94A15, 62G10.
- In Lean Pool: [LeanPool/LeanInfoTheory](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LeanInfoTheory), from the card [LeanPool/projects/lean-info-theory.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/lean-info-theory.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/lean-info-theory.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/lean-info-theory.yaml)
- [Lean Pool at 96955412: LeanPool/LeanInfoTheory](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LeanInfoTheory)
