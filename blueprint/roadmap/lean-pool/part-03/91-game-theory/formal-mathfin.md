---
declaration: theorem
origin: cited
lean: MathFin.Market.noArbitrage_iff_exists_isPricingMeasure_of_finite, MathFin.Contracts.Binomial.price_pay_eq_binomialPrice_of_isPricingMeasure, MathFin.exists_market_of_isNormalizedCallPrice, MathFin.Rates.price_pay_vasicekMarket, MathFin.coherentRisk_isLUB
statement: formalized
proof: formalized
---

# Pricing measures, market models and coherent risk

> A common market and contract framework for finite-state asset pricing, binomial pricing, fixed-maturity call price realization, and coherent risk. The library develops filtered probability and martingale tools, a contract language with measurable payoffs, and pricing and risk results for several model families.

*Quoted from the card [LeanPool/projects/formal-mathfin.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/formal-mathfin.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`MathFin.Market.noArbitrage_iff_exists_isPricingMeasure_of_finite`](https://leanpool.github.io/lean-pool/LeanPool/MathFin/Pricing/FTAP/MarketFTAP.html#MathFin.Market.noArbitrage_iff_exists_isPricingMeasure_of_finite) (theorem; a main declaration), declared in [LeanPool/MathFin/Pricing/FTAP/MarketFTAP.lean, line 110](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/MathFin/Pricing/FTAP/MarketFTAP.lean#L110): “On a nonempty finite sample space with measurable singletons and a finite reference measure that charges every state, absence of arbitrage for one asset on a finite trading grid is equivalent to the existence of a pricing measure for the sampled deflated prices.”
- [`MathFin.Contracts.Binomial.price_pay_eq_binomialPrice_of_isPricingMeasure`](https://leanpool.github.io/lean-pool/LeanPool/MathFin/Models/Binomial/Market.html#MathFin.Contracts.Binomial.price_pay_eq_binomialPrice_of_isPricingMeasure) (theorem; a main declaration), declared in [LeanPool/MathFin/Models/Binomial/Market.lean, line 244](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/MathFin/Models/Binomial/Market.lean#L244): “In the binomial model with positive initial spot and time step, no-arbitrage parameters and maturity on the trading grid, every pricing measure gives the binomial price to a single payment at maturity whose contract-language payoff depends only on terminal spot on every scenario.”
- [`MathFin.exists_market_of_isNormalizedCallPrice`](https://leanpool.github.io/lean-pool/LeanPool/MathFin/Models/ModelFree/RoperConverse.html#MathFin.exists_market_of_isNormalizedCallPrice) (theorem; a main declaration), declared in [LeanPool/MathFin/Models/ModelFree/RoperConverse.lean, line 336](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/MathFin/Models/ModelFree/RoperConverse.lean#L336): “Each normalized call price function is realized at maturity one in a market with unit numeraire and a nonnegative terminal asset whose delivery price is one. Its pricing measure reproduces the call price at every positive strike.”
- [`MathFin.Rates.price_pay_vasicekMarket`](https://leanpool.github.io/lean-pool/LeanPool/MathFin/Models/Rates/VasicekMarket.html#MathFin.Rates.price_pay_vasicekMarket) (theorem; a main declaration), declared in [LeanPool/MathFin/Models/Rates/VasicekMarket.lean, line 211](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/MathFin/Models/Rates/VasicekMarket.lean#L211): “In the Vasicek market with measurable Brownian coordinates and a positive mean-reversion coefficient, the stochastic bank-account numeraire is built from the Wiener-integral representation of the integrated rate. The reference probability measure gives the affine bond price for a unit payment at maturity.”
- [`MathFin.coherentRisk_isLUB`](https://leanpool.github.io/lean-pool/LeanPool/MathFin/Risk/AcceptanceSet.html#MathFin.coherentRisk_isLUB) (theorem; a main declaration), declared in [LeanPool/MathFin/Risk/AcceptanceSet.lean, line 107](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/MathFin/Risk/AcceptanceSet.lean#L107): “On a finite state space with measurable singletons and a finite reference measure, a coherent risk measure of losses equals the least upper bound of expected loss over the probability vectors that assign nonpositive expectation to every acceptable loss.”

## Project

- Authors: Raphael Coelho, Robert Martin, Yang Ye, Alfredo Garcia, Aleksey Salkutsan.
- Source: *A Formally Verified Library of Mathematical Finance in Lean 4* by Raphael Coelho, [arXiv:2606.01356](https://arxiv.org/abs/2606.01356).
- Project repository: [formal-applied-math/formal-mathfin](https://github.com/formal-applied-math/formal-mathfin), at commit [55e29a93](https://github.com/formal-applied-math/formal-mathfin/tree/55e29a93e75f10b40f61f45c78a6058b2938045f).
- Provenance: mix, which in Lean Pool's terms means people and AI “both contributed substantially” to its Lean proofs.
- License: Apache-2.0.
- MSC2020: 91G20, 91G70, 60G44.
- In Lean Pool: [LeanPool/MathFin](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/MathFin), from the card [LeanPool/projects/formal-mathfin.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/formal-mathfin.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/formal-mathfin.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/formal-mathfin.yaml)
- [Lean Pool at 96955412: LeanPool/MathFin](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/MathFin)
