---
declaration: theorem
origin: cited
lean: FLT.Bosses.B4_proof
statement: formalized
---

# Wiles_Frey_again

If $\overline{\rho}$ is the mod $p$ Galois representation associated to a Frey package $(a,b,c,p)$ then $\overline{\rho}$ is reducible.

## Depends on

Its statement uses no other node of the blueprint.

## Proof depends on

- [Frey_curve_hardly_ramified](frey-curve-hardly-ramified.md)
- [hardly_ramified_reducible](hardly-ramified-reducible.md)

## Proof

Indeed, $\rho$ is hardly ramified by theorem [Frey_curve_hardly_ramified](frey-curve-hardly-ramified.md) and thus reducible by theorem [hardly_ramified_reducible](hardly-ramified-reducible.md).

## Lean

Stated as [`FLT.Bosses.B4_proof`](https://ImperialCollegeLondon.github.io/FLT/docs/find/#doc/FLT.Bosses.B4_proof); the blueprint marks no proof of it as formalized.

## Sources

- [Fermat's Last Theorem (Imperial) blueprint: chapter/ch03freyreduction.tex, line 142](https://github.com/ImperialCollegeLondon/FLT/blob/9b206551518fab091d7c5170fece4e0f414646cc/blueprint/src/chapter/ch03freyreduction.tex#L142)
