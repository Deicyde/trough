---
declaration: theorem
origin: cited
lean: Erdos439.erdos_439, Erdos439.erdos_439.variants.pow
statement: formalized
---

# Erdős Problem 439

> *References:*
> - [erdosproblems.com/439](https://www.erdosproblems.com/439)
> - [Er80] Erdős, Paul, *A survey of problems in combinatorial number theory*. Ann. Discrete Math.
>   (1980), 89-115.
> - [Er80c] Erdős, Paul, *Nine little known problems in combinatorial number theory*. Normat (1980),
>   155-164, 180.
> - [ErGr80] Erdős, P. and Graham, R., *Old and new problems and results in combinatorial number
>   theory*. Monographies de L'Enseignement Mathematique (1980).
> - [ErSa77] Erdős, P. and Sárközy, A., *On differences and sums of integers. II*. Bull. Soc. Math.
>   Grèce (N.S.) (1977), 204-223.
> - [ESS89] Erdős, P. and Sárközy, A. and Sós, V. T., *On a conjecture of Roth and some related
>   problems. I*. (1989), 47-59.
> - [KhSz06] Khalfalah, Ayman and Szemerédi, Endre, *On the number of monochromatic solutions of
>   $x+y=z^2$*. Combin. Probab. Comput. (2006), 213-227.

*Quoted from [FormalConjectures/ErdosProblems/439.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/439.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/439](https://www.erdosproblems.com/439).

The file states 2 research or textbook statements: 2 solved.

## `Erdos439.erdos_439`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000065](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000065).

> Is it true that, in any finite colouring of the integers, there must be two integers $x\neq y$ of
> the same colour such that $x+y$ is a square?
>
> Equivalently, the graph on the positive integers joining $m$ and $n$ when $m+n$ is a square has
> infinite chromatic number. Erdős, Sárközy, and Sós [ESS89] proved this for $2$ or $3$ colours.
> The answer is yes, as proved by Khalfalah and Szemerédi [KhSz06].
>
> We colour the positive integers, as in [ESS89].

```lean
theorem erdos_439 :
    ∀ (r : ℕ) (c : ℕ → Fin r), ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x ≠ y ∧ c x = c y ∧
      IsSquare (x + y)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/439.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/439.lean#L55).

## `Erdos439.erdos_439.variants.pow`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000065](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000065).

> What about a $k$th power? In any finite colouring of the positive integers, there are $x\neq y$
> of the same colour such that $x+y$ is a $k$th power.
>
> This also follows from Khalfalah and Szemerédi [KhSz06], who prove the result with $x+y=z^2$
> replaced by $x+y=f(z)$ for suitable non-constant $f\in\mathbb{Z}[z]$, including $f(z)=z^k$.

```lean
theorem erdos_439.variants.pow (k : ℕ) (hk : 1 ≤ k) :
    ∀ (r : ℕ) (c : ℕ → Fin r), ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x ≠ y ∧ c x = c y ∧
      ∃ z : ℕ, x + y = z ^ k
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/439.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/439.lean#L69).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/439.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/439.lean)
- [erdosproblems.com/439](https://www.erdosproblems.com/439)
