---
declaration: theorem
origin: cited
lean: Arxiv.«2408.13346».oddCount_three_ge_distinctCount_three
statement: formalized
---

# Partitions and elementary symmetric polynomials

> For a partition $\lambda$, $\mathrm{pre}_j(\lambda)$ is the multiset of monomials of the
> elementary symmetric polynomial $e_j$ evaluated at the parts of $\lambda$. It is the multiset
> of products of $j$ parts of $\lambda$ taken from distinct positions. The paper conjectures that
> $o_3(n) \ge d_3(n)$ for $n \ge 21$ (Conjecture 1 (ii)), where $o_j(n)$ and $d_j(n)$ count the
> elements of $\mathrm{pre}_j(\mathcal P(n))$ with only odd parts and with distinct parts. This is the
> open conjecture formalized below.
>
> The other conjectures of the paper are resolved. Injectivity of $\mathrm{pre}_2$ on the partitions
> of $n$ (Conjecture 2) was proved for positive $n$ by Li
> ([Theorem 1.2](https://arxiv.org/abs/2508.00971)); for $n = 0$ there is only the empty partition.
> It settles the degree-two inequality $o_2(n) \ge d_2(n)$ (Conjecture 1 (i)) by the implication
> that follows Conjecture 1. Injectivity of $\mathrm{pre}_j$ on partitions of length greater than $j$
> for $j \ge 3$ (Conjecture 3) is false: Theorem 1.2 and Remark 4.11 of
> [Counterexamples regarding elementary symmetric partitions](https://arxiv.org/abs/2606.00420) give
> a collision at $j = 3$, $n = 234$, between the partitions $(90, 50, 45, 25, 12, 12)$ and
> $(75, 75, 36, 20, 18, 10)$.
>
> *Reference:* [Partitions and elementary symmetric polynomials - an experimental approach](https://arxiv.org/abs/2408.13346)
>
> **Partitions and elementary symmetric polynomials - an experimental approach**
> by *Cristina Ballantine, George Beck, Mircea Merca*

*Quoted from [FormalConjectures/Arxiv/2408.13346/PartitionsElementarySymmetric.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2408.13346/PartitionsElementarySymmetric.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2408.13346».oddCount_three_ge_distinctCount_three`

Open: stated without proof.

> **Conjecture 1 (ii).** $o_3(n) \ge d_3(n)$ for $n \ge 21$.

```lean
theorem oddCount_three_ge_distinctCount_three (n : ℕ) (hn : 21 ≤ n) :
    distinctCount 3 n ≤ oddCount 3 n
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2408.13346/PartitionsElementarySymmetric.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2408.13346/PartitionsElementarySymmetric.lean#L65).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2408.13346/PartitionsElementarySymmetric.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2408.13346/PartitionsElementarySymmetric.lean)
- [Partitions and elementary symmetric polynomials - an experimental approach](https://arxiv.org/abs/2408.13346)
