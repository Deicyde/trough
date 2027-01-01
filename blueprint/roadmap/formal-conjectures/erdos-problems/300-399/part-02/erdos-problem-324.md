---
declaration: theorem
origin: cited
lean: Erdos324.erdos_324, Erdos324.erdos_324.variants.quintic
statement: formalized
---

# Erdős Problem 324

> *Reference:* [erdosproblems.com/324](https://www.erdosproblems.com/324)

*Quoted from [FormalConjectures/ErdosProblems/324.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/324.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/324](https://www.erdosproblems.com/324).

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Erdos324.erdos_324`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000013&version=2](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000013&version=2).

> Does there exist a polynomial $f(x)\in\mathbb{Z}[x]$ such that all the sums $f(a)+f(b)$ with
> $a < b$ nonnegative integers are distinct?
>
> The answer is yes: Guillabert gave a Lean proof, registered as
> [PALOMAR-2026-12-09-000013](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000013&version=2).

```lean
theorem erdos_324 :
    ∃ f : ℤ[X], {(a, b) : ℕ × ℕ | a < b}.InjOn fun (a, b) => f.eval (a : ℤ) + f.eval (b : ℤ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/324.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/324.lean#L41).

## `Erdos324.erdos_324.variants.quintic`

Open: stated without proof.

> Probably $f(x) = x^5$ has the property that the sums $f(a)+f(b)$ with
> $a < b$ nonnegative integers are distinct.

```lean
theorem erdos_324.variants.quintic : {(a, b) : ℕ × ℕ | a < b}.InjOn fun (a, b) => a ^ 5 + b ^ 5
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/324.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/324.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/324.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/324.lean)
- [erdosproblems.com/324](https://www.erdosproblems.com/324)
