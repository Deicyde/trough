---
declaration: theorem
origin: cited
lean: SunCoding.inducedSunCoding, SunCoding.uniformSunCoding
statement: formalized
proof: formalized
---

# Encoding satisfying assignments by induced sun vertex sets in weakly chordal graphs

> Satisfying assignments of a formula with three signed occurrences per clause correspond bijectively to all vertex sets inducing suns in a weakly chordal graph. Membership of marked vertices recovers the bits. A second graph enforces a common sun size, even with repeated literals.

*Quoted from the card [LeanPool/projects/induced-sun-encodings.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/induced-sun-encodings.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`SunCoding.inducedSunCoding`](https://leanpool.github.io/lean-pool/LeanPool/InducedSunEncodings/SunCoding.html#SunCoding.inducedSunCoding) (theorem; a main declaration), declared in [LeanPool/InducedSunEncodings/SunCoding.lean, line 72](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/InducedSunEncodings/SunCoding.lean#L72): “For any ordered list of r clauses with three signed occurrences each on q Boolean variables, there is a weakly chordal graph on 11q + 76r + 6 vertices, whose vertices split into a clique and a set inducing a graph of maximum degree at most one. The satisfying assignments are in bijection with all vertex sets inducing suns. Membership of a fixed vertex per variable recovers that variable.” Its source, as the card gives it: “https://github.com/Ranbaixin/induced-sun-encodings/blob/bd1a763a7ce0ba7dfb5c34e5a2de579b4fde58e8/SunCoding.lean (SunCoding.inducedSunCoding)”
- [`SunCoding.uniformSunCoding`](https://leanpool.github.io/lean-pool/LeanPool/InducedSunEncodings/SunTable.html#SunCoding.uniformSunCoding) (theorem; a main declaration), declared in [LeanPool/InducedSunEncodings/SunTable.lean, line 39](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/InducedSunEncodings/SunTable.lean#L39): “For the same input there is a weakly chordal graph with the same type of partition on 11q + 228r + 6 vertices. It gives the same correspondence and bit recovery, with exactly 3q + 43r + 3 centers in every induced sun. The count is by vertex set, including when clauses have repeated literals.” Its source, as the card gives it: “https://github.com/Ranbaixin/induced-sun-encodings/blob/bd1a763a7ce0ba7dfb5c34e5a2de579b4fde58e8/SunTable.lean (SunCoding.uniformSunCoding)”

## Project

- Authors: Ran Baixin.
- Source: *Encoding satisfying assignments by induced sun vertex sets in weakly chordal graphs*.
- Project repository: [Ranbaixin/induced-sun-encodings](https://github.com/Ranbaixin/induced-sun-encodings), at commit [bd1a763a](https://github.com/Ranbaixin/induced-sun-encodings/tree/bd1a763a7ce0ba7dfb5c34e5a2de579b4fde58e8).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 05C75, 05C30.
- In Lean Pool: [LeanPool/InducedSunEncodings](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/InducedSunEncodings), from the card [LeanPool/projects/induced-sun-encodings.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/induced-sun-encodings.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/induced-sun-encodings.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/induced-sun-encodings.yaml)
- [Lean Pool at e17b2049: LeanPool/InducedSunEncodings](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/InducedSunEncodings)
