---
declaration: lemma
origin: cited
lean: Cayley.Checker.grid, Cayley.Checker.polarData, Cayley.Checker.polar, Cayley.Polar.packed, Cayley.Polar.vertex_bound, Cayley.Polar.eval_bound, Cayley.Pack.testBit_packN, Cayley.Polar.signs, Cayley.Polar.entries
statement: formalized
proof: formalized
---

# Packed corner pairs

If the integer test passes, $A(p_i,p_j)\ge0$ for every pair of corners.

## Depends on

- [Polarization of the gap](def-polar-gap.md)

## Proof

For a box with denominator $U=2^K$, write $v_i=2U^2p_i$ so that the lifted corners have integer entries. With $T=2^{288}$, bilinearity gives

$$
A\left(\sum_{i=0}^7 T^i v_i,\sum_{j=0}^7 T^{8j}v_j\right)
=\sum_{i,j=0}^7 A(v_i,v_j)T^{i+8j}.
$$

Each coordinate of $v_i$ has magnitude at most $8U^2$. Substitute this bound for each input coordinate, take absolute values of constants, and replace subtraction by addition. By the triangle inequality the result bounds $|A(v_i,v_j)|$ for every pair. The checker requires this bound to be strictly less than $T/2$. Thus adding $T/2$ in each slot produces digits in $[0,T)$ without carries. The top bit of a digit is set precisely when its original entry was nonnegative. A single mask checks all 64 bits.

## Lean

Formalized as [`Cayley.Checker.grid`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.grid), [`Cayley.Checker.polarData`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.polarData), [`Cayley.Checker.polar`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Checker.polar), [`Cayley.Polar.packed`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.packed), [`Cayley.Polar.vertex_bound`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.vertex_bound), [`Cayley.Polar.eval_bound`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.eval_bound), [`Cayley.Pack.testBit_packN`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Pack.testBit_packN), [`Cayley.Polar.signs`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.signs), [`Cayley.Polar.entries`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.Polar.entries).

## Sources

- [Noperthedron blueprint: chapters/polybounds.tex, line 56](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/polybounds.tex#L56)
