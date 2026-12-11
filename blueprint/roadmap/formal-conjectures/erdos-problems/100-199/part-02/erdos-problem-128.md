---
declaration: theorem
origin: cited
lean: Erdos128.erdos_128, Erdos128.erdos_128.variants.constant_39
statement: formalized
---

# Erdős Problem 128

> *Reference:* [erdosproblems.com/128](https://www.erdosproblems.com/128)

*Quoted from [FormalConjectures/ErdosProblems/128.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/128.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/128](https://www.erdosproblems.com/128).

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Erdos128.erdos_128`

Open: stated without proof.

> Let G be a graph with n vertices such that every induced subgraph on ≥ $n/2$
> vertices has more than $n^2/50$ edges. Must G contain a triangle?

```lean
theorem erdos_128 :
    ∀ (V : Type) [Fintype V] (G : SimpleGraph V),
      (∀ V' : Set V, 2 * V'.ncard + 1 ≥ Fintype.card V →
        50 * (G.induce V').edgeSet.ncard > Fintype.card V ^ 2) → ¬ G.CliqueFree 3
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/128.lean, line 37](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/128.lean#L37).

## `Erdos128.erdos_128.variants.constant_39`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000057&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000057&version=1).

> Unconditional all-$n$ $1/39$ sparse-halves theorem for Erdős Problem 128: if every induced
> subgraph of $G$ on at least $\lfloor n/2 \rfloor$ vertices has more than $n^2 / 39$ edges, then
> $G$ contains a triangle.

```lean
theorem erdos_128.variants.constant_39 (V : Type) [Fintype V] (G : SimpleGraph V)
    (hdense : ∀ V' : Set V, 2 * V'.ncard + 1 ≥ Fintype.card V →
      39 * (G.induce V').edgeSet.ncard > Fintype.card V ^ 2) :
    ¬ G.CliqueFree 3
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/128.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/128.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/128.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/128.lean)
- [erdosproblems.com/128](https://www.erdosproblems.com/128)
