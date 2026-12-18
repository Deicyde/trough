---
declaration: theorem
origin: cited
lean: Kourovka.«14.65».kourovka_14_65
statement: formalized
---

# Conjecture 14.65

> by A. Moretó
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 14.65.
>
> - [CD96] C. Casolo and S. Dolfi, *Conjugacy class lengths of metanilpotent groups*, Rend. Sem.
>   Mat. Univ. Padova, 96 (1996), 121–130.
> - [Mo05] A. Moretó, Int. Math. Res. Not., 2005, no. 54, 3375–3383.
> - [CD07] C. Casolo and S. Dolfi, *Prime divisors of irreducible character degrees and of
>   conjugacy class sizes in finite groups*, J. Group Theory, 10, no. 5 (2007), 571–583.

*Quoted from [FormalConjectures/Kourovka/14_65.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/14_65.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«14.65».kourovka_14_65`

Open: stated without proof.

> (Well-known problem). For a finite group $G$ let $\rho(G)$ denote the set of prime numbers
> dividing the order of some conjugacy class, and $\sigma(G)$ the maximum number of primes dividing
> the order of some conjugacy class. Is it true that $|\rho(G)|\leqslant 3\sigma(G)$?
>
> The order of a conjugacy class is its number of elements. The statement asks for an element $x$
> whose conjugacy class has at least $|\rho(G)|/3$ prime divisors of its order. This is the
> inequality for $\sigma(G)$, because $\sigma(G)$ is the largest of these numbers of prime
> divisors.
>
> A possible linear bound for $|\rho(G)|$ in terms of $\sigma(G)$ cannot be better than
> $3\sigma(G)$, since there is a family of groups $\{G_{n}\}$ such that
> $\lim_{n\to\infty}|\rho(G_{n})|/\sigma(G_{n})=3$ [CD96]. A quadratic bound was obtained in
> [Mo05], and a linear bound in [CD07].

```lean
theorem kourovka_14_65 :
    ∀ (G : Type) (_ : Group G), Finite G →
      ∃ x : G,
        {p : ℕ | p.Prime ∧ ∃ y : G, p ∣ (ConjClasses.mk y).carrier.ncard}.ncard ≤
          3 * (ConjClasses.mk x).carrier.ncard.primeFactors.card
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/14_65.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/14_65.lean#L54).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/14_65.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/14_65.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
