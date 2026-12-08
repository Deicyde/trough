---
declaration: definition
origin: cited
lean: SpongeUnit, SpongeSize, DuplexSponge, CanonicalDuplexSponge, DuplexSponge.absorbPos_lt_N, DuplexSponge.squeezePos_lt_N
statement: formalized
---

# Sponge state

Let the alphabet be finite with default symbol $0$, and let the rate and capacity sizes be positive. A sponge state is a tuple

$$
\mathsf{st}=(s,i_A,i_S)
\in\mathsf{DState}
$$

consisting of a permutation state

$$
s=(s_{\mathrm R},s_{\mathrm C})
\in\Sigma^{r+c},
\qquad
s_{\mathrm R}\in\Sigma^{r},\quad
s_{\mathrm C}\in\Sigma^{c},
$$

with rate segment $s_{\mathrm R}$ and capacity segment $s_{\mathrm C}$, and two indices $i_A,i_S\in[0,r]$. Absorb and squeeze return states of this same form, so both indices remain between $0$ and $r$, and hence strictly below the state width $r+c$.

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Formalized as [`SpongeUnit`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/SpongeUnit), [`SpongeSize`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/SpongeSize), [`DuplexSponge`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/DuplexSponge), [`CanonicalDuplexSponge`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/CanonicalDuplexSponge), [`DuplexSponge.absorbPos_lt_N`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/DuplexSponge.absorbPos_lt_N), [`DuplexSponge.squeezePos_lt_N`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/DuplexSponge.squeezePos_lt_N).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/preliminaries.tex, line 96](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/dsfs/preliminaries.tex#L96)
