---
declaration: definition
origin: cited
lean: VanishingCheck.Univariate.zeroTest, VanishingCheck.Univariate.Residual.ofOracle, FiniteDomainQuotient.Domain
statement: formalized
---

# Quotient Zero Test

The input is a residual $f$ of degree at most $d$: a polynomial read from the statement and the input oracles, with a verifier program that computes $f(z)$ from oracle queries. One polynomial oracle of degree at most $d$, which the program queries once at $z$, is a residual. The domain $H$ comes with a function that evaluates $Z_H$. There is no witness.

- **Input relation**: $f(h) = 0$ for every $h \in H$
- **Protocol specification**: The prover sends a polynomial oracle $q$ of degree at most $d - |H|$; then the verifier sends a uniformly random $z \in \mathbb{F}$
- **Honest prover**: Sends the quotient $q = f / Z_H$
- **Verifier**: Computes $f(z)$ with the program of the residual, queries $q(z)$, and rejects unless $f(z) = q(z) \cdot Z_H(z)$
- **Output relation**: Every output is accepted; no oracle statements remain

## Depends on

- [Interactive Oracle Reduction](../../../oracle-reductions/definitions/part-01/def-oracle-reduction.md)

## Lean

Formalized as [`VanishingCheck.Univariate.zeroTest`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/VanishingCheck.Univariate.zeroTest), [`VanishingCheck.Univariate.Residual.ofOracle`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/VanishingCheck.Univariate.Residual.ofOracle), [`FiniteDomainQuotient.Domain`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/FiniteDomainQuotient.Domain).

## Sources

- [ArkLib blueprint: proof_systems/simple_protocols.tex, line 206](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/proof_systems/simple_protocols.tex#L206)
