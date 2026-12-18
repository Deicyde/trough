---
declaration: theorem
origin: cited
lean: LangWaldschmidt.admissible_and_normalized_asymptotic, LangWaldschmidt.eventually_violates_product_bound
statement: formalized
proof: formalized
---

# A counterexample to the product form of the Lang–Waldschmidt conjecture

> Proves eventual admissibility and the sharp asymptotic equivalent for the explicit eight-pair family of Tang, Wu, and Xu. For every 0 < ε < 2/15 and every proposed positive constant, the family eventually violates the product-form bound in Waldschmidt's Conjecture 2.5.

*Quoted from the card [LeanPool/projects/lang-waldschmidt-counterexample.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/lang-waldschmidt-counterexample.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LangWaldschmidt.admissible_and_normalized_asymptotic`](https://leanpool.github.io/lean-pool/LeanPool/LangWaldschmidt.html#LangWaldschmidt.admissible_and_normalized_asymptotic) (theorem; a main declaration), declared in [LeanPool/LangWaldschmidt.lean, line 38](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/LangWaldschmidt.lean#L38): “For all sufficiently large natural numbers n, the eight-pair family has nonzero entries and its rational product of powers differs from one. For every ε > 0, the normalized gap is asymptotic to k n^(-2 + 15 ε) with k positive.” Its source, as the card gives it: “Tang, Wu, and Xu, Theorem 1, with the fifth exponent given by the derivation in Section 3.”
- [`LangWaldschmidt.eventually_violates_product_bound`](https://leanpool.github.io/lean-pool/LeanPool/LangWaldschmidt.html#LangWaldschmidt.eventually_violates_product_bound) (theorem; a main declaration), declared in [LeanPool/LangWaldschmidt.lean, line 49](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/LangWaldschmidt.lean#L49): “For every 0 < ε < 2/15 and C > 0, all sufficiently large n yield admissible tuples that violate the proposed lower bound with constant C.” Its source, as the card gives it: “Tang, Wu, and Xu, the paragraph following Theorem 1, applied to the product bound in Conjecture 2.5 of Waldschmidt's Open Diophantine problems.”

## Project

- Authors: Quanyu Tang, Lei Wu, Shenhao Xu.
- Source: *A counterexample to the Lang–Waldschmidt conjecture in its product form*, [https://hexagonmath.org/2612.01271v1](https://hexagonmath.org/2612.01271v1).
- Project repository: [QuanyuTang-alt/lang-waldschmidt-product-lean](https://github.com/QuanyuTang-alt/lang-waldschmidt-product-lean), at commit [8b880c6f](https://github.com/QuanyuTang-alt/lang-waldschmidt-product-lean/tree/8b880c6f68c8ff29b09340e93dffeb97132638b6).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 11J86.
- In Lean Pool: [LeanPool/LangWaldschmidt](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/LangWaldschmidt), from the card [LeanPool/projects/lang-waldschmidt-counterexample.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/lang-waldschmidt-counterexample.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/lang-waldschmidt-counterexample.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/lang-waldschmidt-counterexample.yaml)
- [Lean Pool at 8288221d: LeanPool/LangWaldschmidt](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/LangWaldschmidt)
