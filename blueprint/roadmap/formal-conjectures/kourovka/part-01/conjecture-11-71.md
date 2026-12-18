---
declaration: theorem
origin: cited
lean: Kourovka.«11.71».kourovka_11_71
statement: formalized
---

# Conjecture 11.71

> by P. M. Neumann, C. E. Praeger
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 11.71.
>
> - [FPS24] M. Fusari, A. Previtali and P. Spiga, *Cliques in derangement graphs for innately
>   transitive groups*, J. Group Theory, 27, no. 5 (2024), 929–965,
>   [arXiv:2311.05575](https://arxiv.org/abs/2311.05575).
> - [CGS26] M. Cazzola, L. Gogniat and P. Spiga, *Kronecker classes and cliques in derangement
>   graphs*, J. Aust. Math. Soc., 121 (2026), 307–335,
>   [arXiv:2502.01287](https://arxiv.org/abs/2502.01287).
> - [FHS26] M. Fusari, S. Harper and P. Spiga, *Kronecker classes, normal coverings and chief
>   factors of groups*, Bull. Aust. Math. Soc., 113, no. 1 (2026), 108–115,
>   [arXiv:2410.02569](https://arxiv.org/abs/2410.02569).

*Quoted from [FormalConjectures/Kourovka/11_71.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/11_71.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«11.71».kourovka_11_71`

Open: stated without proof.

> Let $A$ be a finite group with a normal subgroup $H$. A subgroup $U$ of $H$ is called an
> $A$-covering subgroup of $H$ if $\bigcup_{a\in A}U^{a}=H$. Is there a function
> $f\colon{\mathbb{N}}\rightarrow{\mathbb{N}}$ such that whenever $U\lt H\lt A$, where $A$ is a finite
> group, $H$ is a normal subgroup of $A$ of index $n$, and $U$ is an $A$-covering subgroup of $H$,
> the index $|H:U|\leqslant f(n)$?
>
> The subgroup $H$ is normal in $A$ and contains $U$, so it contains every conjugate of $U$ by an
> element of $A$. The covering condition therefore says that every element of $H$ has a conjugate
> by an element of $A$ that lies in $U$.
>
> The answer is "yes" if $U$ is a maximal subgroup of $H$, as the authors of the problem have
> shown. The conjecture is proved in the case where $H$ acts innately transitively on the coset
> space $[H:U]$ [FPS24]; for $n=3$ with $|H:U|\leqslant 10$ [CGS26]; and if $H=UL$ where $L$ is a
> minimal $A$-invariant subgroup of $H$ [FHS26].

```lean
theorem kourovka_11_71 :
    ∃ f : ℕ → ℕ, ∀ (A : Type) (_ : Group A), Finite A →
      ∀ H U : Subgroup A, H.Normal → U < H → H < ⊤ →
        (∀ h ∈ H, ∃ a : A, a * h * a⁻¹ ∈ U) →
        U.relIndex H ≤ f H.index
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/11_71.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/11_71.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/11_71.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/11_71.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
