---
declaration: lemma
origin: cited
lean: Cayley.Checker.grid, Cayley.Checker.polarData, Cayley.Checker.polar, Cayley.Polar.code, Cayley.Polar.coeff, Cayley.Polar.regroup, Cayley.Polar.packed, Cayley.Polar.vertex_bound, Cayley.Polar.eval_bound, Cayley.Polar.entry_bound, Cayley.Polar.coeff_bound, Cayley.Pack.sign_of_bit, Cayley.Pack.signs, Cayley.Polar.entries
statement: formalized
proof: formalized
---

# Packed Bernstein coefficients

Write $e(i)=i_0+3i_1+9i_2$ where $i=i_0+2i_1+4i_2$ has binary digits $i_0,i_1,i_2$. If the integer test passes, then

$$
C_k=\sum_{e(i)+e(j)=k} A(p_i,p_j)\ge0 \qquad (0\le k<27).
$$

## Depends on

- [Polarization of the gap](def-polar-gap.md)

## Proof

For a box with denominator $U=2^K$, write $v_i=2U^2p_i$ so that the lifted corners have integer entries. With $T=2^{288}$, bilinearity gives

$$
A\left(\sum_{i=0}^7 T^{e(i)}v_i,\sum_{j=0}^7 T^{e(j)}v_j\right)
=(2U^2)^2\sum_{k=0}^{26} C_k T^k.
$$

Each coordinate of $v_i$ has magnitude at most $8U^2$. The checker requires $K\le16$, point coordinates of magnitude at most $2^{88}$, a normal of one-norm at most $2^{46}$ and an outer score of magnitude at most $2^{127}$, all in integer units. Substituting these bounds, taking absolute values of constants and replacing subtraction by addition gives $|A(v_i,v_j)|\le 2^{280}$ in both charts and both contact cases. Even summing all 64 terms gives a magnitude at most $2^{286}\lt T/2$. Thus adding $T/2$ in each slot produces digits in $[0,T)$ without carries. A single mask checks all 27 high bits, each of which records the nonnegativity of its coefficient.

## Lean

Formalized as [`Cayley.Checker.grid`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.grid), [`Cayley.Checker.polarData`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.polarData), [`Cayley.Checker.polar`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.polar), [`Cayley.Polar.code`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.code), [`Cayley.Polar.coeff`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.coeff), [`Cayley.Polar.regroup`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.regroup), [`Cayley.Polar.packed`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.packed), [`Cayley.Polar.vertex_bound`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.vertex_bound), [`Cayley.Polar.eval_bound`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.eval_bound), [`Cayley.Polar.entry_bound`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.entry_bound), [`Cayley.Polar.coeff_bound`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.coeff_bound), [`Cayley.Pack.sign_of_bit`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Pack.sign_of_bit), [`Cayley.Pack.signs`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Pack.signs), [`Cayley.Polar.entries`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.entries).

## Sources

- [Noperthedron blueprint: chapters/polybounds.tex, line 56](https://github.com/jcreedcmu/Noperthedron/blob/5ed2491642ba6eb31050116ce291229b2af6e2fb/blueprint/src/chapters/polybounds.tex#L56)
