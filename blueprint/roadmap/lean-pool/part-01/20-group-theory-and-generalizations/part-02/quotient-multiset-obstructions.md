---
declaration: theorem
origin: cited
lean: QuotientWords.problem5_5, QuotientWords.problem5_6, QuotientWords.support_two_iff, QuotientWords.support_upper, QuotientWords.support_squarefree, QuotientWords.support_prime_exponent, QuotientWords.local_classification
statement: formalized
proof: formalized
---

# Quotient multiset obstructions in finite groups

> Formalizes the two-value quotient-multiset obstructions for finite nonabelian groups, including exact support criteria and sharp support bounds.

*Quoted from the card [LeanPool/projects/quotient-multiset-obstructions.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/quotient-multiset-obstructions.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`QuotientWords.problem5_5`](https://leanpool.github.io/lean-pool/LeanPool/QuotientMultisetObstructions/KQuotient.html#QuotientWords.problem5_5) (theorem; a main declaration), declared in [LeanPool/QuotientMultisetObstructions/KQuotient.lean, line 86](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/QuotientMultisetObstructions/KQuotient.lean#L86): “Every finite nonabelian group has a product-one multiset that is not the quotient multiset of two bijections, with only two exceptional entries.”
- [`QuotientWords.problem5_6`](https://leanpool.github.io/lean-pool/LeanPool/QuotientMultisetObstructions/KTwoExact.html#QuotientWords.problem5_6) (theorem; a main declaration), declared in [LeanPool/QuotientMultisetObstructions/KTwoExact.lean, line 71](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/QuotientMultisetObstructions/KTwoExact.lean#L71): “The two-value obstruction is characterized through a nonidentity power in the commutator subgroup of the generated two-element subgroup.”
- [`QuotientWords.support_two_iff`](https://leanpool.github.io/lean-pool/LeanPool/QuotientMultisetObstructions/KTwoSupport.html#QuotientWords.support_two_iff) (theorem; a main declaration), declared in [LeanPool/QuotientMultisetObstructions/KTwoSupport.lean, line 43](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/QuotientMultisetObstructions/KTwoSupport.lean#L43): “A finite group has a two-support obstruction exactly when the associated commutator criterion holds.”
- [`QuotientWords.support_upper`](https://leanpool.github.io/lean-pool/LeanPool/QuotientMultisetObstructions/KTwoSupport.html#QuotientWords.support_upper) (theorem; a main declaration), declared in [LeanPool/QuotientMultisetObstructions/KTwoSupport.lean, line 74](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/QuotientMultisetObstructions/KTwoSupport.lean#L74): “Every finite nonabelian group has a product-one obstruction with support at most three.”
- [`QuotientWords.support_squarefree`](https://leanpool.github.io/lean-pool/LeanPool/QuotientMultisetObstructions/KTwoSupport.html#QuotientWords.support_squarefree) (theorem; a main declaration), declared in [LeanPool/QuotientMultisetObstructions/KTwoSupport.lean, line 116](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/QuotientMultisetObstructions/KTwoSupport.lean#L116): “Squarefree-order hypotheses force the stated minimum-support obstruction.”
- [`QuotientWords.support_prime_exponent`](https://leanpool.github.io/lean-pool/LeanPool/QuotientMultisetObstructions/KTwoSupport.html#QuotientWords.support_prime_exponent) (theorem; a main declaration), declared in [LeanPool/QuotientMultisetObstructions/KTwoSupport.lean, line 134](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/QuotientMultisetObstructions/KTwoSupport.lean#L134): “Prime-exponent nonabelian groups have the stated exact minimum support.”
- [`QuotientWords.local_classification`](https://leanpool.github.io/lean-pool/LeanPool/QuotientMultisetObstructions/KFixedPair.html#QuotientWords.local_classification) (theorem; a main declaration), declared in [LeanPool/QuotientMultisetObstructions/KFixedPair.lean, line 67](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/QuotientMultisetObstructions/KFixedPair.lean#L67): “The local two-value classification follows from the fixed-pair group criterion.”

## Project

- Authors: Fierthraix.
- Source: *Quotient-realizable multisets in finite groups: Enumeration and product-one obstructions* by Mohsen Aliabadi, [doi:10.61091/um129-06](https://doi.org/10.61091/um129-06), [paper](https://combinatorialpress.com/um-articles/vol-129/quotient-realizable-multisets-in-finite-groups-enumeration-and-product-one-obstructions/).
- Project repository: [Fierthraix/quotient-multiset-obstructions](https://github.com/Fierthraix/quotient-multiset-obstructions), at commit [1c95c959](https://github.com/Fierthraix/quotient-multiset-obstructions/tree/1c95c959295b7dbbbf933d80e64a29d5371efca8).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 20D05, 20D25, 05A15.
- In Lean Pool: [LeanPool/QuotientMultisetObstructions](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/QuotientMultisetObstructions), from the card [LeanPool/projects/quotient-multiset-obstructions.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/quotient-multiset-obstructions.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/quotient-multiset-obstructions.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/quotient-multiset-obstructions.yaml)
- [Lean Pool at e17b2049: LeanPool/QuotientMultisetObstructions](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/QuotientMultisetObstructions)
