# KZG

ArkLib formalizes the KZG polynomial commitment scheme ([Kate et al. 2010](https://doi.org/10.1007/978-3-642-17373-8_11)) in additive notation over a finite field $\mathbb{F}$. Fix $\mathbb{F}$-modules $G_1,G_2,G_T$ with elements $g_1\in G_1$ and $g_2\in G_2$, and an $\mathbb{F}$-bilinear pairing $e:G_1\times G_2\to G_T$. The SDH-based security statements below assume $e(g_1,g_2)\neq 0$ and that $a\mapsto a\cdot g_1$ is surjective. Fix a maximal degree $n$. The committed data is a coefficient vector $(a_0,\ldots,a_n)\in\mathbb{F}^{n+1}$, that is, a polynomial $f$ of degree at most $n$; a query is a point $q\in\mathbb{F}$ and its response is $f(q)$. Only $\mathbb{F}=\mathbb{Z}_r$ for the prime order $r$ of the groups is realizable in practice.

In the algebraic group model, ArkLib also proves extractability, evaluation binding, and function binding by computable reductions to $(n,1)$-PairingDLog with additive error $1/|\mathbb{F}|$, assuming only $e(g_1,g_2)\neq 0$ and a complete polynomial root finder. These bounds include $n=0$, and CompPoly's executable finite-field root finder satisfies the completeness contract under its splitter-validity hypothesis. The randomized bounds also instantiate CompPoly's Las Vegas splitter with sampled probe tables; enumeration fallback gives unconditional completeness, with no running-time claim.

In the Type 3 generic group model, both existing binding games have advantage at most $((n+1)(q+2n+3)(q+2n+4)+2)/|\mathbb{F}|$, assuming only $e(g_1,g_2)\neq 0$, with no generator-surjectivity assumption. Root finding is scalar work, so the proof can use field enumeration without changing the operation count. The FKL translation followed by recovery from the first inconsistent claim uses at most $q+n+1$ group operations, independently of the number of openings.

- [KZG commitment scheme](def-kzg.md)
- [KZG correctness](thm-kzg-correctness.md)
- [Opening equation](lem-kzg-opening-eq.md)
- [KZG evaluation binding, pointwise](thm-kzg-binding.md)
- [KZG evaluation binding from $t$-SDH](cor-kzg-binding-game.md)
- [KZG function binding, pointwise](thm-kzg-function-binding.md)
- [KZG function binding from ARSDH](cor-kzg-function-binding-game.md)
