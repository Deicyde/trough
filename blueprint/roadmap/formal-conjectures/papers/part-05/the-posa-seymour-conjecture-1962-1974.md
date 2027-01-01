---
declaration: theorem
origin: cited
lean: PosaSeymourConjecture.posa_seymour_conjecture, PosaSeymourConjecture.posa_seymour_conjecture.variants.posa, PosaSeymourConjecture.posa_seymour_conjecture.variants.large_n, PosaSeymourConjecture.posa_seymour_conjecture.variants.posa_large
statement: formalized
---

# The Pósa–Seymour conjecture (1962 / 1974)

> *References:*
> * [Er64] Erdős, P. (1964). "Problem 9." In *Theory of Graphs and its Applications*,
>   Proc. Sympos. Smolenice 1963, Publ. House Czechoslovak Acad. Sci., Prague, p. 159.
> * [Se74] Seymour, P. D. (1974). "Problem section." In *Combinatorics: Proceedings of the
>   British Combinatorial Conference 1973* (T. P. McDonough and V. C. Mavron, eds.),
>   London Math. Soc. Lecture Note Ser. 13, Cambridge Univ. Press, pp. 201--202.
> * [KSS98] [Komlós, J., Sárközy, G. N., and Szemerédi, E. (1998). "Proof of the Seymour
>   conjecture for large graphs."](https://web.cs.wpi.edu/~gsarkozy/Cikkek/10.pdf) *Ann. Comb.* 2 (1), pp. 43--60.
> * [CDK11] [Chau, P., DeBiasio, L., and Kierstead, H. A. (2011). "Pósa's conjecture for graphs
>   of order at least $2 \times 10^8$."](https://arxiv.org/abs/1104.4367) *Random Structures Algorithms* 39 (4), pp. 507--525.
>
> Dirac's theorem (1952) states that every graph on $n \ge 3$ vertices with minimum degree
> $\delta(G) \ge \frac{1}{2} n$ contains a Hamiltonian cycle. Pósa (1962) conjectured that
> $\delta(G) \ge \frac{2}{3} n$ forces the square of a Hamiltonian cycle $C_n^2$, and
> Seymour (1974) generalized this to all $k \ge 1$: $\delta(G) \ge \frac{k}{k+1} n$ forces
> the $k$-th power of a Hamiltonian cycle $C_n^k$.
>
> Komlós, Sárközy, and Szemerédi [KSS98] proved the conjecture for every fixed $k$ and all
> sufficiently large $n \ge n_0(k)$, and Chau, DeBiasio, and Kierstead [CDK11] proved Pósa's
> conjecture ($k = 2$) for $n \ge 2 \times 10^8$. Both the full Pósa–Seymour conjecture and
> Pósa's conjecture for all $n \ge 3$ remain open.

*Quoted from [FormalConjectures/Paper/PosaSeymourConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PosaSeymourConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 2 open and 2 solved. It also has 3 test statements and 3 API statements, counted here but not shown.

## `PosaSeymourConjecture.posa_seymour_conjecture`

Open: stated without proof.

> **The Pósa–Seymour conjecture (Seymour 1974).**
>
> For every integer $k \ge 1$, every finite simple graph $G$ on $n \ge 3$ vertices with minimum
> degree $\delta(G) \ge \frac{k}{k+1} n$ (equivalently, $k \cdot n \le (k + 1) \cdot \deg(v)$
> for every vertex $v$) contains the $k$-th power of a Hamiltonian cycle.

```lean
theorem posa_seymour_conjecture :
    ∀ (k : ℕ), 1 ≤ k →
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj],
      3 ≤ Fintype.card V →
      (∀ v : V, k * Fintype.card V ≤ (k + 1) * G.degree v) →
      ContainsHamiltonCyclePower G k
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/PosaSeymourConjecture.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PosaSeymourConjecture.lean#L74).

## `PosaSeymourConjecture.posa_seymour_conjecture.variants.posa`

Open: stated without proof.

> **Pósa's conjecture (1962).**
>
> The $k = 2$ case of the Pósa–Seymour conjecture: every finite simple graph $G$ on $n \ge 3$
> vertices with minimum degree $\delta(G) \ge \frac{2}{3} n$ contains the square of a
> Hamiltonian cycle.
>
> *Reference:* [Er64], [CDK11].

```lean
theorem posa_seymour_conjecture.variants.posa :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj],
      3 ≤ Fintype.card V →
      (∀ v : V, 2 * Fintype.card V ≤ 3 * G.degree v) →
      ContainsHamiltonCyclePower G 2
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/PosaSeymourConjecture.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PosaSeymourConjecture.lean#L92).

## `PosaSeymourConjecture.posa_seymour_conjecture.variants.large_n`

Solved: stated here without proof.

> **Komlós–Sárközy–Szemerédi (1998).** For every fixed integer $k \ge 1$, the Pósa–Seymour
> conjecture holds for all sufficiently large $n$: there is $n_0 = n_0(k)$ such that every finite
> simple graph $G$ on $n \ge n_0$ vertices with $\delta(G) \ge \frac{k}{k+1} n$ contains the
> $k$-th power of a Hamiltonian cycle.
>
> *Reference:* [KSS98](https://web.cs.wpi.edu/~gsarkozy/Cikkek/10.pdf).

```lean
theorem posa_seymour_conjecture.variants.large_n :
    ∀ (k : ℕ), 1 ≤ k → ∃ n₀ : ℕ,
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj],
      n₀ ≤ Fintype.card V →
      (∀ v : V, k * Fintype.card V ≤ (k + 1) * G.degree v) →
      ContainsHamiltonCyclePower G k
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/PosaSeymourConjecture.lean, line 108](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PosaSeymourConjecture.lean#L108).

## `PosaSeymourConjecture.posa_seymour_conjecture.variants.posa_large`

Solved: stated here without proof.

> **Chau–DeBiasio–Kierstead (2011).** Pósa's conjecture holds for graphs of order at least
> $2 \times 10^8$: every finite simple graph $G$ on $n \ge 2 \times 10^8$ vertices with minimum
> degree $\delta(G) \ge \frac{2}{3} n$ contains the square of a Hamiltonian cycle.
>
> *Reference:* [CDK11](https://arxiv.org/abs/1104.4367).

```lean
theorem posa_seymour_conjecture.variants.posa_large :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj],
      2 * 10 ^ 8 ≤ Fintype.card V →
      (∀ v : V, 2 * Fintype.card V ≤ 3 * G.degree v) →
      ContainsHamiltonCyclePower G 2
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/PosaSeymourConjecture.lean, line 124](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PosaSeymourConjecture.lean#L124).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/PosaSeymourConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PosaSeymourConjecture.lean)
- [Komlós, J., Sárközy, G. N., and Szemerédi, E. (1998). "Proof of the Seymour
  conjecture for large graphs."](https://web.cs.wpi.edu/~gsarkozy/Cikkek/10.pdf)
