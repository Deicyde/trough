---
declaration: theorem
origin: cited
lean: Arxiv.«2608.27697».infinite_sporadic_no_triangular_pair
statement: formalized
---

# Diophantine pairs of triangular numbers

> A $D(n)$ pair of triangular numbers is a pair of positive triangular numbers $T_a$ and $T_b$, with
> $T_k = k \cdot (k + 1) / 2$, such that $T_a \cdot T_b + n$ is a perfect square. Following §3 of the
> paper, $n$ is an arbitrary integer and the two entries may be equal: for $n = 7$, $a = b = 2$ gives
> $T_2 \cdot T_2 + 7 = 16$.
>
> The paper shows that no $D(n)$ triangular pair exists when $n \equiv 2$ or $5 \pmod{9}$, since the
> residues of $T_a \cdot T_b + n$ modulo $9$ are then never squares. A search over $1 \le a \le 10^5$
> finds no such pair for the sporadic values $n = 12, 17, 42$, which are not explained by a congruence
> obstruction. The authors conjecture that infinitely many such values of $n$ exist.
>
> *Reference:* [arxiv/2608.27697](https://arxiv.org/abs/2608.27697)
> **Diophantine m-tuples of Triangular Numbers**
> by *Sounak Bagchi and Christian Zhou-Zheng*

*Quoted from [FormalConjectures/Arxiv/2608.27697/DiophantineTriangularNumbers.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2608.27697/DiophantineTriangularNumbers.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2608.27697».infinite_sporadic_no_triangular_pair`

Open: stated without proof.

> **Sporadic values (Conjecture 12).** There are infinitely many integers
> $n \not\equiv 2, 5 \pmod{9}$ for which no $D(n)$ pair of triangular numbers exists.

```lean
theorem infinite_sporadic_no_triangular_pair :
    {n : ℤ | n % 9 ≠ 2 ∧ n % 9 ≠ 5 ∧ ¬ HasTriangularPair n}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2608.27697/DiophantineTriangularNumbers.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2608.27697/DiophantineTriangularNumbers.lean#L55).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2608.27697/DiophantineTriangularNumbers.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2608.27697/DiophantineTriangularNumbers.lean)
- [arxiv/2608.27697](https://arxiv.org/abs/2608.27697)
