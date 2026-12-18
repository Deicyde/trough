---
declaration: theorem
origin: cited
lean: Critical2DKPZ.Provider.exists_isCriticalSHF, Critical2DKPZ.Provider.criticalKPZ_main
statement: formalized
proof: formalized
---

# Construction and convergence of the critical two-dimensional KPZ process

> Constructs the critical two-dimensional stochastic heat flow for each fixed critical parameter. Proves that the associated KPZ field is measurable with respect to the heat flow and is locally in every negative Sobolev space. The centered log heat-kernel pairings of the flow at time t − δ converge in probability in localized negative Sobolev seminorms and in Lᵖ for 1 ≤ p < ∞ against smooth compactly supported tests. The lattice fields for planar simple random walk with independent standard Gaussian disorder and a fixed critical parameter converge jointly in law at finitely many positive times and bounded continuous initial conditions.

*Quoted from the card [LeanPool/projects/critical-kpz.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/critical-kpz.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Critical2DKPZ.Provider.exists_isCriticalSHF`](https://leanpool.github.io/lean-pool/LeanPool/CriticalKPZ/Provider/ExistsIsCriticalSHF.html#Critical2DKPZ.Provider.exists_isCriticalSHF) (theorem; a main declaration), declared in [LeanPool/CriticalKPZ/Provider/ExistsIsCriticalSHF.lean, line 56](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/CriticalKPZ/Provider/ExistsIsCriticalSHF.lean#L56): “For every fixed real parameter there is a critical stochastic heat flow characterized by simultaneous compact-test convergence in law of the Gaussian directed-polymer point-to-point and point-to-plane approximations.”
- [`Critical2DKPZ.Provider.criticalKPZ_main`](https://leanpool.github.io/lean-pool/LeanPool/CriticalKPZ/Provider/CriticalKPZMain.html#Critical2DKPZ.Provider.criticalKPZ_main) (theorem; a main declaration), declared in [LeanPool/CriticalKPZ/Provider/CriticalKPZMain.lean, line 75](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/CriticalKPZ/Provider/CriticalKPZMain.lean#L75): “For every such heat flow there is a heat-flow-measurable critical KPZ field. At any positive time and bounded continuous initial condition it belongs almost surely to every local negative Sobolev class. The centered log heat-kernel pairings of the flow at time t − δ converge in probability in localized negative Sobolev seminorms and in Lᵖ for 1 ≤ p < ∞ against smooth compactly supported tests. The lattice fields use the same critical parameter at every lattice size and converge jointly in law at finitely many times and initial conditions in products of distributions with the extended local negative Sobolev seminorm topology.”

## Project

- Authors: Scott Armstrong, Ahmed Bou-Rabee.
- Source: *The Critical 2D KPZ Process* by Quentin Berger, Francesco Caravenna, Jeremy Clark, Alexander Dunlap, Yu Gu, Ziyang Liu, Shuta Nakajima, Rongfeng Sun, Li-Cheng Tsai, Zuodi Xie, Nikos Zygouras, [arXiv:2610.31614v1](https://arxiv.org/abs/2610.31614v1).
- Mathematical source, as the card gives it: “Berger et al., Theorem A and Theorem 1.2 with Remark 6.5 in the fixed-coupling Gaussian setting. Theorem A is based on Caravenna, Sun and Zygouras, Theorems 1.1 and 9.1.”
- Project repository: [scottnarmstrong/Critical2DKPZ](https://github.com/scottnarmstrong/Critical2DKPZ), at commit [f1c98dac](https://github.com/scottnarmstrong/Critical2DKPZ/tree/f1c98dacb2a83737096bd976019dfa2c5986ee5a).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 60H17, 60G60, 82D60.
- In Lean Pool: [LeanPool/CriticalKPZ](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/CriticalKPZ), from the card [LeanPool/projects/critical-kpz.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/critical-kpz.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/critical-kpz.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/critical-kpz.yaml)
- [Lean Pool at 8288221d: LeanPool/CriticalKPZ](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/CriticalKPZ)
