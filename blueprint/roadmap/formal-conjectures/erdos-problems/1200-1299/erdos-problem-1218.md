---
declaration: theorem
origin: cited
lean: Erdos1218.erdos_1218, Erdos1218.erdos_1218.variants.same_first_target
statement: formalized
---

# Erdős Problem 1218

> *References:*
> - [erdosproblems.com/1218](https://www.erdosproblems.com/1218)
> - [EHR65] Erdős, P., Hajnal, A. and Rado, R., *Partition relations for cardinal numbers*.
>   Acta Math. Acad. Sci. Hungar. (1965), 93-196.
> - [ErHa71] Erdős, P. and Hajnal, A., *Unsolved problems in set theory*. Axiomatic Set Theory,
>   Proc. Sympos. Pure Math. XIII Part I (1971), 17-48.
> - [Ko25b] Komjáth, Péter, *The Erdős–Hajnal problem list*. Bull. Symb. Log. (2025), 418-461.

*Quoted from [FormalConjectures/ErdosProblems/1218.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1218.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1218](https://www.erdosproblems.com/1218).

The file states 2 research or textbook statements: 1 open and 1 solved. It also has 5 test statements, counted here but not shown.

## `Erdos1218.erdos_1218`

Open: stated without proof.

> Assume the Generalised Continuum Hypothesis and let $\beta=\omega_{\omega+1}$. Is it true that
>
> $$\aleph_{\beta+1} \not\to (\aleph_\beta,4,\ldots,4)^3$$
>
> (where there are countably infinitely many copies of $4$)?
>
> A problem of Erdős, Hajnal, and Rado. In [ErHa71] Erdős and Hajnal describe this as the only
> problem of this type (concerning generalisations of Ramsey's theorem for cardinal numbers), not
> involving strongly inaccessible cardinals, that remains unsolved assuming GCH. The corrected
> statement agrees with the least instance of the conjecture in [EHR65, p. 131]. Problem 1 in
> Komjáth's update [Ko25b] instead prints the first target as $\aleph_{\beta+1}$; that weaker
> negative relation, also present in the earlier wording of the problem page, is treated below.

```lean
theorem erdos_1218 :
    GCH → ¬ cardinalPartitionRel (ℵ_ (ω_ (ω + 1) + 1)) 3 ω (targets (ℵ_ (ω_ (ω + 1))) 4)
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1218.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1218.lean#L93).

## `Erdos1218.erdos_1218.variants.same_first_target`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000069](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000069).

> With first target $\aleph_{\beta+1}$ instead of $\aleph_\beta$, the negative relation holds in
> ZFC:
>
> $$\aleph_{\beta+1} \not\to (\aleph_{\beta+1},4,4,\ldots)^3.$$
>
> Fix a well-order $\lhd$ of $2^{\aleph_\beta}$ and give a lexicographically ordered triple
> $x\lt y\lt z$ colour $1$ if $y\lhd x$ and $y\lhd z$, and colour $0$ otherwise. No $4$-set has colour
> $1$. A $0$-homogeneous set splits into two lexicographically monotone well-ordered sequences, so it
> has size at most $\aleph_\beta$. Restrict the colouring to $\aleph_{\beta+1}\le 2^{\aleph_\beta}$
> points. So this form of the problem is not open.

```lean
theorem erdos_1218.variants.same_first_target :
    ¬ cardinalPartitionRel (ℵ_ (ω_ (ω + 1) + 1)) 3 ω (targets (ℵ_ (ω_ (ω + 1) + 1)) 4)
```

Category `research solved`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1218.lean, line 109](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1218.lean#L109).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1218.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1218.lean)
- [erdosproblems.com/1218](https://www.erdosproblems.com/1218)
