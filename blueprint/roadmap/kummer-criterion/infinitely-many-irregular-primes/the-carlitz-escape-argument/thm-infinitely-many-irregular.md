---
declaration: theorem
origin: cited
lean: KummerCriterion.infinite_not_isRegularPrime
statement: formalized
proof: formalized
---

# infinitely-many-irregular

There are infinitely many irregular primes.

## Depends on

- [carlitz-escape](thm-carlitz-escape.md)
- [infinite-of-escape](../from-bernoulli-numerators-to-irregular-primes/lem-infinite-of-escape.md)

## Proof

By [Theorem carlitz-escape](thm-carlitz-escape.md) no finite set contains all irregular primes, so the set is infinite by [Lemma infinite-of-escape](../from-bernoulli-numerators-to-irregular-primes/lem-infinite-of-escape.md).

## Lean

Formalized as [`KummerCriterion.infinite_not_isRegularPrime`](https://riccardobrasca.github.io/KummerCriterion/docs/find/#doc/KummerCriterion.infinite_not_isRegularPrime).

## Sources

- [Kummer's criterion blueprint: subsections/irregular-primes-carlitz.tex, line 321](https://github.com/riccardobrasca/KummerCriterion/blob/624f47eb995c4a6c19b784c1dd73029c6fd10d31/blueprint/src/subsections/irregular-primes-carlitz.tex#L321)
