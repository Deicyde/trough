---
declaration: theorem
origin: cited
lean: Erdos575.erdos_575, Erdos575.erdos_575.variants.unrestricted, Erdos575.erdos_575.variants.counterexample
statement: formalized
---

# Erdős Problem 575

> *References:*
> - [erdosproblems.com/575](https://www.erdosproblems.com/575)
> - [ErSi82] Erdős, P. and Simonovits, M., *Compactness results in extremal graph theory*.
>   Combinatorica **2** (1982), 275-288.
> - [OpenAI26] OpenAI, *Ten advances in mathematics and theoretical computer science* (2026).
> - [PALOMAR-2026-10-06-000004](https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-06-000004&version=1)

*Quoted from [FormalConjectures/ErdosProblems/575.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/575.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/575](https://www.erdosproblems.com/575).

The file states 3 research or textbook statements: 3 solved. It also has 1 test statement, counted here but not shown.

## `Erdos575.erdos_575`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-06-000004&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-06-000004&version=1).

> If $\mathcal{F}$ is a finite set of finite graphs then $\mathrm{ex}(n;\mathcal{F})$ is the maximum
> number of edges a graph on $n$ vertices can have without containing any subgraphs from
> $\mathcal{F}$. Is it true that, if $\mathcal{F}$ contains a bipartite graph, then there exists a
> bipartite $G\in\mathcal{F}$ such that
>
> $$\mathrm{ex}(n;G)\ll_{\mathcal{F}}\mathrm{ex}(n;\mathcal{F})?$$
>
> As noted by Yuval Wigderson on [erdosproblems.com/575](https://www.erdosproblems.com/575), the
> unrestricted statement without excluding forests has the trivial counterexample
> $\mathcal{F}=\{K_{1,2}, 2K_2\}$ (see `erdos_575.variants.unrestricted`), so the intended question
> requires every member of $\mathcal{F}$ to contain a cycle (`IsCyclicFamily`). Even with forests
> excluded, the answer is no: OpenAI [OpenAI26] give a finite nonempty family of connected bipartite
> graphs, none of them acyclic, for which no single member controls the family extremal number
> (see `erdos_575.variants.counterexample` and Problem 180).

```lean
theorem erdos_575 :
    ¬ ∀ family : Finset ((n : ℕ) × SimpleGraph (Fin n)),
      family.Nonempty → IsCyclicFamily family →
        ContainsBipartiteMember family → IsBipartiteCompactFamily family
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/575.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/575.lean#L96).

## `Erdos575.erdos_575.variants.unrestricted`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-06-000004&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-06-000004&version=1).

> The literal catalog statement without `IsCyclicFamily family` is also false, already for the
> forest family $\mathcal{F}=\{K_{1,2}, 2K_2\}$, where $\mathrm{ex}(n;\mathcal{F})=1$ for $n\ge 4$
> while $\mathrm{ex}(n;K_{1,2})=\lfloor n/2\rfloor$ and $\mathrm{ex}(n;2K_2)=n-1$.

```lean
theorem erdos_575.variants.unrestricted :
    ¬ ∀ family : Finset ((n : ℕ) × SimpleGraph (Fin n)),
      family.Nonempty → ContainsBipartiteMember family → IsBipartiteCompactFamily family
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/575.lean, line 109](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/575.lean#L109).

## `Erdos575.erdos_575.variants.counterexample`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-06-000004&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-06-000004&version=1).

> The non-forest counterexample: a nonempty cyclic family of connected bipartite graphs that is not
> bipartite-compact.

```lean
theorem erdos_575.variants.counterexample :
    ∃ family : Finset ((n : ℕ) × SimpleGraph (Fin n)),
      family.Nonempty ∧
      IsCyclicFamily family ∧
      ContainsBipartiteMember family ∧
      (∀ forbidden ∈ family,
        forbidden.2.Connected ∧ forbidden.2.IsBipartite ∧
          ¬ forbidden.2.IsAcyclic) ∧
      ¬ IsBipartiteCompactFamily family
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/575.lean, line 120](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/575.lean#L120).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/575.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/575.lean)
- [erdosproblems.com/575](https://www.erdosproblems.com/575)
