---
declaration: theorem
origin: cited
lean: AtiyahSinger.supportedIntegral_normalChernCharacter_supportedThom, AtiyahSinger.supportedIntegral_chernCharacter_of_compactification, AtiyahSinger.compactSupportCohomologyToOnePoint_normal_bijective
statement: formalized
proof: formalized
---

# The compactly supported Thom–Chern character formula

> Computes the fiber integral of the compactly supported Chern character of the K-theoretic Thom class for the complexified normal bundle pulled back over the tangent bundle of a compact smooth manifold immersed in Euclidean space. The formula uses the inverse Todd class and retains the exterior-symbol sign.

*Quoted from the card [LeanPool/projects/supported-thom-character.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/supported-thom-character.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`AtiyahSinger.supportedIntegral_normalChernCharacter_supportedThom`](https://leanpool.github.io/lean-pool/LeanPool/AtiyahSinger/Topology/SupportedNormalThomCharacter.html#AtiyahSinger.supportedIntegral_normalChernCharacter_supportedThom) (theorem; a main declaration), declared in [LeanPool/AtiyahSinger/Topology/SupportedNormalThomCharacter.lean, line 285](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/AtiyahSinger/Topology/SupportedNormalThomCharacter.lean#L285): “Given a smooth tangent metric and a continuous Hermitian metric on the constant-rank complexified normal pullback, the cohomological Thom integral of the character of the K-theoretic Thom image is the signed degree component of the inverse Todd class acting on the original compactly supported character.” Its source, as the card gives it: “Lawson and Michelsohn, Spin Geometry, III.12, (12.9)–(12.11), and III.13, p. 255 before (13.20). This degreewise formula uses the exterior-symbol sign.”
- [`AtiyahSinger.supportedIntegral_chernCharacter_of_compactification`](https://leanpool.github.io/lean-pool/LeanPool/AtiyahSinger/Topology/SupportedThomCharacterCompactification.html#AtiyahSinger.supportedIntegral_chernCharacter_of_compactification) (alias; a main declaration), declared in [LeanPool/AtiyahSinger/Topology/SupportedThomCharacterCompactification.lean, line 216](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/AtiyahSinger/Topology/SupportedThomCharacterCompactification.lean#L216): “The degreewise Thom–Chern formula transfers across an open embedding into a compact Hausdorff base, with the given Hermitian bundle identified with the pullback of a Hermitian bundle of the same constant rank. This requires compactly supported lifts of the reduced rational Chern characters on the open base and its bundle total space in every even degree for every supported K-class, and injectivity of extension to ordinary cohomology of the compact base in the output degree.” Its source, as the card gives it: “A formal transfer lemma motivated by the compact-support passage in Spin Geometry, III.13, p. 255. The Lean statement specifies the bundle extension, character lifts, and cohomological detection hypotheses.”
- [`AtiyahSinger.compactSupportCohomologyToOnePoint_normal_bijective`](https://leanpool.github.io/lean-pool/LeanPool/AtiyahSinger/Topology/SupportedNormalThomCharacter.html#AtiyahSinger.compactSupportCohomologyToOnePoint_normal_bijective) (theorem; a main declaration), declared in [LeanPool/AtiyahSinger/Topology/SupportedNormalThomCharacter.lean, line 81](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/AtiyahSinger/Topology/SupportedNormalThomCharacter.lean#L81): “For the total space of the original complexified normal pullback, the canonical comparison from supported cohomology to reduced cohomology of its one-point compactification is bijective in every degree over any commutative ring.” Its source, as the card gives it: “A supporting comparison proved in the formalization by cofinal compact disks and relative cohomology of the one-point pair.”

## Project

- Authors: Alpha Squared Labs.
- Source: *Spin Geometry* by H. Blaine Lawson Jr., Marie-Louise Michelsohn, [doi:10.1515/9781400883912](https://doi.org/10.1515/9781400883912).
- Project repository: [alpha-squared-labs/Lean-Atiyah-Singer](https://github.com/alpha-squared-labs/Lean-Atiyah-Singer), at commit [09fc7bab](https://github.com/alpha-squared-labs/Lean-Atiyah-Singer/tree/09fc7bab3f9ff606901bde4b5a5580470da63a70).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 19L10, 55N15, 57R20.
- In Lean Pool: [LeanPool/AtiyahSinger](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/AtiyahSinger), from the card [LeanPool/projects/supported-thom-character.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/supported-thom-character.yaml).

## Sources

- [Lean Pool at babbe95b: LeanPool/projects/supported-thom-character.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/supported-thom-character.yaml)
- [Lean Pool at babbe95b: LeanPool/AtiyahSinger](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/AtiyahSinger)
