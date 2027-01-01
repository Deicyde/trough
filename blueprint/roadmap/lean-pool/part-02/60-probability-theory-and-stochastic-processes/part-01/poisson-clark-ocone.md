---
declaration: theorem
origin: cited
lean: TauCeti.Probability.ae_eq_integral_add_poissonKabanovInt, TauCeti.Probability.ae_eq_zero_of_condExp_addOneDiff_eq_zero, TauCeti.Probability.IsPoissonRandomMeasure.integral_sq_poissonKabanovInt_of_predictable, TauCeti.Probability.exists_clarkOcone_atomic_time_counterexample
statement: formalized
proof: formalized
---

# The Clark-Ocone formula for Poisson random measures

> Proves a Clark-Ocone representation for functionals of a Poisson random measure on a product of time and marks, with sigma-finite intensity and no atom in time. An integrable functional that depends only on the points in a finite horizon (0, S] is its mean plus the compensated Poisson integral of the predictable projection of its add-one difference. The add-one difference must be integrable at almost every point of the horizon, and the projection must have a bounded integrable version that vanishes outside the horizon. The project also proves the isometry of the compensated integral for predictable integrands, the uniqueness statement behind the formula, and a counterexample when time has an atom.

*Quoted from the card [LeanPool/projects/poisson-clark-ocone.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/poisson-clark-ocone.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`TauCeti.Probability.ae_eq_integral_add_poissonKabanovInt`](https://leanpool.github.io/lean-pool/LeanPool/PoissonClarkOcone/Representation.html#TauCeti.Probability.ae_eq_integral_add_poissonKabanovInt) (theorem; a main declaration), declared in [LeanPool/PoissonClarkOcone/Representation.lean, line 620](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PoissonClarkOcone/Representation.lean#L620): “Let the time intensity have no atom and finite mass on (0, S]. Let F be an integrable functional that depends only on the points in (0, S] x Y, and whose add-one difference is integrable under the Poisson law for almost every point of (0, S] x Y. Let U be a bounded integrable predictable integrand that vanishes outside (0, S] x Y and is, for almost every point of (0, S] x Y, a version of the conditional expectation of the add-one difference given the strict past. Then F equals almost surely its mean plus the compensated integral of U.” Its source, as the card gives it: “Theorems 1.1 and 3.1, with different hypotheses.”
- [`TauCeti.Probability.ae_eq_zero_of_condExp_addOneDiff_eq_zero`](https://leanpool.github.io/lean-pool/LeanPool/PoissonClarkOcone/Representation.html#TauCeti.Probability.ae_eq_zero_of_condExp_addOneDiff_eq_zero) (theorem; a main declaration), declared in [LeanPool/PoissonClarkOcone/Representation.lean, line 377](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PoissonClarkOcone/Representation.lean#L377): “Let the time intensity have no atom and finite mass on (0, S]. Let F be a centered integrable functional that depends only on the points in (0, S] x Y. Suppose that, for almost every point of (0, S] x Y, its add-one difference is integrable under the Poisson law and has zero conditional expectation given the strict past. Then F is almost surely zero.” Its source, as the card gives it: “Uniqueness statement used for the representation; not stated in the source.”
- [`TauCeti.Probability.IsPoissonRandomMeasure.integral_sq_poissonKabanovInt_of_predictable`](https://leanpool.github.io/lean-pool/LeanPool/PoissonClarkOcone/ItoIsometry.html#TauCeti.Probability.IsPoissonRandomMeasure.integral_sq_poissonKabanovInt_of_predictable) (theorem; a main declaration), declared in [LeanPool/PoissonClarkOcone/ItoIsometry.lean, line 846](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PoissonClarkOcone/ItoIsometry.lean#L846): “For a predictable integrand that is integrable and square integrable, the second moment of the compensated integral is the integral of the square of the integrand.” Its source, as the card gives it: “Equation (1.7) and Proposition 2.4.”
- [`TauCeti.Probability.exists_clarkOcone_atomic_time_counterexample`](https://leanpool.github.io/lean-pool/LeanPool/PoissonClarkOcone/Representation.html#TauCeti.Probability.exists_clarkOcone_atomic_time_counterexample) (theorem; a main declaration), declared in [LeanPool/PoissonClarkOcone/Representation.lean, line 1079](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PoissonClarkOcone/Representation.lean#L1079): “The uniqueness statement fails when time has an atom. With intensity a unit mass at time 1 and horizon (0, 1], some centered functional with second moment 2 satisfies all its other hypotheses.” Its source, as the card gives it: “Shows that assumption (1.11) cannot be dropped; not stated in the source.”

## Project

- Authors: Google DeepMind.
- Source: *Martingale representation for Poisson processes with applications to minimal variance hedging* by Günter Last, Mathew D. Penrose, [doi:10.1016/j.spa.2011.03.014](https://doi.org/10.1016/j.spa.2011.03.014), [arXiv:1001.3972](https://arxiv.org/abs/1001.3972).
- The card's note on its source: “The source proves the formula for every square-integrable functional and a more general order on the space. The formalized statement assumes integrability instead of square integrability, a product intensity, a finite time horizon, and a bounded integrable predictable version of the conditional difference. Its proof does not use the chaos expansion. The modules are ported from PaperLib release v4.36.0 (Apache-2.0), reduced to what the main results use.”
- Project repository: [google-deepmind/formal-papers](https://github.com/google-deepmind/formal-papers), at commit [73c76b4b](https://github.com/google-deepmind/formal-papers/tree/73c76b4ba5589d4214cc55baeacc7d3984d29c86).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 60G55, 60H07, 60G44.
- In Lean Pool: [LeanPool/PoissonClarkOcone](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PoissonClarkOcone), from the card [LeanPool/projects/poisson-clark-ocone.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/poisson-clark-ocone.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/poisson-clark-ocone.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/poisson-clark-ocone.yaml)
- [Lean Pool at e17b2049: LeanPool/PoissonClarkOcone](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/PoissonClarkOcone)
