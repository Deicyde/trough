---
declaration: theorem
origin: cited
lean: Hadwiger.fractionalIlluminationNumber_le_and_eq_iff, Hadwiger.eventually_worstCaseCoveringNumber_le, Hadwiger.eventually_worstCaseCoveringNumber_rate
statement: formalized
proof: formalized
---

# Fractional illumination and the exponential rate of Hadwiger covering

> The fractional illumination number of a full-dimensional convex body in positive dimension d is at most 2^d, with equality exactly for parallelotopes. The worst-case covering number has exponential rate 2, with an explicit eventual upper bound. The proof develops fractional covering measures, covariogram estimates, and the equality case for antipodal sets.

*Quoted from the card [LeanPool/projects/fractional-illumination.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/fractional-illumination.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Hadwiger.fractionalIlluminationNumber_le_and_eq_iff`](https://leanpool.github.io/lean-pool/LeanPool/Hadwiger/Rigidity.html#Hadwiger.fractionalIlluminationNumber_le_and_eq_iff) (theorem; a main declaration), declared in [LeanPool/Hadwiger/Rigidity.lean, line 671](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Hadwiger/Rigidity.lean#L671): “In positive dimension d a full-dimensional convex body has fractional illumination number at most 2^d, and attains that bound exactly when it is a parallelotope.” Its source, as the card gives it: “Gorodzha, arXiv:2609.23913v1, Theorem 1.”
- [`Hadwiger.eventually_worstCaseCoveringNumber_le`](https://leanpool.github.io/lean-pool/LeanPool/Hadwiger/Asymptotics.html#Hadwiger.eventually_worstCaseCoveringNumber_le) (theorem; a main declaration), declared in [LeanPool/Hadwiger/Asymptotics.lean, line 132](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Hadwiger/Asymptotics.lean#L132): “For all sufficiently large d the worst-case number of smaller positive homothetic copies needed to cover a full-dimensional convex body is bounded by 2^d (d log d + d log log d + 23d).” Its source, as the card gives it: “Gorodzha, arXiv:2609.23913v1, Theorem 2 and Section 4. The Lean proof supplies the explicit constant 23 for the linear remainder.”
- [`Hadwiger.eventually_worstCaseCoveringNumber_rate`](https://leanpool.github.io/lean-pool/LeanPool/Hadwiger/Asymptotics.html#Hadwiger.eventually_worstCaseCoveringNumber_rate) (theorem; a main declaration), declared in [LeanPool/Hadwiger/Asymptotics.lean, line 145](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Hadwiger/Asymptotics.lean#L145): “The worst-case covering number eventually lies between 2^d and 2^d times d cubed.” Its source, as the card gives it: “Gorodzha, arXiv:2609.23913v1, Theorem 2, exponential-rate conclusion.”

## Project

- Authors: Yegor Gorodzha.
- Source: *Fractional illumination and the optimal exponential rate in Hadwiger's covering conjecture*, [arXiv:2609.23913](https://arxiv.org/abs/2609.23913).
- Project repository: [egor1729/hadwiger-lean](https://github.com/egor1729/hadwiger-lean), at commit [d8f4f5f6](https://github.com/egor1729/hadwiger-lean/tree/d8f4f5f62a96a88b7ed9cfaa7031b1c0cf5be184).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 52A20, 52C17.
- In Lean Pool: [LeanPool/Hadwiger](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Hadwiger), from the card [LeanPool/projects/fractional-illumination.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/fractional-illumination.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/fractional-illumination.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/fractional-illumination.yaml)
- [Lean Pool at 96955412: LeanPool/Hadwiger](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Hadwiger)
