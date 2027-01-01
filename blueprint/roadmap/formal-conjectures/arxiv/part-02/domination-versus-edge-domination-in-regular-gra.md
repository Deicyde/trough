---
declaration: theorem
origin: cited
lean: Arxiv.«1906.10420».cubic_counterexample, Arxiv.«1906.10420».conjecture_one, Arxiv.«1906.10420».conjecture_one.variants.degrees_four_to_six
statement: formalized
---

# Domination versus edge domination in regular graphs

> Baste, Fürst, Henning, Mohr and Rautenbach define the edge domination number as the
> minimum size of a maximal matching, denoted here by `SimpleGraph.saturationNumber`.
>
> * [Baste et al., *Domination versus edge domination*, Conjecture 1](https://arxiv.org/pdf/1906.10420#page=1)
> * [K. Afrasyab, *A 50-Vertex Cubic Counterexample*, Theorem 1](https://arxiv.org/html/2609.10783v1#Thmtheorem1)
> * [C. Gupta, *Domination versus edge domination in regular graphs of degree at least seven*](https://arxiv.org/abs/2608.22498)

*Quoted from [FormalConjectures/Arxiv/1906.10420/Domination.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1906.10420/Domination.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open and 2 solved.

## `Arxiv.«1906.10420».cubic_counterexample`

Solved: stated here without proof.

> Afrasyab's Theorem 1 gives a 50-vertex connected cubic graph with domination number 16
> and edge domination number 15.

```lean
theorem cubic_counterexample : ∃ G : SimpleGraph (Fin 50), G.Connected ∧ G.IsRegularOfDegree 3 ∧
    G.dominationNumber = 16 ∧ G.saturationNumber = 15
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/1906.10420/Domination.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1906.10420/Domination.lean#L47).

## `Arxiv.«1906.10420».conjecture_one`

Proved here.

> The universal inequality in Conjecture 1 of Baste et al. fails already at degree three.

```lean
theorem conjecture_one : ¬ (∀ d : ℕ, 1 ≤ d → DominationBound d)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/1906.10420/Domination.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1906.10420/Domination.lean#L53).

## `Arxiv.«1906.10420».conjecture_one.variants.degrees_four_to_six`

Open: stated without proof.

> The cases $d = 4, 5, 6$ remain open. The inequality holds for $d \ge 7$ by Gupta.

```lean
theorem conjecture_one.variants.degrees_four_to_six (d : ℕ) (hlo : 4 ≤ d) (hhi : d ≤ 6) :
    DominationBound d
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/1906.10420/Domination.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1906.10420/Domination.lean#L62).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/1906.10420/Domination.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1906.10420/Domination.lean)
