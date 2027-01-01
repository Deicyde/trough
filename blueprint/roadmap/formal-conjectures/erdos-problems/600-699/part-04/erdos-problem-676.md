---
declaration: theorem
origin: cited
lean: Erdos676.erdos_676, Erdos676.erdos_676.variants.selfridge_wagstaff
statement: formalized
---

# Erdős Problem 676

> *References:*
> - [erdosproblems.com/676](https://www.erdosproblems.com/676)
> - [Er79] Erdős, Paul, *Some unconventional problems in number theory*.
>   Math. Mag. (1979), 67–70.
> - [Er79d] Erdős, P., *Some unconventional problems in number theory*.
>   Acta Math. Acad. Sci. Hungar. (1979), 71–80.
> - [Er80] Erdős, Paul, *A survey of problems in combinatorial number theory*.
>   Ann. Discrete Math. (1980), 89–115.

*Quoted from [FormalConjectures/ErdosProblems/676.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/676.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/676](https://www.erdosproblems.com/676).

The file states 2 research or textbook statements: 2 open. It also has 4 test statements, counted here but not shown.

## `Erdos676.erdos_676`

Open: stated without proof.

> Is every sufficiently large integer of the form $ap^2+b$ for some prime $p$ and integers
> $a \geq 1$ and $0 \leq b < p$?

```lean
theorem erdos_676 : ∀ᶠ n in atTop,
    ∃ a p b : ℕ, p.Prime ∧ 1 ≤ a ∧ b < p ∧ n = a * p ^ 2 + b
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/676.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/676.lean#L84).

## `Erdos676.erdos_676.variants.selfridge_wagstaff`

Open: stated without proof.

> What if the condition that $p$ is prime is omitted? Selfridge and Wagstaff made a
> 'preliminary computer search' and suggested that there are infinitely many $n$ not of this
> form even without the condition that $p$ is prime.
>
> We require $p\geq 2$, since $p=1$ would give $n=n\cdot 1^2+0$ for every positive $n$.

```lean
theorem erdos_676.variants.selfridge_wagstaff :
    ∃ᶠ n : ℕ in atTop, ¬ ∃ a p b : ℕ, 2 ≤ p ∧ 1 ≤ a ∧ b < p ∧ n = a * p ^ 2 + b
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/676.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/676.lean#L96).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/676.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/676.lean)
- [erdosproblems.com/676](https://www.erdosproblems.com/676)
