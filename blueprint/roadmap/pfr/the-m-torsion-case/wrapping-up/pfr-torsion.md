---
declaration: theorem
origin: cited
lean: torsion_PFR
statement: formalized
proof: formalized
---

# PFR

Suppose that $G$ is an abelian group of torsion $m$ (not necessarily finite). If $A \subset G$ is a finite non-empty set with $|A+A| \leq K|A|$, then $A$ can be covered by at most $mK^{256m^3+1}$ translates of a finite subspace $H$ of $G$ with $|H| \leq |A|$.

## Depends on

Its statement uses no other node of the blueprint.

## Proof depends on

- [pfr_aux_torsion](pfr-aux-torsion.md)

## Proof

If $G$ is finite, repeat the proof of [PFR](../../proof-of-pfr/pfr.md), but with [Lemma pfr_aux_torsion](pfr-aux-torsion.md) in place of [Lemma pfr_aux](../../proof-of-pfr/pfr-aux.md). In general, reduce to the finite span of $A$ over $\mathrm{Z}/m\mathrm{Z}$.

## Lean

Formalized as [`torsion_PFR`](https://teorth.github.io/pfr/docs/find/#doc/torsion_PFR).

## Sources

- [Polynomial Freiman-Ruzsa blueprint: chapter/torsion.tex, line 892](https://github.com/teorth/pfr/blob/52454fd707e7257b7c404423193ea2531c6509ff/blueprint/src/chapter/torsion.tex#L892)
