---
declaration: theorem
origin: cited
lean: Arxiv.«2212.03100».multiplicity_ryser_brualdi_stein
statement: formalized
---

# Splitting matchings and the Ryser–Brualdi–Stein conjecture for multisets

> *Reference:* [arXiv:2212.03100](https://arxiv.org/abs/2212.03100)
>
> **Splitting matchings and the Ryser-Brualdi-Stein conjecture for multisets**
> by *Michael Anastos, David Fabian, Alp Müyesser, Tibor Szabó*
>
> Edge-decompositions of the complete bipartite graph $K_{n,n}$ into $n$ perfect matchings
> $M_1, \dots, M_n$ are the same as Latin squares: $M_c$ is the set of cells carrying the symbol $c$.
> The multiplicity Ryser–Brualdi–Stein conjecture (Conjecture 1.4) says that for every such
> decomposition and all $a_1, \dots, a_n \ge 0$ with $\sum a_i = n - 1$ there is a matching $M$ with
> $|M \cap M_i| = a_i$ for all $i$. Taking $a_i = 1$ for $i < n$ and $a_n = 0$ recovers the
> Ryser–Brualdi–Stein conjecture.

*Quoted from [FormalConjectures/Arxiv/2212.03100/MultiplicityRyserBrualdiStein.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2212.03100/MultiplicityRyserBrualdiStein.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2212.03100».multiplicity_ryser_brualdi_stein`

Open: stated without proof.

> **Conjecture 1.4** (multiplicity Ryser–Brualdi–Stein conjecture). Let $L$ be a Latin square of
> order $n$, so that the symbol classes $M_c = \{(i, j) \mid L(i, j) = c\}$ decompose $K_{n,n}$ into
> $n$ perfect matchings. If `a : Fin n → ℕ` satisfies $\sum_{c} a_c = n - 1$, then there is a matching
> $M$ with $|M \cap M_c| = a_c$ for every $c$.

```lean
theorem multiplicity_ryser_brualdi_stein (n : ℕ) (L : LatinSquare n) (a : Fin n → ℕ)
    (ha : ∑ c, a c = n - 1) :
    ∃ M : Finset (Fin n × Fin n), IsCellMatching M ∧
      ∀ c, (M.filter fun x => L.mat x.1 x.2 = c).card = a c
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2212.03100/MultiplicityRyserBrualdiStein.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2212.03100/MultiplicityRyserBrualdiStein.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2212.03100/MultiplicityRyserBrualdiStein.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2212.03100/MultiplicityRyserBrualdiStein.lean)
- [arXiv:2212.03100](https://arxiv.org/abs/2212.03100)
