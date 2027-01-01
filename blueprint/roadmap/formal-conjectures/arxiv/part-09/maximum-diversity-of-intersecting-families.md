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
> below proves it for $n \ge 4 k$ when $n \ge 6000$, leaving the range
> $4 k < n < 6000$ with $n \le 10 k$ open. The full $n > 4 k$ conjecture has since been proved
> (see `PALOMAR-2026-12-24-000012`).
>
> *Reference:* [arxiv/2612.08871](https://arxiv.org/abs/2612.08871)
> **Maximum diversity of intersecting families**

*Quoted from [FormalConjectures/Arxiv/2612.08871/MaximumDiversity.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.08871/MaximumDiversity.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `Arxiv.«2612.08871».diversity_le_choose`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000012&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000012&version=1).

> The conjecture of Frankl and Wang: if $n > 4 k$ and $\mathcal{F}$ is an intersecting family of
> $k$-subsets of $[n]$, then $\gamma(\mathcal{F}) \le C(n - 3, k - 2)$.
>
> Proved unconditionally in a Lean 4 formalization registered as `PALOMAR-2026-12-24-000012`.

```lean
theorem diversity_le_choose (n k : ℕ) (hk : 2 ≤ k) (hn : 4 * k < n)
    (ℱ : Finset (Finset (Fin n))) (hℱ : (ℱ : Set (Finset (Fin n))).Intersecting)
    (hsize : ∀ F ∈ ℱ, F.card = k) :
    diversity ℱ ≤ (n - 3).choose (k - 2)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2612.08871/MaximumDiversity.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.08871/MaximumDiversity.lean#L55).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2612.08871/MaximumDiversity.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.08871/MaximumDiversity.lean)
- [arxiv/2612.08871](https://arxiv.org/abs/2612.08871)
