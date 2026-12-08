---
declaration: construction
origin: cited
lean: DuplexSponge.start, DuplexSponge.absorb, DuplexSponge.squeeze
statement: formalized
---

# Duplex sponge in overwrite mode (Chiesa and Orrù 2025, Construction 3.3)

Let $h:\mathcal X\to\Sigma^{c}$ be a hash, let $p:\Sigma^{r+c}\to\Sigma^{r+c}$ be a forward function, and let $r$ and $c$ be positive rate and capacity sizes. Write $\mathsf{st}=(s,i_A,i_S)$ for a sponge state ([Sponge state](def-dsfs-duplex-state.md)); rate positions are numbered $0,\ldots,r-1$. The procedures $\mathsf{DS}=(\mathsf{Start},\mathsf{Absorb},\mathsf{Squeeze})$ are defined as follows.

*$\mathsf{Start}^h(\mathbb{x})$* returns the initial sponge state:

$$
\left[\begin{array}{rl}
1.& s_{\mathrm C}\leftarrow h(\mathbb{x});\\
2.& \text{return }((0^{r},s_{\mathrm C}),0,r).
\end{array}\right]
$$

*$\mathsf{Absorb}^p((s,i_A,i_S),(\chi_1,\ldots,\chi_q))$* overwrites the rate segment with the input symbols and returns the updated state:

$$
\left[\begin{array}{rl}
1.& \text{if }q=0:\quad\text{return }(s,i_A,i_S);\\
2.& i_S:=r;\\
3.& \text{for }j=1,\ldots,q:\\
4.& \quad\text{if }i_A=r:\quad s\leftarrow p(s);\quad i_A:=0;\\
5.& \quad s[i_A]:=\chi_j;\quad i_A:=i_A+1;\\
6.& \text{return }(s,i_A,i_S).
\end{array}\right]
$$

In line 5, $s[i_A]:=\chi_j$ replaces only that rate symbol.

*$\mathsf{Squeeze}^p((s,i_A,i_S),\ell)$* reads $\ell$ rate symbols and returns them with the updated state:

$$
\left[\begin{array}{rl}
1.& \text{if }\ell=0:\quad\text{return }((),(s,i_A,i_S));\\
2.& i_A:=0;\\
3.& \text{for }j=1,\ldots,\ell:\\
4.& \quad\text{if }i_S=r:\quad s\leftarrow p(s);\quad i_S:=0;\\
5.& \quad\rho_j:=s[i_S];\quad i_S:=i_S+1;\\
6.& \text{return }((\rho_1,\ldots,\rho_\ell),(s,i_A,i_S)).
\end{array}\right]
$$

Both Lean procedures leave the entire state unchanged on empty input. In ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Construction 3.3), empty absorption resets the squeeze index to $r$.

## Depends on

- [Sponge state](def-dsfs-duplex-state.md)

## Lean

Stated as [`DuplexSponge.start`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/DuplexSponge.start), [`DuplexSponge.absorb`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/DuplexSponge.absorb), [`DuplexSponge.squeeze`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/DuplexSponge.squeeze); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/preliminaries.tex, line 51](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/dsfs/preliminaries.tex#L51)
