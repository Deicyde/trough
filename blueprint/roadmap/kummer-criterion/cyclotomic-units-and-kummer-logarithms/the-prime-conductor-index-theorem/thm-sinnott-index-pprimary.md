---
declaration: theorem
origin: cited
lean: KummerCriterion.cyclotomicUnitIndex_primeConductor_pPrimary
statement: formalized
proof: formalized
---

# sinnott-index-pprimary

For every odd prime conductor,

$$
p\mid[(\mathcal O_{K^+})^\times:C^+_{\mathrm{norm}}]
\Longleftrightarrow
p\mid h^+(K).
$$

## Depends on

- [index-pprimary-aux](thm-index-pprimary-aux.md)

## Proof

For $p=3$ the field $K^+$ is $\mathbb{Q}$: the normalised subgroup is the whole unit group $\{\pm1\}$ and $h^+=1$, so both sides are false. For $p\ge5$ this is [Theorem index-pprimary-aux](thm-index-pprimary-aux.md).

## Lean

Formalized as [`KummerCriterion.cyclotomicUnitIndex_primeConductor_pPrimary`](https://riccardobrasca.github.io/KummerCriterion/docs/find/#doc/KummerCriterion.cyclotomicUnitIndex_primeConductor_pPrimary).

## Sources

- [Kummer's criterion blueprint: subsections/cyclotomic-units.tex, line 447](https://github.com/riccardobrasca/KummerCriterion/blob/624f47eb995c4a6c19b784c1dd73029c6fd10d31/blueprint/src/subsections/cyclotomic-units.tex#L447)
