---
declaration: theorem
origin: cited
lean: PortGlobal.classification, PortFour.classification
statement: formalized
proof: formalized
---

# Sharp support bounds for integer two-port permanent junctions

> Fix an integer square matrix and prescribe a common nonzero permanent c for its two crossed single port deletions. The full permanent, the two single principal port deletions and the double principal port deletion must vanish. For every feasible order n, port pair and c, the minimum number of nonzero positions is n + 6. In order four the same matrix can minimize the support and the number of entries of magnitude above one. A transfer-two construction already appears in work by akiezun.

*Quoted from the card [LeanPool/projects/permanent-port-minima.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/permanent-port-minima.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`PortGlobal.classification`](https://leanpool.github.io/lean-pool/LeanPool/PermanentPortMinima/PortGlobal.html#PortGlobal.classification) (theorem; a main declaration), declared in [LeanPool/PermanentPortMinima/PortGlobal.lean, line 339](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PermanentPortMinima/PortGlobal.lean#L339): “Require an integer square matrix to have a nonzero common permanent c for its two crossed port deletions, with zero permanent for the full matrix, both single principal port deletions and the double principal port deletion. Feasibility at prescribed ports is equivalent to distinct ports, n at least four and c nonzero and even. The support minimum is n + 6 in every feasible case.” Its source, as the card gives it: “https://github.com/Ranbaixin/permanent-port-minima/blob/4da3a9c855e84a651bfd07e597d0fe818e2c762a/PortGlobal.lean (PortGlobal.classification)”
- [`PortFour.classification`](https://leanpool.github.io/lean-pool/LeanPool/PermanentPortMinima/PortFour.html#PortFour.classification) (theorem; a main declaration), declared in [LeanPool/PermanentPortMinima/PortFour.lean, line 354](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PermanentPortMinima/PortFour.lean#L354): “In order four, the two-port conditions are feasible for distinct ports and nonzero even c. The minimum support is ten and the least number of entries of magnitude greater than one is zero when the absolute value of c is two, and two otherwise. Each minimum holds among all feasible integer matrices with the given ports and c. One matrix attains both.” Its source, as the card gives it: “https://github.com/Ranbaixin/permanent-port-minima/blob/4da3a9c855e84a651bfd07e597d0fe818e2c762a/PortFour.lean (PortFour.classification)”

## Project

- Authors: Ran Baixin.
- Source: *Sharp support bounds for integer two-port permanent junctions*.
- Project repository: [Ranbaixin/permanent-port-minima](https://github.com/Ranbaixin/permanent-port-minima), at commit [4da3a9c8](https://github.com/Ranbaixin/permanent-port-minima/tree/4da3a9c855e84a651bfd07e597d0fe818e2c762a).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 15A15, 05A05.
- In Lean Pool: [LeanPool/PermanentPortMinima](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PermanentPortMinima), from the card [LeanPool/projects/permanent-port-minima.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/permanent-port-minima.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/permanent-port-minima.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/permanent-port-minima.yaml)
- [Lean Pool at e17b2049: LeanPool/PermanentPortMinima](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PermanentPortMinima)
