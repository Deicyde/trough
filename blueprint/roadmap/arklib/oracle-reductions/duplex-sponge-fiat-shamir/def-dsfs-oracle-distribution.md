---
declaration: definition
origin: cited
lean: OracleSpec.duplexSpongeOracle, OracleSpec.duplexSpongeForwardOracle, OracleSpec.duplexSpongeOracleQueryImpl, OracleSpec.duplexSpongeHashOracleDistribution, OracleSpec.duplexSpongePermutationOracleDistribution, OracleSpec.DuplexSpongeOracleFamily.sample, OracleSpec.DuplexSpongeOracleFamily.answer, OracleSpec.DuplexSpongeOracleFamily.answer_run, OracleSpec.DuplexSpongeOracleFamily.sample_eq
statement: formalized
---

# Ideal permutation oracle distribution (Chiesa and Orrù 2025, Definition 4.2)

Let $\mathcal X,\Sigma$ be finite nonempty statement and alphabet spaces, and let $r$ and $c$ be positive rate and capacity sizes. Let $\mathcal H$ be the set of all functions from $\mathcal X$ to $\Sigma^{c}$, and let $\operatorname{Perm}(S)$ denote the set of bijections of $S$. The ideal permutation oracle distribution is

$$
\mathcal{D}_{\mathfrak S}:=
\left\{
(h,p,p^{-1})
\;\middle|\;
\begin{array}{l}
h\leftarrow\mathsf{U}(\mathcal H)\\
p\leftarrow\mathsf{U}(\operatorname{Perm}(\Sigma^{r+c}))
\end{array}
\right\}.
$$

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Formalized as [`OracleSpec.duplexSpongeOracle`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/OracleSpec.duplexSpongeOracle), [`OracleSpec.duplexSpongeForwardOracle`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/OracleSpec.duplexSpongeForwardOracle), [`OracleSpec.duplexSpongeOracleQueryImpl`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/OracleSpec.duplexSpongeOracleQueryImpl), [`OracleSpec.duplexSpongeHashOracleDistribution`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/OracleSpec.duplexSpongeHashOracleDistribution), [`OracleSpec.duplexSpongePermutationOracleDistribution`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/OracleSpec.duplexSpongePermutationOracleDistribution), [`OracleSpec.DuplexSpongeOracleFamily.sample`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/OracleSpec.DuplexSpongeOracleFamily.sample), [`OracleSpec.DuplexSpongeOracleFamily.answer`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/OracleSpec.DuplexSpongeOracleFamily.answer), [`OracleSpec.DuplexSpongeOracleFamily.answer_run`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/OracleSpec.DuplexSpongeOracleFamily.answer_run), [`OracleSpec.DuplexSpongeOracleFamily.sample_eq`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/OracleSpec.DuplexSpongeOracleFamily.sample_eq).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/transformation.tex, line 31](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/dsfs/transformation.tex#L31)
