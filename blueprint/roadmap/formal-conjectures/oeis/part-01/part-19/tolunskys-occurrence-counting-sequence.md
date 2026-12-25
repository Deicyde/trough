---
declaration: theorem
origin: cited
lean: OeisA354971.longest_run
statement: formalized
---

# Tolunsky's occurrence-counting sequence

> Begin with $a(1)=1$ and $a(2)=0$. For $n\ge 2$, look back $a(n)$ places from the current
> term. The next term counts the occurrences of $a(n-a(n))$ among $a(1),\ldots,a(n)$.
> We extend the sequence by $a(0)=0$.
>
> *References:*
> - [A354971](https://oeis.org/A354971)
> - [Official term table](https://oeis.org/A354971/b354971.txt)

*Quoted from [FormalConjectures/OEIS/354971.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OEIS/354971.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 9 test statements and 1 API statement, counted here but not shown.

## `OeisA354971.longest_run`

Open: stated without proof.

> "Conjecture: The longest run of same, consecutive a(n) is 4 terms."
> — [A354971](https://oeis.org/A354971).

```lean
theorem longest_run : HasRun 4 ∧ ¬HasRun 5
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/354971.lean, line 107](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OEIS/354971.lean#L107).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/354971.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OEIS/354971.lean)
- [A354971](https://oeis.org/A354971)
