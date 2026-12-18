---
declaration: theorem
origin: cited
lean: Arxiv.«2603.22010».bollobas_meir, Arxiv.«2603.22010».bollobas_meir_three
statement: formalized
---

# The Bollobás–Meir TSP conjecture

> For a finite set $X \subseteq [0, 1]^k$, a tour of $X$ visits every point once and returns to the
> start. Bollobás and Meir showed that some tour has $\sum |x_i - x_{i+1}|^k$ bounded by a constant
> $c_k$ that depends only on $k$. They conjectured $c_k = 2 \cdot k^{k / 2}$. This is false for
> $k = 3$, where the lower bound is $2^{7 / 2}$. The adjusted conjecture is open for every $k > 2$.
> The paper proves it up to a factor $1 + o(1)$.
>
> *Reference:* [arxiv/2603.22010](https://arxiv.org/abs/2603.22010)
> **Bollobás–Meir TSP Conjecture Holds Asymptotically**
> by *Alexey Gordeev*

*Quoted from [FormalConjectures/Arxiv/2603.22010/BollobasMeir.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.22010/BollobasMeir.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2603.22010».bollobas_meir`

Open: stated without proof.

> The adjusted Bollobás–Meir conjecture for $k \ge 4$: every finite set in the unit cube
> $[0, 1]^k$ has a tour with $\sum |x_i - x_{i+1}|^k \le 2 \cdot k^{k / 2}$.

```lean
theorem bollobas_meir (k : ℕ) (hk : 4 ≤ k) (X : Finset (Fin k → ℝ))
    (hX : ∀ x ∈ X, ∀ i, x i ∈ Set.Icc (0 : ℝ) 1) :
    ∃ σ : Fin X.card ≃ X, tourSum k (fun i => (σ i).1) ≤ 2 * (k : ℝ) ^ ((k : ℝ) / 2)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/2603.22010/BollobasMeir.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.22010/BollobasMeir.lean#L47).

## `Arxiv.«2603.22010».bollobas_meir_three`

Open: stated without proof.

> The adjusted Bollobás–Meir conjecture for $k = 3$: the constant is $2^{7 / 2}$ and not
> $2 \cdot 3^{3 / 2}$.

```lean
theorem bollobas_meir_three (X : Finset (Fin 3 → ℝ))
    (hX : ∀ x ∈ X, ∀ i, x i ∈ Set.Icc (0 : ℝ) 1) :
    ∃ σ : Fin X.card ≃ X, tourSum 3 (fun i => (σ i).1) ≤ (2 : ℝ) ^ ((7 : ℝ) / 2)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/2603.22010/BollobasMeir.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.22010/BollobasMeir.lean#L55).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2603.22010/BollobasMeir.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.22010/BollobasMeir.lean)
- [arxiv/2603.22010](https://arxiv.org/abs/2603.22010)
