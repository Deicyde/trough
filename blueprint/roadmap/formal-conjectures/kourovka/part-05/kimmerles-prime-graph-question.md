---
declaration: theorem
origin: cited
lean: Kourovka.«20.6».kimmerle_prime_graph_question
statement: formalized
---

# Kimmerle's prime graph question

> [The Kourovka Notebook](https://arxiv.org/abs/1401.0300), Problem 20.6.
>
> Let $G$ be a finite group and let $V(\mathbb{Z} G)$ be the group of normalized units of the
> integral group ring. The prime graph question asks whether $G$ and $V(\mathbb{Z} G)$ have the same
> Gruenberg--Kegel graph: distinct primes $p$ and $q$ are adjacent when the group has an element of
> order $pq$.
>
> The inclusion of the prime graph of $G$ into the prime graph of $V(\mathbb{Z} G)$ is elementary.
> The two graphs have the same vertices: by Cohn and Livingstone (1965), the order of a torsion
> unit of $\mathbb{Z} G$ divides the exponent of $G$, so by Cauchy's theorem the primes occurring as
> orders of torsion units are exactly those occurring as orders of elements of $G$. Thus only the
> edges remain to be compared.
> The reverse inclusion is open. The question is Kourovka Notebook Problem 20.6. It reduces to
> almost simple groups. After the first Zassenhaus conjecture was disproved, it remains a central
> question on torsion units of integral group rings.
>
> *References:*
> - [Kim06] W. Kimmerle, *On the prime graph of the unit group of integral group rings of finite
>   groups*, Contemp. Math. **420** (2006), 215–228.
> - [KM] [Kourovka Notebook, Problem 20.6](https://arxiv.org/abs/1401.0300).
> - [KK17] W. Kimmerle and A. Konovalov, *On the Gruenberg--Kegel graph of integral group rings of
>   finite groups*, Internat. J. Algebra Comput. **27** (2017), 619–631.
> - [EM18] F. Eisele and L. Margolis, *A counterexample to the first Zassenhaus conjecture*,
>   Adv. Math. **339** (2018), 599–641.
>
> *AMS classification:* 16S34, 20C05.

*Quoted from [FormalConjectures/Kourovka/20_6.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_6.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements and 2 API statements, counted here but not shown.

## `Kourovka.«20.6».kimmerle_prime_graph_question`

Open: stated without proof.

> Kimmerle's prime graph question. Does every finite group have the same Gruenberg--Kegel graph as
> the group of normalized units of its integral group ring?

```lean
theorem kimmerle_prime_graph_question :
    ∀ (G : Type) [Group G] [Fintype G] (p q : ℕ),
      primeGraphAdj (NormalizedUnits G) p q ↔ primeGraphAdj G p q
```

Category `research open`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/20_6.lean, line 193](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_6.lean#L193).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/20_6.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/20_6.lean)
- [Kourovka Notebook, Problem 20.6](https://arxiv.org/abs/1401.0300)
