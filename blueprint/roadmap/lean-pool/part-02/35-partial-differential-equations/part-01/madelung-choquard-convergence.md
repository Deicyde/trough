---
declaration: theorem
origin: cited
lean: C19Madelung.Launch.live_local_momentum_balance, C19Madelung.MatterJet.stress_madelung, C19Madelung.exists_live_moving_choquard
statement: formalized
proof: formalized
---

# Madelung dynamics and moving Choquard convergence on a cubic lattice

> Derives the exact polarized lattice momentum balance and the continuum Madelung stress identity. Two prepared layers of the reciprocal centered update track one axially boosted nonzero Choquard profile with uniform scaled field and square-norm bond estimates over a fixed slow-time interval.

*Quoted from the card [LeanPool/projects/madelung-choquard-convergence.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/madelung-choquard-convergence.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C19Madelung.Launch.live_local_momentum_balance`](https://leanpool.github.io/lean-pool/LeanPool/MadelungChoquardConvergence/NativeMomentum.html#C19Madelung.Launch.live_local_momentum_balance) (theorem; a main declaration), declared in [LeanPool/MadelungChoquardConvergence/NativeMomentum.lean, line 150](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MadelungChoquardConvergence/NativeMomentum.lean#L150): “The native area current obeys an exact local momentum balance.”
- [`C19Madelung.MatterJet.stress_madelung`](https://leanpool.github.io/lean-pool/LeanPool/MadelungChoquardConvergence/ContinuumStress.html#C19Madelung.MatterJet.stress_madelung) (theorem; a main declaration), declared in [LeanPool/MadelungChoquardConvergence/ContinuumStress.lean, line 156](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MadelungChoquardConvergence/ContinuumStress.lean#L156): “The envelope stress splits into convection and quantum stress at positive density.”
- [`C19Madelung.exists_live_moving_choquard`](https://leanpool.github.io/lean-pool/LeanPool/MadelungChoquardConvergence/MovingChoquardConvergence.html#C19Madelung.exists_live_moving_choquard) (theorem; a main declaration), declared in [LeanPool/MadelungChoquardConvergence/MovingChoquardConvergence.lean, line 267](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MadelungChoquardConvergence/MovingChoquardConvergence.lean#L267): “Both live fields track a single nonzero moving Choquard profile on each fixed slow-time interval.”

## Project

- Authors: G. D. Partin.
- Source: *LeanMadelungDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanMadelungDerivation](https://github.com/gpartin/LeanMadelungDerivation), at commit [6bccaa6d](https://github.com/gpartin/LeanMadelungDerivation/tree/6bccaa6d2096b5b45ddb7fbe34dbb6535e8d8635).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 35Q55, 35Q40.
- In Lean Pool: [LeanPool/MadelungChoquardConvergence](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MadelungChoquardConvergence), from the card [LeanPool/projects/madelung-choquard-convergence.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/madelung-choquard-convergence.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/madelung-choquard-convergence.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/madelung-choquard-convergence.yaml)
- [Lean Pool at e17b2049: LeanPool/MadelungChoquardConvergence](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MadelungChoquardConvergence)
