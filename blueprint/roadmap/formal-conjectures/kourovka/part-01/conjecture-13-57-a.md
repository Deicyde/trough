---
declaration: theorem
origin: cited
lean: Kourovka.«13.57a».kourovka_13_57a
statement: formalized
---

# Conjecture 13.57(a)

> by E. I. Khukhro
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 13.57.
>
> - [MN96] V. D. Mazurov and T. L. Nedorezov, *Finite groups admitting an automorphism of prime
>   order with central fixed points*, Algebra and Logic, 35, no. 6 (1996), 392–397.

*Quoted from [FormalConjectures/Kourovka/13_57a.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/13_57a.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«13.57a».kourovka_13_57a`

Open: stated without proof.

> Let $\varphi$ be an automorphism of prime order $p$ of a finite group $G$ such that
> $C_{G}(\varphi)\leqslant Z(G)$. a) Is $G$ soluble if $p=3$?
>
> Here $C_G(\varphi)$ is the subgroup of the elements of $G$ fixed by $\varphi$, and $Z(G)$ is the
> centre of $G$.
>
> The group $G$ is soluble for $p=2$, and there are examples of unsoluble $G$ for all $p>3$ [MN96].

```lean
theorem kourovka_13_57a :
    ∀ (G : Type) (_ : Group G), Finite G →
      ∀ φ : MulAut G, orderOf φ = 3 →
        (∀ g : G, φ g = g → g ∈ Subgroup.center G) → Group.IsSolvable G
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/13_57a.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/13_57a.lean#L45).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/13_57a.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/13_57a.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
