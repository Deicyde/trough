---
declaration: theorem
origin: cited
lean: Arxiv.«1311.1679».sonar_sequence_conjecture
statement: formalized
---

# Sonar sequences on $m$ symbols

> A sonar sequence has distinct integer differences at each fixed positive lag. The same symbol
> may appear more than once. Ruiz, Trujillo and Caicedo conjecture that the maximum length $G(m)$
> of a sonar sequence on $m$ symbols satisfies $G(m) \ge m$ for every positive integer $m$.
> Any prefix of a sonar sequence is a sonar sequence, so it suffices to ask for length $m$.
>
> *Reference:* D. F. Ruiz, C. A. Trujillo and Y. Caicedo,
> [New Constructions of Sonar Sequences](https://arxiv.org/abs/1311.1679),
> equation (1) and Section 4, Problem 1.

*Quoted from [FormalConjectures/Arxiv/1311.1679/SonarSequences.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/1311.1679/SonarSequences.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 6 test statements and 1 API statement, counted here but not shown.

## `Arxiv.«1311.1679».sonar_sequence_conjecture`

Open: stated without proof.

> For every positive $m$ there is a sonar sequence of length $m$ on $m$ symbols.

```lean
theorem sonar_sequence_conjecture (m : ℕ) (hm : 0 < m) :
    ∃ f : Fin m → Fin m, IsSonarSequence f
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Arxiv/1311.1679/SonarSequences.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/1311.1679/SonarSequences.lean#L86).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/1311.1679/SonarSequences.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/1311.1679/SonarSequences.lean)
- [New Constructions of Sonar Sequences](https://arxiv.org/abs/1311.1679)
