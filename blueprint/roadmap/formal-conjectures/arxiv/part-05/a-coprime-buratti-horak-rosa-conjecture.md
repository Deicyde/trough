---
declaration: theorem
origin: cited
lean: Arxiv.«2412.05750».buratti_horak_rosa, Arxiv.«2412.05750».coprime_buratti_horak_rosa
statement: formalized
---

# A Coprime Buratti–Horak–Rosa Conjecture

> Label the vertices of the complete graph $K_v$ by $0, 1, \dots, v - 1$ and define the length of an
> edge $\{x, y\}$ to be $\min(|y - x|, v - |y - x|)$. A multiset $L$ of size $v - 1$ is *realizable*
> if some Hamiltonian path of $K_v$ has exactly the multiset $L$ as its edge lengths. The
> Buratti–Horak–Rosa conjecture says that a multiset $L$ of size $v - 1$ with support in
> $\{1, \dots, \lfloor v / 2\rfloor\}$ is realizable if and only if, for every divisor $d$ of $v$, at
> most $v - d$ elements of $L$ are multiples of $d$; for prime $v$ this is Buratti's conjecture.
> Ağırseven and Ollis propose the specialization in which every element of $L$ is coprime to $v$.
>
> *Reference:* [arxiv/2412.05750](https://arxiv.org/abs/2412.05750)
> **A Coprime Buratti-Horak-Rosa Conjecture and Grid-Based Linear Realizations**
> by *Onur Ağırseven, M. A. Ollis*

*Quoted from [FormalConjectures/Arxiv/2412.05750/CoprimeBurattiHorakRosa.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2412.05750/CoprimeBurattiHorakRosa.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2412.05750».buratti_horak_rosa`

Open: stated without proof.

> The Buratti–Horak–Rosa conjecture (open direction): if $L$ has size $v - 1$, support in
> $\{1, \dots, \lfloor v / 2\rfloor\}$, and for every divisor $d$ of $v$ at most $v - d$ elements of
> $L$ are multiples of $d$, then $L$ is realizable. The converse is known. For prime $v$ this is
> Buratti's conjecture.

```lean
theorem buratti_horak_rosa (v : ℕ) (hv : 0 < v) (L : Multiset ℕ) (hL : Multiset.card L = v - 1)
    (hsupp : ∀ x ∈ L, 1 ≤ x ∧ x ≤ v / 2)
    (hdiv : ∀ d, d ∣ v → Multiset.card (L.filter (d ∣ ·)) ≤ v - d) :
    Realizable v L
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2412.05750/CoprimeBurattiHorakRosa.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2412.05750/CoprimeBurattiHorakRosa.lean#L56).

## `Arxiv.«2412.05750».coprime_buratti_horak_rosa`

Open: stated without proof.

> The Coprime Buratti–Horak–Rosa conjecture of Ağırseven and Ollis: if $L$ has size $v - 1$,
> support in $\{1, \dots, \lfloor v / 2\rfloor\}$, and every element of $L$ is coprime to $v$, then
> $L$ is realizable.

```lean
theorem coprime_buratti_horak_rosa (v : ℕ) (hv : 0 < v) (L : Multiset ℕ)
    (hL : Multiset.card L = v - 1) (hsupp : ∀ x ∈ L, 1 ≤ x ∧ x ≤ v / 2)
    (hcop : ∀ x ∈ L, Nat.Coprime v x) :
    Realizable v L
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2412.05750/CoprimeBurattiHorakRosa.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2412.05750/CoprimeBurattiHorakRosa.lean#L66).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2412.05750/CoprimeBurattiHorakRosa.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2412.05750/CoprimeBurattiHorakRosa.lean)
- [arxiv/2412.05750](https://arxiv.org/abs/2412.05750)
