---
declaration: theorem
origin: cited
lean: Erdos216.erdos_216, Erdos216.erdos_216.variants.g4, Erdos216.erdos_216.variants.g5, Erdos216.erdos_216.variants.g6_exists, Erdos216.erdos_216.variants.g6, Erdos216.erdos_216.variants.horton
statement: formalized
---

# Erdős Problem 216

> *References:*
> - [erdosproblems.com/216](https://www.erdosproblems.com/216)
> - [Ha78] Harborth, Heiko, *Konvexe Fünfecke in ebenen Punktmengen*. Elem. Math. (1978), 116--118.
> - [Ho83] Horton, J. D., *Sets with no empty convex $7$-gons*. Canad. Math. Bull. (1983), 482--484.
> - [Ni07] Nicolás, Carlos M., *The empty hexagon theorem*. Discrete Comput. Geom. (2007), 389--397.
> - [Ge08] Gerken, Tobias, *Empty convex hexagons in planar point sets*. Discrete Comput. Geom. (2008),
>   239--272.
> - [HeSc24] Heule, Marijn J. H. and Scheucher, Manfred, *Happy Ending: An Empty Hexagon in Every Set
>   of $30$ Points*. (2024).

*Quoted from [FormalConjectures/ErdosProblems/216.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/216.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/216](https://www.erdosproblems.com/216).

The file states 6 research or textbook statements: 6 solved. It also has 1 test statement, counted here but not shown.

## `Erdos216.erdos_216`

Solved: stated here without proof.

> Let $g(k)$ be the smallest integer (if any such exists) such that any $g(k)$ points in
> $\mathbb{R}^2$ contains an empty convex $k$-gon (i.e. with no point in the interior).
> Does $g(k)$ exist? If so, estimate $g(k)$.
>
> A variant of the 'happy ending' problem [107], which asks for the same without the 'no point in
> the interior' restriction. Erdős observed $g(4)=5$ (as with the happy ending problem) but Harborth
> [Ha78] showed $g(5)=10$. Nicolás [Ni07] and Gerken [Ge08] independently showed that $g(6)$ exists.
> Horton [Ho83] showed that $g(n)$ does not exist for $n\geq 7$.
>
> Heule and Scheucher [HeSc24] have proved that $g(6)=30$.
>
> This problem is #2 in Ramsey Theory in the graphs problem collection.

```lean
theorem erdos_216 : ¬ ((∀ k ≥ 3, (cardSet k).Nonempty))
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/216.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/216.lean#L66).

## `Erdos216.erdos_216.variants.g4`

Solved: stated here without proof.

> Erdős observed $g(4)=5$ (as with the happy ending problem).

```lean
theorem erdos_216.variants.g4 : (cardSet 4).Nonempty ∧ g 4 = 5
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/216.lean, line 80](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/216.lean#L80).

## `Erdos216.erdos_216.variants.g5`

Solved: stated here without proof.

> Harborth [Ha78] showed $g(5)=10$.

```lean
theorem erdos_216.variants.g5 : (cardSet 5).Nonempty ∧ g 5 = 10
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/216.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/216.lean#L85).

## `Erdos216.erdos_216.variants.g6_exists`

Solved: stated here without proof.

> Nicolás [Ni07] and Gerken [Ge08] independently showed that $g(6)$ exists.

```lean
theorem erdos_216.variants.g6_exists : (cardSet 6).Nonempty
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/216.lean, line 90](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/216.lean#L90).

## `Erdos216.erdos_216.variants.g6`

Solved: stated here without proof.

> Heule and Scheucher [HeSc24] have proved that $g(6)=30$.

```lean
theorem erdos_216.variants.g6 : g 6 = 30
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/216.lean, line 95](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/216.lean#L95).

## `Erdos216.erdos_216.variants.horton`

Solved: stated here without proof.

> Horton [Ho83] showed that $g(n)$ does not exist for $n\geq 7$.

```lean
theorem erdos_216.variants.horton : ∀ n ≥ 7, cardSet n = ∅
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/216.lean, line 100](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/216.lean#L100).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/216.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/216.lean)
- [erdosproblems.com/216](https://www.erdosproblems.com/216)
