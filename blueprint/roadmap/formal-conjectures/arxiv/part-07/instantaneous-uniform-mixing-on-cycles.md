---
declaration: theorem
origin: cited
lean: Arxiv.«quant-ph.0209106».cycle_mixing
statement: formalized
---

# Instantaneous uniform mixing on cycles

> A particle starts at vertex $0$ of a cycle $C_n$. Its amplitude at vertex $j$ at time $t$ is
> the $(j,0)$ entry of $\exp(-itA/2)$, where $A$ is the adjacency matrix. The walk mixes
> uniformly if all vertices have probability $1/n$ at the same positive time.
> Ahmadi, Belk, Tamon and Wendler conjecture that only $C_3$ and $C_4$ do so.
>
> *References:*
> - A. Ahmadi, R. Belk, C. Tamon and C. Wendler, *Mixing in Continuous Quantum Walks on Graphs*,
>   [arXiv:quant-ph/0209106](https://arxiv.org/abs/quant-ph/0209106), Definition 1 and
>   Section 6.1, Conjecture 1.
> - X. Cao and C. Zhu, *Uniform mixing and $\varepsilon$-uniform mixing on cycles*,
>   [arXiv:2607.04207](https://arxiv.org/abs/2607.04207), Theorems 2.4 and 3.2 and Section 6.

*Quoted from [FormalConjectures/Arxiv/quant-ph.0209106/CycleMixing.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/quant-ph.0209106/CycleMixing.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 8 test statements, counted here but not shown.

## `Arxiv.«quant-ph.0209106».cycle_mixing`

Open: stated without proof.

> **Ahmadi–Belk–Tamon–Wendler, Conjecture 1.** No cycle $C_n$ with $n\ge 5$ admits
> instantaneous uniform mixing under the continuous-time quantum walk starting at vertex $0$.

```lean
theorem cycle_mixing (n : ℕ) (hn : 5 ≤ n) :
    ¬ ∃ t : ℝ, 0 < t ∧ IsUniform (fun j => transition n t j ⟨0, by omega⟩)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [81 Quantum theory](../../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/Arxiv/quant-ph.0209106/CycleMixing.lean, line 101](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/quant-ph.0209106/CycleMixing.lean#L101).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/quant-ph.0209106/CycleMixing.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/quant-ph.0209106/CycleMixing.lean)
- [arXiv:quant-ph/0209106](https://arxiv.org/abs/quant-ph/0209106)
