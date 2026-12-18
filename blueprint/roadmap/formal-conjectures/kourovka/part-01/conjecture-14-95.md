---
declaration: theorem
origin: cited
lean: Kourovka.«14.95».kourovka_14_95
statement: formalized
---

# Conjecture 14.95

> by A. Jaikin-Zapirain
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 14.95.
>
> - [LNW69] C. R. Leedham-Green, P. M. Neumann and J. Wiegold, *The breadth and the class of a
>   finite $p$-group*, J. London Math. Soc. (2), 1 (1969), 409–420.
> - [FNP81] W. Felsch, J. Neubüser and W. Plesken, *Space groups and groups of prime-power order.
>   IV. Counterexamples to the class-breadth conjecture*, J. London Math. Soc. (2), 24 (1981),
>   113–122.

*Quoted from [FormalConjectures/Kourovka/14_95.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/14_95.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«14.95».kourovka_14_95`

Open: stated without proof.

> (C. R. Leedham-Green, P. M. Neumann, J. Wiegold). For a finite $p$-group $P$, denote by $c=c(P)$
> its nilpotency class and by $b=b(P)$ its breadth, that is, $p^{b}$ is the maximum size of a
> conjugacy class in $P$. Class-Breadth Problem: Is it true that $c\leqslant b+1$ if $p\neq 2$?
>
> The statement quantifies over all $b$ such that every conjugacy class of $P$ has size at most
> $p^b$. The breadth of $P$ is the smallest such $b$, so this is equivalent to the inequality for
> the breadth. A finite $p$-group is nilpotent, so the junk value $0$ that
> `Group.nilpotencyClass` takes on groups that are not nilpotent does not occur.
>
> So far, the best known bound is $c\lt \frac{p}{p-1}b+1$ [LNW69]. For $p=2$ for every
> $n\in{\mathbb{N}}$ there exists a $2$-group $T_{n}$ such that $c(T_{n})\geqslant b(T_{n})+n$
> [FNP81].

```lean
theorem kourovka_14_95 :
    ∀ (P : Type) (_ : Group P), Finite P →
      ∀ p : ℕ, p.Prime → p ≠ 2 → IsPGroup p P →
        ∀ b : ℕ, (∀ x : P, (ConjClasses.mk x).carrier.ncard ≤ p ^ b) →
          Group.nilpotencyClass P ≤ b + 1
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/14_95.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/14_95.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/14_95.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/14_95.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
