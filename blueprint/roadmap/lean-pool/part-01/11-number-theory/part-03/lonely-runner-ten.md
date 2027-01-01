---
declaration: theorem
origin: cited
lean: LonelyRunner.lrc_five, LonelyRunner.lrc_six, LonelyRunner.lrc_seven, LonelyRunner.lrc_eight, LonelyRunner.lrc_nine, LonelyRunner.hypH_ten, LonelyRunnerConjecture.lonely_runner_conjecture.variants.up_to_five_runners, LonelyRunnerConjecture.lonely_runner_conjecture.variants.up_to_ten_runners
statement: formalized
proof: formalized
---

# The lonely runner conjecture up to ten runners

> Proves the lonely runner bound for at most ten runners, including the stationary runner. The development formalizes both the positive-integer speed formulation and the signed-speed formulation on the unit circle. It uses lattice covolume bounds, tight-orbit arguments, and kernel-checked finite certificates.

*Quoted from the card [LeanPool/projects/lonely-runner-ten.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/lonely-runner-ten.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 8 main results, each with its informal statement quoted from the card. The scan finds 8 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LonelyRunner.lrc_five`](https://leanpool.github.io/lean-pool/LeanPool/LonelyRunnerTen/LonelyRunner/LRC5.html#LonelyRunner.lrc_five) (theorem; a main declaration), declared in [LeanPool/LonelyRunnerTen/LonelyRunner/LRC5.lean, line 235](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LonelyRunnerTen/LonelyRunner/LRC5.lean#L235): “The lonely runner bound holds for five distinct positive integer speeds.”
- [`LonelyRunner.lrc_six`](https://leanpool.github.io/lean-pool/LeanPool/LonelyRunnerTen/LonelyRunner/LRC6.html#LonelyRunner.lrc_six) (theorem; a main declaration), declared in [LeanPool/LonelyRunnerTen/LonelyRunner/LRC6.lean, line 219](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LonelyRunnerTen/LonelyRunner/LRC6.lean#L219): “The lonely runner bound holds for six distinct positive integer speeds.”
- [`LonelyRunner.lrc_seven`](https://leanpool.github.io/lean-pool/LeanPool/LonelyRunnerTen/LRC89/LRC7.html#LonelyRunner.lrc_seven) (theorem; a main declaration), declared in [LeanPool/LonelyRunnerTen/LRC89/LRC7.lean, line 115](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LonelyRunnerTen/LRC89/LRC7.lean#L115): “The lonely runner bound holds for seven distinct positive integer speeds.”
- [`LonelyRunner.lrc_eight`](https://leanpool.github.io/lean-pool/LeanPool/LonelyRunnerTen/LRC89/LRC8.html#LonelyRunner.lrc_eight) (theorem; a main declaration), declared in [LeanPool/LonelyRunnerTen/LRC89/LRC8.lean, line 81](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LonelyRunnerTen/LRC89/LRC8.lean#L81): “The lonely runner bound holds for eight distinct positive integer speeds.”
- [`LonelyRunner.lrc_nine`](https://leanpool.github.io/lean-pool/LeanPool/LonelyRunnerTen/LRC89/LRC9.html#LonelyRunner.lrc_nine) (theorem; a main declaration), declared in [LeanPool/LonelyRunnerTen/LRC89/LRC9.lean, line 94](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LonelyRunnerTen/LRC89/LRC9.lean#L94): “The lonely runner bound holds for nine distinct positive integer speeds.”
- [`LonelyRunner.hypH_ten`](https://leanpool.github.io/lean-pool/LeanPool/LonelyRunnerTen/LRC89/LRC9.html#LonelyRunner.hypH_ten) (theorem; a main declaration), declared in [LeanPool/LonelyRunnerTen/LRC89/LRC9.lean, line 98](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LonelyRunnerTen/LRC89/LRC9.lean#L98): “The bound holds simultaneously for every number of moving runners below ten.”
- [`LonelyRunnerConjecture.lonely_runner_conjecture.variants.up_to_five_runners`](https://leanpool.github.io/lean-pool/LeanPool/LonelyRunnerTen/LRC89/FormalConjecturesBridge.html#LonelyRunnerConjecture.lonely_runner_conjecture.variants.up_to_five_runners) (theorem; a main declaration), declared in [LeanPool/LonelyRunnerTen/LRC89/FormalConjecturesBridge.lean, line 122](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LonelyRunnerTen/LRC89/FormalConjecturesBridge.lean#L122): “With one to four moving runners of distinct nonzero signed integer speeds, the loneliness gap on the unit circle is at least one over the total number of runners.”
- [`LonelyRunnerConjecture.lonely_runner_conjecture.variants.up_to_ten_runners`](https://leanpool.github.io/lean-pool/LeanPool/LonelyRunnerTen/LRC89/FormalConjecturesBridge.html#LonelyRunnerConjecture.lonely_runner_conjecture.variants.up_to_ten_runners) (theorem; a main declaration), declared in [LeanPool/LonelyRunnerTen/LRC89/FormalConjecturesBridge.lean, line 130](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LonelyRunnerTen/LRC89/FormalConjecturesBridge.lean#L130): “With one to nine moving runners of distinct nonzero signed integer speeds, the loneliness gap on the unit circle is at least one over the total number of runners.”

## Project

- Authors: David H. Silver.
- Source: *Nine and ten lonely runners* by Tanupat Trakulthongchai, [doi:10.37236/14972](https://doi.org/10.37236/14972), [https://www.combinatorics.org/ojs/index.php/eljc/article/view/v33i2p46](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v33i2p46).
- Project repository: [silverdavi/lonely-runner-ten-palomar](https://github.com/silverdavi/lonely-runner-ten-palomar), at commit [13c84483](https://github.com/silverdavi/lonely-runner-ten-palomar/tree/13c844837c432cf6f706e4e501d9ff5ccc16113f).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”. The card's note: “David H. Silver supervised the AI agents that generated the Lean and C++ code. The Lean certificate checker and proof modules are attributed to Silver. The signed-speed statement also credits the Formal Conjectures authors.”
- License: Apache-2.0.
- MSC2020: 11J13, 05D10.
- In Lean Pool: [LeanPool/LonelyRunnerTen](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LonelyRunnerTen), from the card [LeanPool/projects/lonely-runner-ten.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/lonely-runner-ten.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/lonely-runner-ten.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/lonely-runner-ten.yaml)
- [Lean Pool at e17b2049: LeanPool/LonelyRunnerTen](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/LonelyRunnerTen)
