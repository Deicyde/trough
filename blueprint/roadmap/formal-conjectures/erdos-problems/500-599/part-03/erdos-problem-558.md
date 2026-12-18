---
declaration: theorem
origin: cited
lean: Erdos558.erdos_558
statement: formalized
---

# Erdős Problem 558

> *References:*
> - [erdosproblems.com/558](https://www.erdosproblems.com/558)
> - [Er81c] Erdős, P., Some new problems and results in graph theory and other branches of
>   combinatorial mathematics. Combinatorics and graph theory (1981), 9-17.

*Quoted from [FormalConjectures/ErdosProblems/558.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/558.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/558](https://www.erdosproblems.com/558).

The file states 1 research or textbook statement: 1 open.

## `Erdos558.erdos_558`

Open: stated without proof.

> Let $R_k(G)$ denote the minimal $m$ such that if the edges of $K_m$ are $k$-coloured then there
> is a monochromatic copy of $G$. Determine
>
> $$R_k(K_{s,t})$$
>
> where $K_{s,t}$ is the complete bipartite graph with $s$ vertices in one component and $t$ in the
> other.
>
> The parameters $k,s,t$ are positive integers.

```lean
theorem erdos_558 :
    let R : ℕ → ℕ → ℕ → ℕ := erdos_558.answer
    ∀ k ≥ 1, ∀ s ≥ 1, ∀ t ≥ 1,
      IsLeast {m : ℕ | ∀ C : TopEdgeLabeling (Fin m) (Fin k),
        ∃ i, completeBipartiteGraph (Fin s) (Fin t) ⊑ C.labelGraph i} (R k s t)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/558.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/558.lean#L47).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/558.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/558.lean)
- [erdosproblems.com/558](https://www.erdosproblems.com/558)
