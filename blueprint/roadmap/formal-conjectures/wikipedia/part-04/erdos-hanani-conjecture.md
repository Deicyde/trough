---
declaration: theorem
origin: cited
lean: ErdosHanani.erdos_hanani_packing, ErdosHanani.erdos_hanani_covering
statement: formalized
---

# Erdős–Hanani conjecture

> For integers $2 \leq r < k$, let $m(n, k, r)$ denote the maximum number of $k$-element
> subsets of an $n$-element set such that every $r$-element subset is contained in *at most*
> one of them (a *packing*, also known as a partial Steiner system), and let $M(n, k, r)$
> denote the minimum number of $k$-element subsets such that every $r$-element subset is
> contained in *at least* one of them (a *covering*).
>
> Counting $r$-subsets gives the trivial bounds
>
> $$m(n, k, r) \leq \binom{n}{r}\Big/\binom{k}{r} \leq M(n, k, r),$$
>
> and Erdős and Hanani [ErHa63] conjectured that both are asymptotically sharp:
>
> $$\lim_{n \to \infty} \frac{m(n, k, r)}{\binom{n}{r}/\binom{k}{r}}
>   = \lim_{n \to \infty} \frac{M(n, k, r)}{\binom{n}{r}/\binom{k}{r}} = 1.$$
>
> The conjecture was proved by Rödl [Ro85]; the semi-random method introduced in his proof
> became known as the *Rödl nibble* and was vastly generalised, notably by Frankl–Rödl,
> Pippenger–Spencer and Kahn. Much later Keevash, and subsequently Glock–Kühn–Lo–Osthus,
> proved the existence of exact Steiner systems $S(r, k, n)$ for all sufficiently large $n$
> satisfying the necessary divisibility conditions.
>
> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/R%C3%B6dl_nibble)
> - [ErHa63] P. Erdős and H. Hanani, *On a limit theorem in combinatorial analysis*,
>   Publ. Math. Debrecen **10** (1963), 10–13
> - [Ro85] V. Rödl, *On a packing and covering problem*,
>   European J. Combin. **6** (1985), 69–78

*Quoted from [FormalConjectures/Wikipedia/ErdosHananiConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/ErdosHananiConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 solved. It also has 3 test statements, counted here but not shown.

## `ErdosHanani.erdos_hanani_packing`

Solved: stated here without proof.

> The **Erdős–Hanani conjecture**, packing version, proved by Rödl [Ro85]: for fixed
> $2 \leq r < k$,
>
> $$\lim_{n \to \infty} \frac{m(n, k, r)}{\binom{n}{r}/\binom{k}{r}} = 1.$$

```lean
theorem erdos_hanani_packing (k r : ℕ) (hr : 2 ≤ r) (hk : r < k) :
    Filter.Tendsto
      (fun n => (maxPacking n k r : ℝ) / ((n.choose r : ℝ) / (k.choose r : ℝ)))
      Filter.atTop (nhds 1)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/ErdosHananiConjecture.lean, line 97](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/ErdosHananiConjecture.lean#L97).

## `ErdosHanani.erdos_hanani_covering`

Solved: stated here without proof.

> The **Erdős–Hanani conjecture**, covering version, proved by Rödl [Ro85]: for fixed
> $2 \leq r < k$,
>
> $$\lim_{n \to \infty} \frac{M(n, k, r)}{\binom{n}{r}/\binom{k}{r}} = 1.$$

```lean
theorem erdos_hanani_covering (k r : ℕ) (hr : 2 ≤ r) (hk : r < k) :
    Filter.Tendsto
      (fun n => (minCovering n k r : ℝ) / ((n.choose r : ℝ) / (k.choose r : ℝ)))
      Filter.atTop (nhds 1)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/ErdosHananiConjecture.lean, line 109](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/ErdosHananiConjecture.lean#L109).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/ErdosHananiConjecture.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/ErdosHananiConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/R%C3%B6dl_nibble)
