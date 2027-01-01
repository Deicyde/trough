---
declaration: theorem
origin: cited
lean: LeanPool.CMHodgeStructures.CMDecomposition.span_rational_exteriorPureSubspace, LeanPool.CMHodgeStructures.CMDecomposition.rational_mem_exteriorPureSubspace_iff, LeanPool.CMHodgeStructures.CMDecomposition.rational_exterior_hodge_oddSwitchChain, LeanPool.CMHodgeStructures.CMCoefficientField.exists_polarized_hodgeStructure
statement: formalized
proof: formalized
---

# Hodge structures of CM type and Pohlmann's criterion

> For a weight-one rational Hodge structure given as a finite direct sum of rank-one Hodge structures over possibly different CM fields, an abstract Hodge-structure formulation of Pohlmann's criterion describes rational classes of type (p, p) in its exterior powers by balance under the Galois action on embedding monomials. The project relates the CM types of these monomials by finite chains of four-term relations between odd sign functions. It also constructs a polarized weight-one Hodge structure for each odd sign function on the Galois group of a Galois CM field contained in the complex numbers.

*Quoted from the card [LeanPool/projects/cm-hodge-structures.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/cm-hodge-structures.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LeanPool.CMHodgeStructures.CMDecomposition.span_rational_exteriorPureSubspace`](https://leanpool.github.io/lean-pool/LeanPool/CMHodgeStructures/Pohlmann.html#LeanPool.CMHodgeStructures.CMDecomposition.span_rational_exteriorPureSubspace) (theorem; a main declaration), declared in [LeanPool/CMHodgeStructures/Pohlmann.lean, line 147](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CMHodgeStructures/Pohlmann.lean#L147): “For a rational Hodge structure of weight one which is a finite direct sum of rank-one Hodge structures over CM fields, and for every natural number p, the complex span of the rational vectors of type (p, p) in the 2p-th exterior power is the span of the embedding monomials balanced at every element of the Galois group of a common Galois CM field.” Its source, as the card gives it: “Abstract Hodge-structure formulation. Pohlmann, Ann. of Math. 88 (1968), Theorem 1, treats the simple CM abelian variety case (https://doi.org/10.2307/1970570). Gao and Ullmo, Theorem 3.1, state the criterion for general CM abelian varieties (https://doi.org/10.1017/S1474748025101291).”
- [`LeanPool.CMHodgeStructures.CMDecomposition.rational_mem_exteriorPureSubspace_iff`](https://leanpool.github.io/lean-pool/LeanPool/CMHodgeStructures/Pohlmann.html#LeanPool.CMHodgeStructures.CMDecomposition.rational_mem_exteriorPureSubspace_iff) (theorem; a main declaration), declared in [LeanPool/CMHodgeStructures/Pohlmann.lean, line 101](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CMHodgeStructures/Pohlmann.lean#L101): “Under the same hypotheses, a rational vector of the 2p-th exterior power is of type (p, p) if and only if it is supported on the monomials balanced at every element of the Galois group.” Its source, as the card gives it: “Section 2 of the paper for the direct implication; the converse is new here”
- [`LeanPool.CMHodgeStructures.CMDecomposition.rational_exterior_hodge_oddSwitchChain`](https://leanpool.github.io/lean-pool/LeanPool/CMHodgeStructures/ExteriorSignReduction.html#LeanPool.CMHodgeStructures.CMDecomposition.rational_exterior_hodge_oddSwitchChain) (theorem; a main declaration), declared in [LeanPool/CMHodgeStructures/ExteriorSignReduction.lean, line 99](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CMHodgeStructures/ExteriorSignReduction.lean#L99): “If a rational vector of type (p, p) has a nonzero coefficient on a monomial, the sign functions of the first p factors are joined to the negatives of those of the last p factors by a finite chain of moves replacing two odd sign functions by two odd sign functions with the same sum.” Its source, as the card gives it: “Proposition 2.6 of the paper, combinatorial part of the proof”
- [`LeanPool.CMHodgeStructures.CMCoefficientField.exists_polarized_hodgeStructure`](https://leanpool.github.io/lean-pool/LeanPool/CMHodgeStructures/GaloisCMType.html#LeanPool.CMHodgeStructures.CMCoefficientField.exists_polarized_hodgeStructure) (theorem; a main declaration), declared in [LeanPool/CMHodgeStructures/GaloisCMType.lean, line 115](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CMHodgeStructures/GaloisCMType.lean#L115): “For a Galois CM field K contained in the complex numbers and a sign function v on its Galois group that is odd under complex conjugation, there is a Hodge structure of weight one on K, with K acting by Hodge endomorphisms, whose CM type is v and which has a polarization.” Its source, as the card gives it: “Section 2 of the paper, before Theorem 2.5”

## Project

- Authors: OpenAI, Michel Hua.
- Source: *The rational Hodge conjecture for CM abelian varieties*, [https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/docs/032.md](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/docs/032.md), [paper](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/paper.pdf).
- The card's note on its source: “The 24 imported source files were ported from Lean 4.34.1 to Lean 4.36.0, with the namespaces merged into one. They contain the linear algebra of Section 2 of the paper. The theorem on algebraic cycles, about 33,000 files, is not included. Pohlmann.lean is new.”
- Project repository: [openai/math](https://github.com/openai/math), at commit [0364b3e0](https://github.com/openai/math/tree/0364b3e06d1c3b91010358658966a9ae79491f15).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 14C30, 14K22, 11G15.
- In Lean Pool: [LeanPool/CMHodgeStructures](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CMHodgeStructures), from the card [LeanPool/projects/cm-hodge-structures.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/cm-hodge-structures.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/cm-hodge-structures.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/cm-hodge-structures.yaml)
- [Lean Pool at e17b2049: LeanPool/CMHodgeStructures](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/CMHodgeStructures)
