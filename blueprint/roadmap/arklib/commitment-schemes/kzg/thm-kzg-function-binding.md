---
declaration: theorem
origin: cited
lean: KZG.FunctionBinding.functionBindingReduction, KZG.FunctionBinding.functionBindingReduction_wins, ARSDH.experiment
statement: formalized
---

# KZG function binding, pointwise

An ARSDH adversary ([Chiesa et al. 2025](https://eprint.iacr.org/2025/902)) receives the keys and outputs a set $S\subseteq\mathbb{F}$ and $h_1,h_2\in G_1$. With $Z_S(X)=\prod_{s\in S}(X-s)$, it wins when $|S|=n+1$, $Z_S(\tau)\neq 0$, $h_1\neq 0$ and $h_2=Z_S(\tau)^{-1}\cdot h_1$. Assume $e(g_1,g_2)\neq 0$ and that $g_1$ generates $G_1$, and fix $n+2$ distinct points of $\mathbb{F}$. If every opening in a list is accepted for a commitment and no polynomial of degree at most $n$ takes all the opened values, then an explicit reduction computes a winning ARSDH answer with $O(n+L)$ group operations for $L$ openings.

## Depends on

- [KZG commitment scheme](def-kzg.md)
- [Opening equation](lem-kzg-opening-eq.md)
- [KZG evaluation binding, pointwise](thm-kzg-binding.md)

## Lean

Stated as [`KZG.FunctionBinding.functionBindingReduction`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.FunctionBinding.functionBindingReduction), [`KZG.FunctionBinding.functionBindingReduction_wins`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.FunctionBinding.functionBindingReduction_wins), [`ARSDH.experiment`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ARSDH.experiment); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: commitments/kzg.tex, line 85](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/commitments/kzg.tex#L85)
