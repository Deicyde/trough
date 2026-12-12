---
declaration: theorem
origin: cited
lean: C183OddsResidualReview.actual_conditioned_strict_odds_gaussian, C183BiasTriangularReview.native_varying_bias_strict_gibbs_gaussian, C183RareStrictReview.native_strict_rare_gibbs_skellam
statement: formalized
proof: formalized
---

# Conditional Gaussian and unconditional Ising odds limits

> In the compensated Ising model, the strict Gibbs log odds have a conditional Gaussian limit after centering by the conditional vertical-current mean times the side quantum. Under unconditioned disorder, the strict log odds have a Gaussian limit at the varying-bias critical scale, and the log odds divided by the domino coefficient have a Skellam limit in the rare-mark regime. The results assume a positive field strength below the exchange coupling.

*Quoted from the card [LeanPool/projects/c183-conditioned-ising.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/c183-conditioned-ising.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C183OddsResidualReview.actual_conditioned_strict_odds_gaussian`](https://leanpool.github.io/lean-pool/LeanPool/C183ConditionedIsing/Equation14.html#C183OddsResidualReview.actual_conditioned_strict_odds_gaussian) (theorem; a main declaration), declared in [LeanPool/C183ConditionedIsing/Equation14.lean, line 20](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/C183ConditionedIsing/Equation14.lean#L20): “Conditioned on all field magnitudes, the centered strict log-odds residual has a Gaussian limit, tested against each fixed bounded continuous function in mean over disorder. As the side L grows, inverse temperature β tends to infinity, with log L eventually bounded by a fixed multiple of β and L greater than four times the ceiling of β squared. The bias is eventually strictly between zero and one. The mean sign times the square root of L and the side quantum times L both converge to finite limits.” Its source, as the card gives it: “C183 Pass B2, Theorem 1, Eq. (14).”
- [`C183BiasTriangularReview.native_varying_bias_strict_gibbs_gaussian`](https://leanpool.github.io/lean-pool/LeanPool/C183ConditionedIsing/Theorem2.html#C183BiasTriangularReview.native_varying_bias_strict_gibbs_gaussian) (theorem; a main declaration), declared in [LeanPool/C183ConditionedIsing/Theorem2.lean, line 34](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/C183ConditionedIsing/Theorem2.lean#L34): “With varying disorder bias and the native critical scaling, the unconditioned strict log odds converge to a centered Gaussian. As inverse temperature β tends to infinity, the torus side L tends to infinity, eventually exceeds twice the ceiling of β squared, and has log L bounded by a fixed multiple of β. The native current scale has a positive finite limit.” Its source, as the card gives it: “C183 Pass B2, Theorem 2, Eqs. (27)–(28).”
- [`C183RareStrictReview.native_strict_rare_gibbs_skellam`](https://leanpool.github.io/lean-pool/LeanPool/C183ConditionedIsing/Theorem2.html#C183RareStrictReview.native_strict_rare_gibbs_skellam) (theorem; a main declaration), declared in [LeanPool/C183ConditionedIsing/Theorem2.lean, line 53](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/C183ConditionedIsing/Theorem2.lean#L53): “In the rare-mark regime, the unconditioned strict log odds divided by the native domino coefficient converge to a symmetric Skellam law. As inverse temperature β tends to infinity, the torus side L tends to infinity, eventually exceeds twice the ceiling of β squared, and has log L bounded by a fixed multiple of β. The positive-mark probability p tends to zero with L²p³ tending to a positive finite limit.” Its source, as the card gives it: “C183 Pass B2, Theorem 2, Eqs. (29)–(30).”

## Project

- Authors: Mark Gladden.
- Source: *Conditional thermal phase odds in a compensated Ising model*, [paper](https://github.com/VanGogh7777/c183-lean/blob/54125a918915643a40ee2c2fb9d2cb948944ef40/paper/c183_pass_b2.pdf).
- Project repository: [VanGogh7777/c183-lean](https://github.com/VanGogh7777/c183-lean), at commit [e4714983](https://github.com/VanGogh7777/c183-lean/tree/e47149835e5889e89fb59ac812dbdcf1567619f6).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 60F05, 82B20.
- In Lean Pool: [LeanPool/C183ConditionedIsing](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/C183ConditionedIsing), from the card [LeanPool/projects/c183-conditioned-ising.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/c183-conditioned-ising.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/c183-conditioned-ising.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/c183-conditioned-ising.yaml)
- [Lean Pool at 96955412: LeanPool/C183ConditionedIsing](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/C183ConditionedIsing)
