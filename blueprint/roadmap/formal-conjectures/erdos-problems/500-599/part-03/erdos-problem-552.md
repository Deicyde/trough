---
declaration: theorem
origin: cited
lean: Erdos552.erdos_552.parts.i, Erdos552.erdos_552.parts.ii, Erdos552.erdos_552.variants.succ_le_add_two, Erdos552.erdos_552.variants.parsons_upper, Erdos552.erdos_552.variants.parsons_prime_power_sq, Erdos552.erdos_552.variants.parsons_prime_power_sq_succ
statement: formalized
---

# Erdős Problem 552

> *References:*
> - [erdosproblems.com/552](https://www.erdosproblems.com/552)
> - [BEFRS89] Burr, S. and Erdős, P. and Faudree, R. J. and Rousseau, C. C. and Schelp, R. H., Some
>   complete bipartite graph-tree Ramsey numbers. Graph theory in memory of G. A. Dirac (Sandbjerg,
>   1985) (1989), 79-89.
> - [Ch97] Chen, G., *A result on $C_4$-star Ramsey numbers*. Discrete Mathematics **163** (1997),
>   243-246.
> - [Pa75] Parsons, T. D., *Ramsey graphs and block designs. I*. Transactions of the American
>   Mathematical Society **209** (1975), 33-44.

*Quoted from [FormalConjectures/ErdosProblems/552.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/552.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/552](https://www.erdosproblems.com/552).

The file states 6 research or textbook statements: 2 open and 4 solved.

## `Erdos552.erdos_552.parts.i`

Open: stated without proof.

> Determine the Ramsey number
>
> $$R(C_4, S_n),$$
>
> where $S_n=K_{1,n}$ is the star on $n+1$ vertices.
>
> A problem of Burr, Erdős, Faudree, Rousseau, and Schelp [BEFRS89].
>
> This problem is #19 in Ramsey Theory in the graphs problem collection.

```lean
theorem erdos_552.parts.i :
    ∀ (n : ℕ),
      SimpleGraph.graphRamsey (SimpleGraph.cycleGraph 4)
        (completeBipartiteGraph (Fin 1) (Fin n)) =
        erdos_552.parts.i.answer n
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/552.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/552.lean#L50).

## `Erdos552.erdos_552.parts.ii`

Open: stated without proof.

> In particular, is it true that, for any $c > 0$, there are infinitely many $n$ such that
>
> $$R(C_4, S_n) \leq n + \sqrt{n} - c?$$

```lean
theorem erdos_552.parts.ii :
    ∀ (c : ℝ), 0 < c →
      Set.Infinite {n : ℕ |
        (SimpleGraph.graphRamsey (SimpleGraph.cycleGraph 4)
          (completeBipartiteGraph (Fin 1) (Fin n)) : ℝ) ≤ (n : ℝ) + Real.sqrt n - c}
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/552.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/552.lean#L62).

## `Erdos552.erdos_552.variants.succ_le_add_two`

Solved: stated here; a Lean proof is at [https://github.com/agnt-gg/erdos-lean/blob/8e5972f4e6787049b168e5350b1a2badc9eb8bcd/Erdos/Erdos552.lean#L292](https://github.com/agnt-gg/erdos-lean/blob/8e5972f4e6787049b168e5350b1a2badc9eb8bcd/Erdos/Erdos552.lean#L292).

> Burr, Erdős, Faudree, Rousseau and Schelp also asked whether $f(n + 1) \le f(n) + 2$ for all $n$,
> where $f(n) = R(C_4, S_n)$. Chen [Ch97] proved this for $n \ge 1$. It fails for $n = 0$, since
> $R(C_4, S_1) = 4$ and $R(C_4, S_0) = 1$.

```lean
theorem erdos_552.variants.succ_le_add_two (n : ℕ) (hn : 1 ≤ n) :
    SimpleGraph.graphRamsey (SimpleGraph.cycleGraph 4)
        (completeBipartiteGraph (Fin 1) (Fin (n + 1))) ≤
      SimpleGraph.graphRamsey (SimpleGraph.cycleGraph 4)
        (completeBipartiteGraph (Fin 1) (Fin n)) + 2
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/552.lean, line 77](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/552.lean#L77).

## `Erdos552.erdos_552.variants.parsons_upper`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000119&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000119&version=1).

> Parsons [Pa75, Theorem 1] proved that $R(C_4, S_n) \le n + \lceil \sqrt{n} \rceil + 1$ for all
> $n \ge 2$. He states the bound as $n + \sqrt{n - 1} + 2$. This is the same bound, since
> $R(C_4, S_n)$ is an integer and $\lfloor \sqrt{n - 1} \rfloor + 1 = \lceil \sqrt{n} \rceil$ for
> $n \ge 1$. The bound fails for $n = 1$, since $R(C_4, S_1) = 4$.

```lean
theorem erdos_552.variants.parsons_upper (n : ℕ) (hn : 2 ≤ n) :
    SimpleGraph.graphRamsey (SimpleGraph.cycleGraph 4)
        (completeBipartiteGraph (Fin 1) (Fin n)) ≤ n + ⌈Real.sqrt n⌉₊ + 1
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/552.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/552.lean#L92).

## `Erdos552.erdos_552.variants.parsons_prime_power_sq`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000119&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000119&version=1).

> Parsons and Lawrence [Pa75, Theorem 2] proved that $R(C_4, S_{q^2}) = q^2 + q + 1$ for every
> prime power $q$.

```lean
theorem erdos_552.variants.parsons_prime_power_sq (q : ℕ) (hq : IsPrimePow q) :
    SimpleGraph.graphRamsey (SimpleGraph.cycleGraph 4)
        (completeBipartiteGraph (Fin 1) (Fin (q ^ 2))) = q ^ 2 + q + 1
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/552.lean, line 103](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/552.lean#L103).

## `Erdos552.erdos_552.variants.parsons_prime_power_sq_succ`

Solved: stated here without proof.

> Parsons [Pa75, Theorem 1] proved that $R(C_4, S_{q^2 + 1}) = q^2 + q + 2$ when $q = 1$ or $q$ is
> a prime power. The paper omits the details of the upper bound for $q = 5$.

```lean
theorem erdos_552.variants.parsons_prime_power_sq_succ (q : ℕ) (hq : q = 1 ∨ IsPrimePow q) :
    SimpleGraph.graphRamsey (SimpleGraph.cycleGraph 4)
        (completeBipartiteGraph (Fin 1) (Fin (q ^ 2 + 1))) = q ^ 2 + q + 2
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/552.lean, line 113](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/552.lean#L113).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/552.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/552.lean)
- [erdosproblems.com/552](https://www.erdosproblems.com/552)
