---
declaration: lemma
origin: cited
lean: KummerCriterion.infinite_of_forall_finite_set_not_cover
statement: formalized
proof: formalized
---

# infinite-of-escape

Let $P$ be a predicate on the natural numbers. If no finite set contains every $n$ with $P(n)$, then $\{n \mid P(n)\}$ is infinite.

## Depends on

Its statement uses no other node of the blueprint.

## Proof

If the set were finite, it would itself be a finite covering set.

## Lean

Formalized as [`KummerCriterion.infinite_of_forall_finite_set_not_cover`](https://riccardobrasca.github.io/KummerCriterion/docs/find/#doc/KummerCriterion.infinite_of_forall_finite_set_not_cover).

## Sources

- [Kummer's criterion blueprint: subsections/irregular-primes-carlitz.tex, line 42](https://github.com/riccardobrasca/KummerCriterion/blob/624f47eb995c4a6c19b784c1dd73029c6fd10d31/blueprint/src/subsections/irregular-primes-carlitz.tex#L42)
