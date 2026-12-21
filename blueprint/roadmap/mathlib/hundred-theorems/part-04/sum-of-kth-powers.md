# Sum of kth powers

Mathlib records this with 2 declarations.

`sum_range_pow`: **Faulhaber's theorem** relating the **sum of p-th powers** to the Bernoulli numbers:
$$\sum_{k=0}^{n-1} k^p = \sum_{i=0}^p B_i\binom{p+1}{i}\frac{n^{p+1-i}}{p+1}.$$
See [https://proofwiki.org/wiki/Faulhaber%27s\_Formula](https://proofwiki.org/wiki/Faulhaber%27s_Formula) and [Orosi 2018][orosi2018faulhaber] for
the proof provided here.

```lean
sum_range_pow (n p : ℕ) :
  ∑ k ∈ Finset.range n, ↑k ^ p =
    ∑ i ∈ Finset.range (p + 1), bernoulli i * ↑((p + 1).choose i) * ↑n ^ (p + 1 - i) / (↑p + 1)
```

`sum_Ico_pow`: Alternate form of **Faulhaber's theorem**, relating the sum of p-th powers to the Bernoulli
numbers:
$$\sum_{k=1}^{n} k^p = \sum_{i=0}^p (-1)^iB_i\binom{p+1}{i}\frac{n^{p+1-i}}{p+1}.$$
Deduced from `sum_range_pow`.

```lean
sum_Ico_pow (n p : ℕ) :
  ∑ k ∈ Finset.Ico 1 (n + 1), ↑k ^ p =
    ∑ i ∈ Finset.range (p + 1), bernoulli' i * ↑((p + 1).choose i) * ↑n ^ (p + 1 - i) / (↑p + 1)
```

## Depends on

- [Bernoulli numbers](../../overview/general-algebra/number-theory/bernoulli-numbers.md)

## Proof depends on

- [Associative algebra over a commutative ring](../../overview/general-algebra/algebras-over-a-ring/associative-algebra-over-a-commutative-ring.md)
- [Characteristic p](../../overview/general-algebra/field-theory/characteristic-p.md)
- [Characteristic zero](../../overview/general-algebra/field-theory/characteristic-zero.md)
- [Euclidean domain](../../overview/general-algebra/divisibility-in-integral-domains/euclidean-domain.md)
- [Field $\Q$ of rational numbers](../../undergraduate/ring-theory/field-theory/field-q-of-rational-numbers.md)
- [Linear map](../../overview/linear-algebra/fundamentals/linear-map.md)
- [Metric space](../../overview/topology/metric-spaces/metric-space.md)
- [Ordered ring](../../overview/general-algebra/rings/ordered-ring.md)
- [The Binomial Theorem](../part-02/the-binomial-theorem.md)

## Sources

- [Mathlib documentation: `sum_range_pow`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/Bernoulli.html#sum_range_pow)
- [Source of `sum_range_pow` in Mathlib/NumberTheory/Bernoulli.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/NumberTheory/Bernoulli.lean#L321)
- [Mathlib documentation: `sum_Ico_pow`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/Bernoulli.html#sum_Ico_pow)
- [Source of `sum_Ico_pow` in Mathlib/NumberTheory/Bernoulli.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/NumberTheory/Bernoulli.lean#L386)
- [Freek Wiedijk's 100 theorems, no. 77](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/100.yaml#L389)
