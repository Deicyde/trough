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

*Quoted from [FormalConjectures/ErdosProblems/738.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/738.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/738](https://www.erdosproblems.com/738).

The file states 1 research or textbook statement: 1 open.

## `Erdos738.erdos_738`

Open: stated without proof.

> If $G$ has infinite chromatic number and is triangle-free (contains no $K_3$) then must $G$
> contain every tree as an induced subgraph?
>
> A conjecture of Gyárfás. The graph $G$ may be infinite; infinite chromatic number means that $G$
> has no proper colouring with finitely many colours. By the de Bruijn–Erdős theorem this would
> follow from the triangle-free case of the Gyárfás–Sumner conjecture
> (see `GyarfasSumnerConjecture.gyarfas_sumner_conjecture`).

```lean
theorem erdos_738 : ∀ {V : Type} (G : SimpleGraph V), G.chromaticNumber = ⊤ → G.CliqueFree 3 →
    ∀ {W : Type} [Fintype W] (T : SimpleGraph W), T.IsTree → T.IsIndContained G
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/738.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/738.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/738.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/738.lean)
- [erdosproblems.com/738](https://www.erdosproblems.com/738)
