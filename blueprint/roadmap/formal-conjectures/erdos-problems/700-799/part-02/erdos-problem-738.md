---
declaration: theorem
origin: cited
lean: Erdos738.erdos_738
statement: formalized
---

# Erdős Problem 738

> *References:*
> - [erdosproblems.com/738](https://www.erdosproblems.com/738)
> - [Er81] Erdős, P., *On the combinatorial problems which I would most like to see solved*.
>   Combinatorica (1981), 25-42.

*Quoted from [FormalConjectures/ErdosProblems/738.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/738.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/738](https://www.erdosproblems.com/738).

The file states 1 research or textbook statement: 1 solved.

## `Erdos738.erdos_738`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000233](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000233).

> If $G$ has infinite chromatic number and is triangle-free (contains no $K_3$) then must $G$
> contain every tree as an induced subgraph?
>
> A conjecture of Gyárfás. The graph $G$ may be infinite; infinite chromatic number means that $G$
> has no proper colouring with finitely many colours.
>
> The answer is yes by the
> [Gyárfás–Sumner theorem](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000053)
> of Jędrzej Hodor, Freddie Illingworth, Piotr Micek and Raphael Steiner
> (see `GyarfasSumnerConjecture.gyarfas_sumner_conjecture`).
> By de Bruijn–Erdős compactness, $G$ has finite induced subgraphs of arbitrarily large
> chromatic number. These are triangle-free, so for each finite tree $T$ the theorem ensures
> that one of them contains an induced copy of $T$, which is also induced in $G$.

```lean
theorem erdos_738 : ∀ {V : Type} (G : SimpleGraph V), G.chromaticNumber = ⊤ → G.CliqueFree 3 →
    ∀ {W : Type} [Fintype W] (T : SimpleGraph W), T.IsTree → T.IsIndContained G
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/738.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/738.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/738.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/738.lean)
- [erdosproblems.com/738](https://www.erdosproblems.com/738)
