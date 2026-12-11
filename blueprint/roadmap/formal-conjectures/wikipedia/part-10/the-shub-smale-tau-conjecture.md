---
declaration: theorem
origin: cited
lean: ShubSmaleTauConjecture.shub_smale_tau_conjecture
statement: formalized
---

# The Shub–Smale $\tau$-conjecture

> Proposed by Shub and Smale [SS95] and listed as the 4th problem in Smale's problems for the
> twenty-first century [Sm98], the $\tau$-conjecture concerns a nonzero polynomial
> $f \in \mathbb{Z}[X]$ and its division-free straight-line program complexity $\tau(f)$: the
> smallest number of ring operations ($+$, $-$, $\times$) needed to construct $f$ starting from
> $1$ and $X$. Shub and Smale conjectured the existence of an absolute constant $c \in \mathbb{N}$
> such that every nonzero $f \in \mathbb{Z}[X]$ has at most $(1 + \tau(f))^c$ distinct integer
> roots. A proof would imply $\mathrm{P}_{\mathbb{C}} \neq \mathrm{NP}_{\mathbb{C}}$ in the
> Blum–Shub–Smale model [SS95, Bu00].
>
> *References:*
> - [Wikipedia: Smale's problems](https://en.wikipedia.org/wiki/Smale%27s_problems)
> - [SS95] M. Shub and S. Smale, *On the intractability of Hilbert's Nullstellensatz and an
>   algebraic version of "NP $\neq$ P?"*, Duke Math. J. **81** (1995), no. 1, 47–54.
> - [Sm98] S. Smale, *Mathematical problems for the next century*, Math. Intelligencer **20**
>   (1998), no. 2, 7–15.
> - [Bu00] P. Bürgisser, *Completeness and Reduction in Algebraic Complexity Theory*, Algorithms
>   and Computation in Mathematics **7**, Springer, 2000, p. 141.

*Quoted from [FormalConjectures/Wikipedia/ShubSmaleTauConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/ShubSmaleTauConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 3 test statements and 7 API statements, counted here but not shown.

## `ShubSmaleTauConjecture.shub_smale_tau_conjecture`

Open: stated without proof.

> **Shub–Smale $\tau$-conjecture** [SS95, Bu00]: there exists a universal constant
> $c \in \mathbb{N}$ such that every nonzero polynomial $f \in \mathbb{Z}[X]$ has at most
> $(1 + \tau(f))^c$ distinct integer roots. Following [SS95] and [Bu00, p. 141], we count distinct
> integer roots (since $(X - 1)^{2^k}$ has root multiplicity $2^k$ with $\tau \le k + 1$) and write
> $(1 + \tau(f))^c$ rather than Wikipedia's shorthand $\tau(f)^c$ so that $\tau(X) = 0$ is
> included.

```lean
theorem shub_smale_tau_conjecture :
    ∃ c : ℕ, ∀ f : Polynomial ℤ, f ≠ 0 →
      f.roots.toFinset.card ≤ (1 + tauComplexity f) ^ c
```

Category `research open`; AMS [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/ShubSmaleTauConjecture.lean, line 221](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/ShubSmaleTauConjecture.lean#L221).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/ShubSmaleTauConjecture.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/ShubSmaleTauConjecture.lean)
- [Wikipedia: Smale's problems](https://en.wikipedia.org/wiki/Smale%27s_problems)
