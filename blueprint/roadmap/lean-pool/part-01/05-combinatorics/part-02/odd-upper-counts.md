---
declaration: theorem
origin: cited
lean: OMA.solution
statement: formalized
proof: formalized
---

# Counting set families with odd upper counts

> The base-two logarithm of the count of set families on an n-element ground set in which each member belongs to an odd number of members by inclusion, counting itself, divided by 2ⁿ tends to log₂(3/2). The proof uses binary incidence matrices between consecutive Boolean layers and qualitative influence estimates for monotone lattice laws.

*Quoted from the card [LeanPool/projects/odd-upper-counts.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/odd-upper-counts.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists one main result, with its informal statement quoted from the card. The scan finds its declaration in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`OMA.solution`](https://leanpool.github.io/lean-pool/LeanPool/OddUpperCounts/Main.html#OMA.solution) (theorem; a main declaration), declared in [LeanPool/OddUpperCounts/Main.lean, line 5864](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/OddUpperCounts/Main.lean#L5864): “Let F(n) count the families of subsets of an n-element set in which every member is contained in an odd number of members, including itself. Then log₂(F(n)) / 2ⁿ converges to log₂(3/2).” Its source, as the card gives it: “Counting set families with odd upper counts, proof at 44faf9429560934a0b9da9d4d3d084a6e453fd2c; MathOverflow 420184, update asking for the limiting constant.”

## Project

- Authors: Sinity.
- Source: *Counting set families with odd upper counts*, [https://hexagonmath.org/2612.05298](https://hexagonmath.org/2612.05298).
- Project repository: [Sinity/odd-upper-counts](https://github.com/Sinity/odd-upper-counts), at commit [44faf942](https://github.com/Sinity/odd-upper-counts/tree/44faf9429560934a0b9da9d4d3d084a6e453fd2c).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05A16, 05D05.
- In Lean Pool: [LeanPool/OddUpperCounts](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/OddUpperCounts), from the card [LeanPool/projects/odd-upper-counts.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/odd-upper-counts.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/odd-upper-counts.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/odd-upper-counts.yaml)
- [Lean Pool at e17b2049: LeanPool/OddUpperCounts](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/OddUpperCounts)
