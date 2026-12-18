---
declaration: theorem
origin: cited
lean: OAI.NumberTheory.Beal.conjecture, BealConjecture.beal_conjecture, OAI.NumberTheory.Beal.fermatLastTheorem
statement: formalized
proof: formalized
---

# Beal’s conjecture and Fermat’s Last Theorem

> Proves that positive integers satisfying a power sum with all exponents at least three have a common prime divisor. After reduction to coprime bases, the equal-exponent case gives Fermat’s Last Theorem. The proof develops spectral height bounds for primitive power sums and verifies the finite exclusions for the small-exponent families.

*Quoted from the card [LeanPool/projects/beal-conjecture.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/beal-conjecture.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`OAI.NumberTheory.Beal.conjecture`](https://leanpool.github.io/lean-pool/LeanPool/BealConjecture/Main.html#OAI.NumberTheory.Beal.conjecture) (theorem; a main declaration), declared in [LeanPool/BealConjecture/Main.lean, line 42](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BealConjecture/Main.lean#L42): “A solution in positive integers with every exponent at least three has a prime dividing all three bases.” Its source, as the card gives it: “Theorem 1.1 and lean/docs/385.md”
- [`BealConjecture.beal_conjecture`](https://leanpool.github.io/lean-pool/LeanPool/BealConjecture/GCD.html#BealConjecture.beal_conjecture) (theorem; a main declaration), declared in [LeanPool/BealConjecture/GCD.lean, line 50](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BealConjecture/GCD.lean#L50): “The greatest common divisor of the three bases of every such solution exceeds one.” Its source, as the card gives it: “Theorem 1.1, gcd formulation in lean/ComparatorChallenges/Beal.lean”
- [`OAI.NumberTheory.Beal.fermatLastTheorem`](https://leanpool.github.io/lean-pool/LeanPool/BealConjecture/FermatLastTheorem.html#OAI.NumberTheory.Beal.fermatLastTheorem) (theorem; a main declaration), declared in [LeanPool/BealConjecture/FermatLastTheorem.lean, line 45](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BealConjecture/FermatLastTheorem.lean#L45): “There are no nonzero natural number solutions to a power sum with equal exponent greater than two.” Its source, as the card gives it: “Equal-exponent application of Theorem 1.1 and lean/docs/385.md”

## Project

- Authors: OpenAI.
- Source: *Beal's conjecture and primes of order three*, [https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/385.md](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/385.md), [paper](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf).
- Project repository: [openai/math](https://github.com/openai/math), at commit [d8a83e95](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 11D41, 11D61.
- In Lean Pool: [LeanPool/BealConjecture](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BealConjecture), from the card [LeanPool/projects/beal-conjecture.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/beal-conjecture.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/beal-conjecture.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/beal-conjecture.yaml)
- [Lean Pool at 8288221d: LeanPool/BealConjecture](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/BealConjecture)
