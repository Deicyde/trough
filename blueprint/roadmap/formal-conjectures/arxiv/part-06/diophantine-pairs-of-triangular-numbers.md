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

*Quoted from [FormalConjectures/Arxiv/2608.27697/DiophantineTriangularNumbers.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2608.27697/DiophantineTriangularNumbers.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `Arxiv.«2608.27697».infinite_sporadic_no_triangular_pair`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000069](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000069).

> **Sporadic values (Conjecture 12).** There are infinitely many integers
> $n \not\equiv 2, 5 \pmod{9}$ for which no $D(n)$ pair of triangular numbers exists.
>
> The conjecture holds: Brown gave a Lean proof, registered as
> [PALOMAR-2026-12-21-000069](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000069).

```lean
theorem infinite_sporadic_no_triangular_pair :
    {n : ℤ | n % 9 ≠ 2 ∧ n % 9 ≠ 5 ∧ ¬ HasTriangularPair n}.Infinite
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2608.27697/DiophantineTriangularNumbers.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2608.27697/DiophantineTriangularNumbers.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2608.27697/DiophantineTriangularNumbers.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2608.27697/DiophantineTriangularNumbers.lean)
- [arxiv/2608.27697](https://arxiv.org/abs/2608.27697)
