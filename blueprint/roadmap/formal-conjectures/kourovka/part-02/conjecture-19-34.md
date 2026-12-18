---
declaration: theorem
origin: cited
lean: Kourovka.«19.34».kourovka_19_34
statement: formalized
---

# Conjecture 19.34

> by D. Gonçalves, T. Nasybullov
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 19.34.
>
> - [GN19] D. L. Gonçalves and T. Nasybullov, *On groups where the twisted conjugacy class of the
>   unit element is a subgroup*, Comm. Algebra, 47, no. 3 (2019), 930–944,
>   [arXiv:1705.06842](https://arxiv.org/abs/1705.06842).

*Quoted from [FormalConjectures/Kourovka/19_34.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/19_34.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«19.34».kourovka_19_34`

Open: stated without proof.

> Let $G$ be a finitely generated group such that for every element $g\in G$ the set of commutators
> $\{[x,g]\mid x\in G\}$ is a subgroup of $G$. Is it true that $G$ is residually nilpotent?
>
> A group is residually nilpotent if the intersection of the terms $\gamma_n(G)$, $n = 1, 2, \ldots$,
> of its lower central series is trivial.
>
> The statement uses the commutator $x g x^{-1} g^{-1}$. With the other convention
> $[x,g] = x^{-1} g^{-1} x g$ the set for $g$ is the set of the statement for $g^{-1}$, so the
> hypothesis is the same.
>
> The answer is affirmative if $G$ is finite.

```lean
theorem kourovka_19_34 :
    ∀ (G : Type) (_ : Group G), Group.FG G →
      (∀ g : G, ∃ H : Subgroup G, (H : Set G) = Set.range fun x : G ↦ ⁅x, g⁆) →
      ⨅ n : ℕ, (⊤ : Subgroup G).lowerCentralSeries n = ⊥
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/19_34.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/19_34.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/19_34.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/19_34.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
