---
declaration: theorem
origin: cited
lean: SampleCompression.sample_compression_conjecture, SampleCompression.sample_compression_conjecture.variants.vc_dimension_many, SampleCompression.sample_compression_conjecture.variants.side_information, SampleCompression.sample_compression_conjecture.variants.exponential
statement: formalized
---

# The sample compression conjecture

> A sample compression scheme of size $k$ for a concept class maps each finite labelled sample that
> is consistent with the class to at most $k$ of its examples. A reconstruction map then recovers the
> labels of the whole sample from the kept examples. Floyd and Warmuth asked whether every class of
> Vapnik–Chervonenkis (VC) dimension $d$ has a scheme of size $O(d)$.
>
> *References:*
> - [LW86] N. Littlestone, M. K. Warmuth, *Relating Data Compression and Learnability*, unpublished
>   manuscript, 1986.
> - [FW95] S. Floyd, M. K. Warmuth, *Sample Compression, Learnability, and the Vapnik-Chervonenkis
>   Dimension*, Machine Learning 21 (1995), 269–304, https://doi.org/10.1007/BF00993593
> - [Wa03] M. K. Warmuth, *Compressing to VC Dimension Many Points*, COLT 2003, 743–744,
>   https://doi.org/10.1007/978-3-540-45167-9_60,
>   https://mwarmuth.bitbucket.io/pubs/open/P1.pdf
> - [MY16] S. Moran, A. Yehudayoff, *Sample compression schemes for VC classes*, Journal of the ACM 63
>   (2016), Article 21, https://arxiv.org/abs/1503.06960

*Quoted from [FormalConjectures/Paper/SampleCompression.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/SampleCompression.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 3 open and 1 solved. It also has 3 test statements and 1 API statement, counted here but not shown.

## `SampleCompression.sample_compression_conjecture`

Open: stated without proof.

> **The sample compression conjecture** [FW95, §9.1]: does there exist a constant $K$ such that every
> concept class of VC dimension at most $d$ has a sample compression scheme that keeps at most $K d$
> labelled examples and uses no side information? Warmuth [Wa03] offered 600 US dollars for a proof
> or a disproof.

```lean
theorem sample_compression_conjecture :
    ∃ K : ℕ, ∀ (α : Type*) (𝒞 : Set (Set α)) (d : ℕ), HasVCDimAtMost 𝒞 d →
      HasSampleCompression 𝒞 (K * d) 0
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [68 Computer science](../../by-subject/part-03/68-computer-science/README.md). Declared in [FormalConjectures/Paper/SampleCompression.lean, line 132](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/SampleCompression.lean#L132).

## `SampleCompression.sample_compression_conjecture.variants.vc_dimension_many`

Open: stated without proof.

> The sharp form of the conjecture [Wa03]: every concept class of VC dimension at most $d$ has a
> sample compression scheme that keeps at most $d$ labelled examples and uses no side information.

```lean
theorem sample_compression_conjecture.variants.vc_dimension_many :
    ∀ (α : Type*) (𝒞 : Set (Set α)) (d : ℕ), HasVCDimAtMost 𝒞 d →
      HasSampleCompression 𝒞 d 0
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [68 Computer science](../../by-subject/part-03/68-computer-science/README.md). Declared in [FormalConjectures/Paper/SampleCompression.lean, line 142](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/SampleCompression.lean#L142).

## `SampleCompression.sample_compression_conjecture.variants.side_information`

Open: stated without proof.

> The weaker form of the conjecture that allows side information: there is a constant $K$ such that
> every concept class of VC dimension at most $d$ has a sample compression scheme that keeps at most
> $K d$ labelled examples and at most $K d$ bits.

```lean
theorem sample_compression_conjecture.variants.side_information :
    ∃ K : ℕ, ∀ (α : Type*) (𝒞 : Set (Set α)) (d : ℕ), HasVCDimAtMost 𝒞 d →
      HasSampleCompression 𝒞 (K * d) (K * d)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [68 Computer science](../../by-subject/part-03/68-computer-science/README.md). Declared in [FormalConjectures/Paper/SampleCompression.lean, line 153](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/SampleCompression.lean#L153).

## `SampleCompression.sample_compression_conjecture.variants.exponential`

Solved: stated here without proof.

> Moran and Yehudayoff [MY16] proved that every concept class of VC dimension at most $d$ has a sample
> compression scheme of size $2^{O(d)}$, counting both labelled examples and bits.

```lean
theorem sample_compression_conjecture.variants.exponential :
    ∃ K : ℕ, ∀ (α : Type*) (𝒞 : Set (Set α)) (d : ℕ), HasVCDimAtMost 𝒞 d →
      HasSampleCompression 𝒞 (2 ^ (K * d)) (2 ^ (K * d))
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [68 Computer science](../../by-subject/part-03/68-computer-science/README.md). Declared in [FormalConjectures/Paper/SampleCompression.lean, line 163](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/SampleCompression.lean#L163).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/SampleCompression.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/SampleCompression.lean)
- [https://doi.org/10.1007/BF00993593](https://doi.org/10.1007/BF00993593)
