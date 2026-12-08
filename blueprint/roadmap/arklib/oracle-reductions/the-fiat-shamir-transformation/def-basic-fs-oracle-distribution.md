---
declaration: definition
origin: cited
lean: OracleReduction.sampleFiatShamirChallengeTable, ProtocolSpec.fsVerifierMessageOracle
statement: formalized
---

# Basic Fiat–Shamir oracle distribution (Chiesa and Orrù 2025, Eq. (4))

Let $\mathcal X,\mathsf{Salt}$ be finite statement and salt spaces, and let the message spaces of the public-coin IP be finite and nonempty. Number the verifier messages $1,\ldots,\mathsf{k}_{\mathrm V}$, and let $m_i$ count the prover messages preceding verifier message $i$. The basic-FS oracle distribution $\mathcal{D}_{\mathrm{IP}}$ samples independently

$$
f_i\leftarrow\mathsf{U}\!\left(
\mathcal X\times\mathsf{Salt}\times
\prod_{j=1}^{m_i}\mathcal M_{\mathbf{P},j}
\longrightarrow\mathcal M_{\mathbf{V},i}\right)
\qquad(i\in[\mathsf{k}_{\mathrm V}]).
$$

The $i$-th round oracle answers a query $(\mathbb{x},\tau,\alpha_1,\ldots,\alpha_{m_i})$ with the corresponding value of $f_i$. Repeating a query to the same round oracle returns the same answer. If no prover message precedes round $i$, its oracle input consists only of the instance and salt. The paper uses $\mathcal X=\{0,1\}^{\le n}$ and $\mathsf{Salt}=\{0,1\}^{\delta}$.

## Depends on

- [Fiat–Shamir Oracle Specification](def-fiat-shamir-spec.md)

## Lean

Formalized as [`OracleReduction.sampleFiatShamirChallengeTable`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/OracleReduction.sampleFiatShamirChallengeTable), [`ProtocolSpec.fsVerifierMessageOracle`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ProtocolSpec.fsVerifierMessageOracle).

## Sources

- [ArkLib blueprint: oracle_reductions/fiat_shamir_basic.tex, line 13](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/fiat_shamir_basic.tex#L13)
