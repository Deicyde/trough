---
declaration: instance
origin: cited
lean: PuiseuxSeries.isAlgClosure, PuiseuxSeries.exists_root_mem_subfield
statement: formalized
---

# Puiseux's theorem

> Constructs Puiseux series as the bounded-denominator subfield of rational-exponent Hahn series. Proves that this field is algebraic over Laurent series over any coefficient field, and is an algebraic closure when the coefficient field is algebraically closed of characteristic zero. The Newton-Puiseux proof includes reusable Hensel splitting and polynomial translation lemmas. Dean Cureton directed the AI formalization and subsequently simplified its proofs.

*Quoted from the card [LeanPool/projects/puiseux.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/puiseux.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`PuiseuxSeries.isAlgClosure`](https://leanpool.github.io/lean-pool/LeanPool/Puiseux/AlgClosed.html#PuiseuxSeries.isAlgClosure) (instance; a main declaration), declared in [LeanPool/Puiseux/AlgClosed.lean, line 438](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Puiseux/AlgClosed.lean#L438): “For an algebraically closed field K of characteristic zero, the field of Puiseux series over K is an algebraic closure of the Laurent series field K((t)).”
- [`PuiseuxSeries.isAlgebraic`](https://leanpool.github.io/lean-pool/LeanPool/Puiseux/Algebraic.html#PuiseuxSeries.isAlgebraic) (instance), declared in [LeanPool/Puiseux/Algebraic.lean, line 124](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Puiseux/Algebraic.lean#L124): “Over any field K, the Puiseux series field is algebraic over the Laurent series field.”
- [`PuiseuxSeries.mem_subfield_iff_support`](https://leanpool.github.io/lean-pool/LeanPool/Puiseux/Basic.html#PuiseuxSeries.mem_subfield_iff_support) (theorem), declared in [LeanPool/Puiseux/Basic.lean, line 139](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Puiseux/Basic.lean#L139): “A rational-exponent Hahn series belongs to the Puiseux subfield if and only if its support lies in (1/n) times the integers for some positive integer n.”
- [`Polynomial.Monic.exists_factorization_rootMultiplicity`](https://leanpool.github.io/lean-pool/LeanPool/Puiseux/HenselSplitting.html#Polynomial.Monic.exists_factorization_rootMultiplicity) (theorem), declared in [LeanPool/Puiseux/HenselSplitting.lean, line 116](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Puiseux/HenselSplitting.lean#L116): “A monic degree-m polynomial over K[[t]] whose reduction has a root of multiplicity k, with 0 < k < m, factors into monic polynomials of degrees k and m-k.”
- [`PuiseuxSeries.exists_root_mem_subfield`](https://leanpool.github.io/lean-pool/LeanPool/Puiseux/AlgClosed.html#PuiseuxSeries.exists_root_mem_subfield) (theorem; a main declaration), declared in [LeanPool/Puiseux/AlgClosed.lean, line 387](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Puiseux/AlgClosed.lean#L387): “A nonconstant polynomial over the Laurent series field has a root in a Puiseux series subfield.”

## Project

- Authors: Dean Cureton.
- Source: *Puiseux's theorem in Lean 4*.
- Project repository: [deancureton/Puiseux](https://github.com/deancureton/Puiseux), at commit [73e78681](https://github.com/deancureton/Puiseux/tree/73e78681d7bb78ddb202e29cb92ab3c16b723126).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 12F05, 13F25.
- In Lean Pool: [LeanPool/Puiseux](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Puiseux), from the card [LeanPool/projects/puiseux.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/puiseux.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/puiseux.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/puiseux.yaml)
- [Lean Pool at 96955412: LeanPool/Puiseux](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/Puiseux)
