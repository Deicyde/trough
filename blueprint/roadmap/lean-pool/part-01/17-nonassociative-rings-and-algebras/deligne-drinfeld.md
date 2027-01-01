---
declaration: theorem
origin: cited
lean: DeligneDrinfeld.main
statement: formalized
proof: formalized
---

# The Deligne–Drinfeld conjecture

> The rational solutions of antisymmetry, the three-term equation and the four-strand pentagon in the free Lie algebra on two generators form, under the Ihara bracket, a free Lie algebra with one generator in each odd weight 3, 5, 7, and so on. The isomorphism is graded by weight and extends continuously to the completions by weight.

*Quoted from the card [LeanPool/projects/deligne-drinfeld.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/deligne-drinfeld.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists one main result, with its informal statement quoted from the card. The scan finds its declaration in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`DeligneDrinfeld.main`](https://leanpool.github.io/lean-pool/LeanPool/DeligneDrinfeld/Completion.html#DeligneDrinfeld.main) (theorem; a main declaration), declared in [LeanPool/DeligneDrinfeld/Completion.lean, line 612](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DeligneDrinfeld/Completion.lean#L612): “There is a linear isomorphism from the free Lie algebra over the rationals with one generator in each odd weight 3, 5, 7, ... onto the rational solutions of antisymmetry, the three-term equation and the four-strand pentagon. It preserves weight, sends the bracket to the Ihara bracket, and extends to a continuous isomorphism of the completions by weight.” Its source, as the card gives it: “lean/ComparatorChallenges/DeligneDrinfeld.lean, main”

## Project

- Authors: OpenAI.
- Source: *The Deligne–Drinfeld conjecture*, [https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/008.md](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/008.md), [paper](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Deligne-Drinfeld-conjecture-September-23-2026/paper.pdf).
- The card's note on its source: “The port adapts the 21 upstream files from Lean 4.34.1 to Lean 4.36.0 with explicit Mathlib imports and the module system. It drops the OAI namespace prefix and shares scalar-independent proofs between the rational and real developments, including braid and category proofs in BraidCore and SolutionCategories. It removes the unused braid models and the unused real completion.”
- Project repository: [openai/math](https://github.com/openai/math), at commit [25d68c07](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 17B01, 17B70, 11M32.
- In Lean Pool: [LeanPool/DeligneDrinfeld](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DeligneDrinfeld), from the card [LeanPool/projects/deligne-drinfeld.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/deligne-drinfeld.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/deligne-drinfeld.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/deligne-drinfeld.yaml)
- [Lean Pool at e17b2049: LeanPool/DeligneDrinfeld](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DeligneDrinfeld)
