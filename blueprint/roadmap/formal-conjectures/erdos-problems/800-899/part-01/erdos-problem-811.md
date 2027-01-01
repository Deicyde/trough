---
declaration: theorem
origin: cited
lean: Erdos811.erdos_811, Erdos811.erdos_811.variants.clemen_wagner, Erdos811.erdos_811.variants.k4, Erdos811.erdos_811.variants.axenovich_clemen, Erdos811.erdos_811.variants.cliques, Erdos811.erdos_811.variants.cliques_conjecture
statement: formalized
---

# Erdős Problem 811

> *References:*
> - [erdosproblems.com/811](https://www.erdosproblems.com/811)
> - [ErTu93] P. Erdős and Zs. Tuza, *Rainbow subgraphs in edge-colorings of complete graphs*,
>   Ann. Discrete Math. 55 (1993), 81–88.
> - [AxCl24] M. Axenovich and F. C. Clemen, *Rainbow subgraphs in edge-colored complete graphs:
>   answering two questions by Erdős and Tuza*, J. Graph Theory (2024),
>   [arXiv:2209.13867](https://arxiv.org/abs/2209.13867).
> - [ClWa23] F. C. Clemen and A. Z. Wagner, *Balanced edge-colorings avoiding rainbow cliques of
>   size four*, Electron. J. Combin. 30 (2023), P3.17,
>   [arXiv:2303.15476](https://arxiv.org/abs/2303.15476).

*Quoted from [FormalConjectures/ErdosProblems/811.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/811.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/811](https://www.erdosproblems.com/811).

The file states 6 research or textbook statements: 2 open and 4 solved.

## `Erdos811.erdos_811`

Open: stated without proof.

> Let $n \equiv 1 \pmod m$. An edge colouring of $K_n$ with $m$ colours is balanced if every vertex
> sees exactly $\lfloor n/m \rfloor$ edges of each colour. For which graphs $G$ is it true that,
> with $m = e(G)$, for all large $n \equiv 1 \pmod m$, every balanced $m$-colouring of $K_n$ contains
> a rainbow copy of $G$?

```lean
theorem erdos_811 (k : ℕ) (H : SimpleGraph (Fin k)) :
    HasRainbowProperty H ↔ H ∈ erdos_811.answer k
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/811.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/811.lean#L64).

## `Erdos811.erdos_811.variants.clemen_wagner`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000293](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000293).

> Clemen and Wagner [ClWa23]: for every $k \ge 1$ there is a balanced $6$-colouring of $K_{13^k}$
> with no rainbow $K_4$.

```lean
theorem erdos_811.variants.clemen_wagner (k : ℕ) (hk : 1 ≤ k) :
    ∃ C : TopEdgeLabeling (Fin (13 ^ k)) (Fin 6), IsBalanced C ∧
      ∀ f : (⊤ : SimpleGraph (Fin 4)).Copy ⊤, ¬ IsRainbow f.toHom C
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/811.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/811.lean#L74).

## `Erdos811.erdos_811.variants.k4`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000293](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000293).

> Erdős suggested that every graph might have the rainbow property. This is false: by
> [ClWa23], $K_4$ does not have it.

```lean
theorem erdos_811.variants.k4 : ¬ HasRainbowProperty (⊤ : SimpleGraph (Fin 4))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/811.lean, line 83](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/811.lean#L83).

## `Erdos811.erdos_811.variants.axenovich_clemen`

Solved: stated here without proof.

> Axenovich and Clemen [AxCl24, Theorem 3.3]: let $\ell \ge 3$ be odd and
> $m = \lfloor \sqrt{\ell} + 7/2 \rfloor$. For every $k \ge 1$ there is a balanced $\ell$-colouring of
> $K_{(\ell + 1)^k}$ with no rainbow $K_m$.

```lean
theorem erdos_811.variants.axenovich_clemen (ℓ k : ℕ) (hℓ : 3 ≤ ℓ) (hodd : Odd ℓ) (hk : 1 ≤ k) :
    ∃ C : TopEdgeLabeling (Fin ((ℓ + 1) ^ k)) (Fin ℓ), IsBalanced C ∧
      ∀ f : (⊤ : SimpleGraph (Fin ⌊Real.sqrt ℓ + 7 / 2⌋₊)).Copy ⊤, ¬ IsRainbow f.toHom C
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/811.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/811.lean#L92).

## `Erdos811.erdos_811.variants.cliques`

Solved: stated here without proof.

> Axenovich and Clemen [AxCl24, Theorem 1.4]: if $q \ge 10$ and $q \equiv 2$ or $3 \pmod 4$, then
> $K_q$ does not have the rainbow property.

```lean
theorem erdos_811.variants.cliques (q : ℕ) (hq : 10 ≤ q) (hq4 : q % 4 = 2 ∨ q % 4 = 3) :
    ¬ HasRainbowProperty (⊤ : SimpleGraph (Fin q))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/811.lean, line 102](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/811.lean#L102).

## `Erdos811.erdos_811.variants.cliques_conjecture`

Open: stated without proof.

> Axenovich and Clemen [AxCl24] conjecture that no complete graph $K_q$ with $q \ge 4$ has the
> rainbow property.

```lean
theorem erdos_811.variants.cliques_conjecture (q : ℕ) (hq : 4 ≤ q) :
    ¬ HasRainbowProperty (⊤ : SimpleGraph (Fin q))
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/811.lean, line 109](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/811.lean#L109).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/811.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/811.lean)
- [erdosproblems.com/811](https://www.erdosproblems.com/811)
