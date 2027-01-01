---
declaration: theorem
origin: cited
lean: Erdos371.erdos_371, Erdos371.erdos_371.variants.real_density
statement: formalized
---

# Erdős Problem 371

> *References:*
> - [erdosproblems.com/371](https://www.erdosproblems.com/371)
> - [OAI26a] OpenAI, *The joint Dickman law for consecutive integers*. OpenAI Math Release preprint
>   (2026).
>   https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/paper.pdf

*Quoted from [FormalConjectures/ErdosProblems/371.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/371.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/371](https://www.erdosproblems.com/371).

The file states 2 research or textbook statements: 2 solved. It also has 1 test statement, counted here but not shown.

## `Erdos371.erdos_371`

Solved: stated here; a Lean proof is at [https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/NumberTheory/JointDickman/PaperMain.lean#L21](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/NumberTheory/JointDickman/PaperMain.lean#L21).

> Let $P(n)$ denote the largest prime factor of $n$. Show that the set of $n$
> with $P(n+1) > P(n)$ has density $\frac{1}{2}$.
>
> This was proved by an internal OpenAI model in September 2026 [OAI26a]; see the linked Lean proof.
> It proves `erdos_371.variants.real_density`, which implies this statement by
> `erdos_371_of_real_density`.

```lean
theorem erdos_371 :
    { n | Nat.maxPrimeFac (n + 1) > Nat.maxPrimeFac n }.HasDensity (1/2)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/371.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/371.lean#L45).

## `Erdos371.erdos_371.variants.real_density`

Solved: stated here without proof.

> The form of `erdos_371` proved in [OAI26a]: the number of $2 \le n \le X$ with $P(n) < P(n+1)$,
> divided by the real number $X$, tends to $\frac{1}{2}$ as $X \to \infty$.

```lean
theorem erdos_371.variants.real_density :
    Filter.Tendsto (fun X : ℝ => (((Finset.Icc 2 ⌊X⌋₊).filter fun n =>
      n.maxPrimeFac < (n + 1).maxPrimeFac).card : ℝ) / X) Filter.atTop (nhds (1 / 2))
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/371.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/371.lean#L54).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/371.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/371.lean)
- [erdosproblems.com/371](https://www.erdosproblems.com/371)
