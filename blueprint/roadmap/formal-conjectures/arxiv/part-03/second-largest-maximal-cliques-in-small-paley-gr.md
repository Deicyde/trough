---
declaration: theorem
origin: cited
lean: Arxiv.«2410.04024».no_maximal_clique_between
statement: formalized
---

# Second largest maximal cliques in small Paley graphs of square order

> The Paley graph $P(q^2)$ of square order has the elements of the field with $q^2$ elements as
> vertices, two of them adjacent when their difference is a nonzero square. The subfield of order $q$
> is a maximum clique. For $q \equiv \varepsilon \pmod{4}$ with $\varepsilon \in \{1, 3\}$, Baker et
> al. (1996) construct maximal cliques of size $(q + \varepsilon) / 2$ and conjecture that no maximal
> clique has a size strictly between $(q + \varepsilon) / 2$ and $q$. Chen, Goryainov and Hu describe
> the exceptional second largest maximal cliques that occur for $q \in \{9, 11, 13, 17, 19, 23\}$.
>
> *Reference:* [arxiv/2410.04024](https://arxiv.org/abs/2410.04024)
> **Second largest maximal cliques in small Paley graphs of square order**
> by *Huye Chen, Sergey Goryainov, Cong Hu*

*Quoted from [FormalConjectures/Arxiv/2410.04024/PaleyMaximalCliques.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2410.04024/PaleyMaximalCliques.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2410.04024».no_maximal_clique_between`

Open: stated without proof.

> Conjecture of Baker et al.: if $F$ has $q^2$ elements for an odd prime power $q$, then no
> maximal clique of the Paley graph of $F$ has a size strictly between $(q + \varepsilon) / 2$ and
> $q$, where $\varepsilon = q \bmod 4$.

```lean
theorem no_maximal_clique_between {F : Type*} [Field F] [Fintype F] (q : ℕ) (hq : IsPrimePow q)
    (hodd : Odd q) (hcard : Fintype.card F = q ^ 2) (S : Finset F)
    (hS : IsPaleyClique (S : Set F))
    (hmax : ∀ T : Finset F, IsPaleyClique (T : Set F) → S ⊆ T → T = S) :
    ¬ ((q + q % 4) / 2 < S.card ∧ S.card < q)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2410.04024/PaleyMaximalCliques.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2410.04024/PaleyMaximalCliques.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2410.04024/PaleyMaximalCliques.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2410.04024/PaleyMaximalCliques.lean)
- [arxiv/2410.04024](https://arxiv.org/abs/2410.04024)
