---
declaration: theorem
origin: cited
lean: Erdos197.erdos_197
statement: formalized
---

# Erdős Problem 197

> *Reference:* [erdosproblems.com/197](https://www.erdosproblems.com/197)

*Quoted from [FormalConjectures/ErdosProblems/197.lean](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/197.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [9eff2f0c](https://github.com/google-deepmind/formal-conjectures/tree/9eff2f0c9a99a20a3509096edee655025c1c44f1), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/197](https://www.erdosproblems.com/197).

The file states 1 research or textbook statement: 1 open.

## `Erdos197.erdos_197`

Open: stated without proof.

> Can $\mathbb{N}$ be partitioned into two sets, each of which can be permuted to avoid monotone
> 3-term arithmetic progressions?

```lean
theorem erdos_197 :
    ∃ A B : Set ℕ, IsCompl A B ∧
      (∃ f : ℕ ≃ A, ¬HasMonotoneAP (Subtype.val ∘ f) 3) ∧
      (∃ g : ℕ ≃ B, ¬HasMonotoneAP (Subtype.val ∘ g) 3)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/197.lean, line 37](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/197.lean#L37).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/197.lean at 9eff2f0c](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/197.lean)
- [erdosproblems.com/197](https://www.erdosproblems.com/197)
