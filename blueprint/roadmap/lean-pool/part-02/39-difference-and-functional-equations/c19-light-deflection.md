---
declaration: theorem
origin: cited
lean: LightDeflection.Dynamic.behindTip, LightDeflection.Dynamic.allSitesTest, LightDeflection.Dynamic.noUniversalLimit, LightDeflection.Dynamic.cannotReverseAlone, LightDeflection.Dynamic.weakPassage, LightDeflection.Dynamic.Flyby.complete, LightDeflection.Dynamic.Flyby.Carrier.balance
statement: formalized
proof: formalized
---

# Finite-time transverse energy transport in a nonlinear C19 lattice

> A finite patch of a Maxwell carrier traveling along (0, 1, 1) meets a weak point source. The component-0 amplitude and component-2 bias are both nonzero, with amp² + bias² = 361. When the splice passes through a tip at lateral offset at least two and every other prepared site lies at least two depth layers behind it, the first component-0 reading is straight and the next update gives a strict inward signal. Finite propagation gives a sign test on the full reachable region. For the tip and its C19 neighbor two depth layers back on the same diagonal, the joint-change penalty is bounded at each fixed cutoff. Persistence on a six-site detector assumes uniform reference and response bounds and a strict inequality involving the limit of the early inward magnitude divided by source strength as the strength tends to zero from above. The outgoing angle remains open. A growing-aperture scan captures the weighted, time-integrated crossing current summed over all components after subtraction of the matching empty-launch control, and a balance for nonnegative carrier energy separates native exchange from directed bond transport.

*Quoted from the card [LeanPool/projects/c19-light-deflection.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-light-deflection.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LightDeflection.Dynamic.behindTip`](https://leanpool.github.io/lean-pool/LeanPool/C19LightDeflection/FirstTurn.html#LightDeflection.Dynamic.behindTip) (theorem; a main declaration), declared in [LeanPool/C19LightDeflection/FirstTurn.lean, line 959](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19LightDeflection/FirstTurn.lean#L959): “Splice the finite launch through its tip at lateral offset at least two, with every other prepared site at least two depth layers behind the tip. For a sufficiently weak positive point source, the first component-0 reading is forward with zero sideways current. At the next update, the sum over all seven advancing links has positive forward and strictly inward transverse readings. The transverse result equals the six-site detector contrast.”
- [`LightDeflection.Dynamic.allSitesTest`](https://leanpool.github.io/lean-pool/LeanPool/C19LightDeflection/FullSupport.html#LightDeflection.Dynamic.allSitesTest) (theorem; a main declaration), declared in [LeanPool/C19LightDeflection/FullSupport.lean, line 934](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19LightDeflection/FullSupport.lean#L934): “For any finite horizon and any finite detector covering the reachable sites, the cumulative transverse component-0 reading is negative exactly when the change in the adjusted moment on the reachable patch is smaller than the accumulated remainder there.”
- [`LightDeflection.Dynamic.noUniversalLimit`](https://leanpool.github.io/lean-pool/LeanPool/C19LightDeflection/FixedTime.html#LightDeflection.Dynamic.noUniversalLimit) (theorem; a main declaration), declared in [LeanPool/C19LightDeflection/FixedTime.lean, line 182](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19LightDeflection/FixedTime.lean#L182): “For each screen there exists a freely evolving period-three history with zero χ and vanishing component-0 current whose accumulated change term fails to converge. This example concerns unrestricted free evolution.”
- [`LightDeflection.Dynamic.cannotReverseAlone`](https://leanpool.github.io/lean-pool/LeanPool/C19LightDeflection/FixedTime.html#LightDeflection.Dynamic.cannotReverseAlone) (theorem; a main declaration), declared in [LeanPool/C19LightDeflection/FixedTime.lean, line 558](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19LightDeflection/FixedTime.lean#L558): “Prepare the tip at lateral offset at least two and its C19 neighbor two depth layers back on the same diagonal. At each fixed cutoff, sufficiently weak positive sources make the joint-change penalty smaller than half the initial inward magnitude. The allowed strength may depend on the cutoff. A nonnegative cumulative reading then requires a correction larger than that half.”
- [`LightDeflection.Dynamic.weakPassage`](https://leanpool.github.io/lean-pool/LeanPool/C19LightDeflection/Persistence.html#LightDeflection.Dynamic.weakPassage) (theorem; a main declaration), declared in [LeanPool/C19LightDeflection/Persistence.lean, line 436](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19LightDeflection/Persistence.lean#L436): “For the same diagonal two-site launch, assume a bound R on the zero-source reference total at every cutoff and a bound C s² on the response penalty at every cutoff for sufficiently small positive source strength s. The margin is the limit of the early inward magnitude divided by s as s tends to zero from above. If twice the square root of C R is strictly below this margin, the six-site cumulative reading stays negative from update two and converges to a negative limit for sufficiently small positive s.”
- [`LightDeflection.Dynamic.Flyby.complete`](https://leanpool.github.io/lean-pool/LeanPool/C19LightDeflection/Flight.html#LightDeflection.Dynamic.Flyby.complete) (theorem; a main declaration), declared in [LeanPool/C19LightDeflection/Flight.lean, line 100](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19LightDeflection/Flight.lean#L100): “At cutoff N, every aperture containing the reachable patch at N + 1 gives the same weighted detector-plane sum of the time-integrated current over all components after subtraction of the matching empty-launch control.”
- [`LightDeflection.Dynamic.Flyby.Carrier.balance`](https://leanpool.github.io/lean-pool/LeanPool/C19LightDeflection/CarrierEnergy.html#LightDeflection.Dynamic.Flyby.Carrier.balance) (theorem; a main declaration), declared in [LeanPool/C19LightDeflection/CarrierEnergy.lean, line 95](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19LightDeflection/CarrierEnergy.lean#L95): “Under the native freely evolving update, the change in the nonnegative two-layer carrier energy equals local exchange plus the signed sum of bond flows.”

## Project

- Authors: G. D. Partin.
- Source: *LeanLensingDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanLensingDerivation](https://github.com/gpartin/LeanLensingDerivation), at commit [e4d6feb1](https://github.com/gpartin/LeanLensingDerivation/tree/e4d6feb1cb68f54ecab7dcf7facc51c7c1fc4ae3).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 39A14, 78A25.
- In Lean Pool: [LeanPool/C19LightDeflection](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19LightDeflection), from the card [LeanPool/projects/c19-light-deflection.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-light-deflection.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/c19-light-deflection.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-light-deflection.yaml)
- [Lean Pool at e17b2049: LeanPool/C19LightDeflection](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19LightDeflection)
