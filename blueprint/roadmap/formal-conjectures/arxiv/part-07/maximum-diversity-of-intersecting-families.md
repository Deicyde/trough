---
declaration: theorem
origin: cited
lean: Arxiv.«2612.08871».diversity_le_choose
statement: formalized
---

# Maximum diversity of intersecting families

> The *diversity* of a family $\mathcal{F}$ is
> $\gamma(\mathcal{F}) = |\mathcal{F}| - \Delta(\mathcal{F})$, where $\Delta(\mathcal{F})$ is the
> largest number of members of $\mathcal{F}$ that contain a common point. Frankl and Wang conjectured
> that every intersecting family $\mathcal{F}$ of $k$-subsets of $[n]$ with $n > 4 k$ satisfies
> $\gamma(\mathcal{F}) \le C(n - 3, k - 2)$. Frankl and Wang proved this for $n > 10 k$, and the paper
> below proves it for $n \ge 4 k$ when $n \ge 6000$, so the conjecture remains open for
> $4 k < n < 6000$ with $n \le 10 k$.
>
> *Reference:* [arxiv/2612.08871](https://arxiv.org/abs/2612.08871)
> **Maximum diversity of intersecting families**

*Quoted from [FormalConjectures/Arxiv/2612.08871/MaximumDiversity.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2612.08871/MaximumDiversity.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2612.08871».diversity_le_choose`

Open: stated without proof.

> The conjecture of Frankl and Wang: if $n > 4 k$ and $\mathcal{F}$ is an intersecting family of
> $k$-subsets of $[n]$, then $\gamma(\mathcal{F}) \le C(n - 3, k - 2)$.

```lean
theorem diversity_le_choose (n k : ℕ) (hk : 2 ≤ k) (hn : 4 * k < n)
    (ℱ : Finset (Finset (Fin n))) (hℱ : (ℱ : Set (Finset (Fin n))).Intersecting)
    (hsize : ∀ F ∈ ℱ, F.card = k) :
    diversity ℱ ≤ (n - 3).choose (k - 2)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2612.08871/MaximumDiversity.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2612.08871/MaximumDiversity.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2612.08871/MaximumDiversity.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2612.08871/MaximumDiversity.lean)
- [arxiv/2612.08871](https://arxiv.org/abs/2612.08871)
