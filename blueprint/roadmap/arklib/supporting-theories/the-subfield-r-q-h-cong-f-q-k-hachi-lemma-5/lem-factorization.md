---
declaration: lemma
origin: cited
lean: ArkLib.Lattices.CyclotomicModulus.exists_irreducible_factorization
statement: formalized
---

# Factor existence

For $q \equiv 5 \pmod 8$, $X^{2^\alpha}+1 = p_1 \cdot p_2$ over $\mathbb{F}_q$ with $p_1, p_2$ coprime and irreducible. (Extracted from the two normalized factors; coprimality of the distinct monic irreducibles via `Irreducible.coprime_iff_not_dvd`.)

## Depends on

- [Two irreducible factors](lem-two-factors.md)

## Lean

Stated as [`ArkLib.Lattices.CyclotomicModulus.exists_irreducible_factorization`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ArkLib.Lattices.CyclotomicModulus.exists_irreducible_factorization); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: lattices/hachi_subfield.tex, line 150](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/lattices/hachi_subfield.tex#L150)
