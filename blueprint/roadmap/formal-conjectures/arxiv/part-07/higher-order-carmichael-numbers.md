---
declaration: theorem
origin: cited
lean: Arxiv.«math.9812089».infinite_carmichaelOfOrder, Arxiv.«math.9812089».infinite_carmichaelOfOrder_two, Arxiv.«math.9812089».infinite_rigidCarmichaelOfOrder_two
statement: formalized
---

# Higher-order Carmichael numbers

> Howe defines a *Carmichael number of order $m$* to be a positive composite integer $n$ such
> that $x \mapsto x^n$ defines an endomorphism of every $\mathbb{Z}/n\mathbb{Z}$-algebra that can
> be generated as a $\mathbb{Z}/n\mathbb{Z}$-module by $m$ elements. The Carmichael numbers of
> order $1$ are the usual Carmichael numbers. Howe's Theorem 1 generalises Korselt's criterion:
> a composite $n$ is a Carmichael number of order $m$ if and only if $n$ is squarefree and, for
> every prime $p \mid n$ and every $1 \le r \le m$, there is an $i \ge 0$ with
> $n \equiv p^i \pmod{p^r - 1}$. We take this criterion as the definition.
>
> Howe calls a squarefree composite $n$ a *rigid* Carmichael number of order $m$ if
> $n \equiv 1 \pmod{p^r - 1}$ for every prime $p \mid n$ and every $1 \le r \le m$. In §6 he
> proves that a positive composite $n$ is rigid if and only if $x \mapsto x^n$ is the identity on
> every finite étale $\mathbb{Z}/n\mathbb{Z}$-algebra that can be generated as a module by $m$
> elements.
>
> For $m = 2$ the criterion reads: $n$ is squarefree and composite, and $n \equiv 1$ or
> $n \equiv p \pmod{p^2 - 1}$ for every prime $p \mid n$. The congruences alone do not suffice:
> $9$ satisfies them for its only prime divisor $3$ but is not squarefree, and every prime
> satisfies them. The smallest Carmichael number of order $2$ is
> $443372888629441 = 17 \cdot 31 \cdot 41 \cdot 43 \cdot 89 \cdot 97 \cdot 167 \cdot 331$, which
> is rigid; the list of those below $10^{30}$ is complete (A175531).
>
> *References:*
> - [arxiv/math.9812089](https://arxiv.org/abs/math/9812089)
>   **Higher-order Carmichael numbers** by *Everett W. Howe* (preprint, 1998)
> - [Howe00] E. W. Howe, "Higher-order Carmichael numbers,"
>   [*Math. Comp.* **69** (2000), 1711–1719](https://doi.org/10.1090/S0025-5718-00-01225-4).
>   The published version; theorem and section numbers and quotations in this file refer to it.
> - [A175531](https://oeis.org/A175531)

*Quoted from [FormalConjectures/Arxiv/math.9812089/HigherOrderCarmichael.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/math.9812089/HigherOrderCarmichael.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 open. It also has 2 test statements and 3 API statements, counted here but not shown.

## `Arxiv.«math.9812089».infinite_carmichaelOfOrder`

Open: stated without proof.

> "Theorem 1 allows us to formulate a heuristic argument (based on an argument of Erdős for the
> usual Carmichael numbers, and similar to an argument of Pomerance for the Baillie-PSW
> pseudoprimes) that indicates that for every $m$ there should be infinitely many Carmichael
> numbers of order $m$." - [Howe00], §1, with citation markers removed
>
> "We would like to replace the heuristic arguments of this paper with actual proofs, but that
> seems to be difficult; we have been unable to adapt the argument of Alford, Granville, and
> Pomerance for the infinitude of the usual Carmichael numbers to the case of higher-order
> Carmichael numbers." - [Howe00], §1, p. 1712, with the citation marker removed
>
> The Carmichael numbers of order $1$ are the usual Carmichael numbers, whose infinitude is the
> theorem of Alford, Granville and Pomerance (1994); hence $m \ge 2$ here. Their proof takes primes
> $p = dk + 1$ with $d \mid L$ and one common cofactor $k$, so that $p - 1 \mid kL$, rather than
> $p = d + 1$ with $d \mid L$; it constrains only the one shift $p - 1$. For $m \ge 2$ the
> shifts $p^r - 1$ with $r \ge 2$ must be controlled as well, which is where Howe could not adapt
> their argument.

```lean
theorem infinite_carmichaelOfOrder (m : ℕ) (hm : 2 ≤ m) :
    {n | IsCarmichaelOfOrder m n}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/math.9812089/HigherOrderCarmichael.lean, line 154](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/math.9812089/HigherOrderCarmichael.lean#L154).

## `Arxiv.«math.9812089».infinite_carmichaelOfOrder_two`

Open: stated without proof.

> The case $m = 2$ of `infinite_carmichaelOfOrder`: there are infinitely many Carmichael numbers
> of order $2$ (the terms of A175531). See [Howe00], §1.

```lean
theorem infinite_carmichaelOfOrder_two : {n | IsCarmichaelOfOrder 2 n}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/math.9812089/HigherOrderCarmichael.lean, line 163](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/math.9812089/HigherOrderCarmichael.lean#L163).

## `Arxiv.«math.9812089».infinite_rigidCarmichaelOfOrder_two`

Open: stated without proof.

> There are infinitely many rigid Carmichael numbers of order $2$. Howe's heuristic produces rigid
> numbers ([Howe00], §1), and this statement implies `infinite_carmichaelOfOrder_two`.

```lean
theorem infinite_rigidCarmichaelOfOrder_two :
    {n | IsRigidCarmichaelOfOrder 2 n}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/math.9812089/HigherOrderCarmichael.lean, line 171](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/math.9812089/HigherOrderCarmichael.lean#L171).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/math.9812089/HigherOrderCarmichael.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/math.9812089/HigherOrderCarmichael.lean)
- [arxiv/math.9812089](https://arxiv.org/abs/math/9812089)
