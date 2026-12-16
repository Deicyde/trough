---
declaration: lemma
origin: cited
lean: Cayley.cTab_err, Cayley.vtxZ, Cayley.vertex_approx, Cayley.vertexCoord_err, Cayley.vS_eq, Cayley.vR_err
statement: formalized
proof: formalized
---

# vertex_approx

Every coordinate of every tabulated vertex is within $2^{-60}$ of the corresponding coordinate of the true vertex of $\operatorname{\mathbf{P}}$.

## Depends on

- [trig_table](lem-trig-table.md)
- [noperthedron](../the-noperthedron/definition-of-the-noperthedron/def-noperthedron.md)

## Proof

The points $C_1, C_2, C_3$ are rational and are rounded to integers $\hat C_i$ over $2^{80}$. The products $\pm \hat R_z(2\pi k/15)\, \hat C_i$ have denominator $2^{160}$. The error of each product of two factors is bounded by the sum of their errors, since the factors have absolute value at most $1$. Thus the coordinate error is at most $2(2^{-71} + 2^{-80}) \le 2^{-61}$.

The checker rounds each coordinate to the nearest multiple of $2^{-77}$ and stores it as an integer over $2^{80}$. The extra error is at most $2^{-78}$, so the total is below $2^{-60}$. Each stored integer is divisible by eight, which makes the blends in Definition [gap_leaf](../boxes-and-leaf-certificates/witness-leaves/def-gap-leaf.md) exact on this grid.

## Lean

Formalized as [`Cayley.cTab_err`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.cTab_err), [`Cayley.vtxZ`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.vtxZ), [`Cayley.vertex_approx`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.vertex_approx), [`Cayley.vertexCoord_err`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.vertexCoord_err), [`Cayley.vS_eq`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.vS_eq), [`Cayley.vR_err`](https://jcreedcmu.github.io/Noperthedron/docs/find/#doc/Cayley.vR_err).

## Sources

- [Noperthedron blueprint: chapters/data.tex, line 52](https://github.com/jcreedcmu/Noperthedron/blob/2a9baf700dd7f84176d40400c431b7ff6ba09545/blueprint/src/chapters/data.tex#L52)
