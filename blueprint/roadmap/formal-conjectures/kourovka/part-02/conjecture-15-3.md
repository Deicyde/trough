---
declaration: theorem
origin: cited
lean: Kourovka.«15.3».kourovka_15_3
statement: formalized
---

# Conjecture 15.3

> by I. M. Isaacs
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 15.3.

*Quoted from [FormalConjectures/Kourovka/15_3.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/15_3.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«15.3».kourovka_15_3`

Open: stated without proof.

> Let $\alpha$ and $\beta$ be faithful non-linear irreducible characters of a finite group $G$.
> There are non-solvable groups $G$ giving examples when the product $\alpha\beta$ is again an
> irreducible character (for some of such $\alpha,\beta$). One example is $G=SL_{2}(5)$ with two
> irreducible characters of degree 2. In (I. Zisser, Israel J. Math., 84, no. 1–2 (1993),
> 147–151) it is proved that such an example exists in an alternating group ${\mathbb{A}}_{n}$ if
> and only if $n$ is a square exceeding $4$. But do solvable examples exist? Evidence (but no
> proof) that they do not is given in (I. M. Isaacs, J. Algebra, 223, no. 2 (2000), 630–646).
>
> Irreducible characters are the characters of simple objects of `FDRep ℂ G`. A complex character
> is faithful exactly when the representation is injective, and it is non-linear when its degree
> is greater than $1$.

```lean
theorem kourovka_15_3 :
    ∃ (G : Type) (_ : Group G), Finite G ∧ Group.IsSolvable G ∧
      ∃ V W U : FDRep ℂ G, Simple V ∧ Simple W ∧ Simple U ∧
        Function.Injective V.ρ ∧ Function.Injective W.ρ ∧
        1 < Module.finrank ℂ V ∧ 1 < Module.finrank ℂ W ∧
        U.character = V.character * W.character
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/15_3.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/15_3.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/15_3.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/15_3.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
