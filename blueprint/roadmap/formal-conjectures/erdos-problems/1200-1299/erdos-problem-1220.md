---
declaration: theorem
origin: cited
lean: Erdos1220.erdos_1220
statement: formalized
---

# Erdős Problem 1220

> *References:*
> - [erdosproblems.com/1220](https://www.erdosproblems.com/1220)
> - [ErHa71] Erdős, Paul and Hajnal, András, Unsolved problems in set theory. Axiomatic Set
>   Theory, Proc. Sympos. Pure Math. XIII Part I (1971), 17-48.
> - [Ko25b] Komjáth, Péter, The Erdős–Hajnal problem list. Bull. Symb. Log. (2025), 418-461.
> - [ShSt87] Shelah, Saharon and Stanley, Lee J., A theorem and some consistency results in
>   partition calculus. Ann. Pure Appl. Logic 36 (1987), 119-152.
> - [PALOMAR-2026-09-26-000001](https://palomar-registry.org/entry?id=PALOMAR-2026-09-26-000001&version=1):
>   a Lean 4 proof, checked by Comparator and registered with the Palomar registry, that the
>   affirmative answer to this problem is not provable in ZFC
>   ([source](https://github.com/jbaelaw/erdos1220-lean/tree/9cb81ffa48ffb766127c7e485ccef77bd4160868)).

*Quoted from [FormalConjectures/ErdosProblems/1220.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1220.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1220](https://www.erdosproblems.com/1220).

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Erdos1220.erdos_1220`

Open: stated without proof.

> Let $\lambda$ be a singular cardinal such that both $\lambda$ and $\mathrm{cf}(\lambda)$ are
> $\aleph_0$-inaccessible. Does $\lambda \to (\lambda, \aleph_1)^2$ hold?
>
> A cardinal $\kappa$ is $\aleph_0$-inaccessible if $\mu^{\aleph_0} < \kappa$ for every cardinal
> $\mu < \kappa$. In the partition relation, colour $0$ asks for a homogeneous set of size
> $\lambda$ and colour $1$ asks for one of size $\aleph_1$.
>
> A problem of Erdős, Hajnal, and Rado [ErHa71], who note that the answer is positive under GCH.
> The affirmative answer is not provable in ZFC: [PALOMAR-2026-09-26-000001] is a Lean 4 proof,
> adapting the forcing of [ShSt87, §3], that some model of ZFC contains such a $\lambda$ with
> $\lambda \not\to (\lambda, \aleph_1)^2$.

```lean
theorem erdos_1220 :
    ∀ lam : Cardinal.{u}, lam.IsSingular →
      (∀ μ < lam, μ ^ ℵ₀ < lam) → (∀ μ < lam.ord.cof, μ ^ ℵ₀ < lam.ord.cof) →
      cardinalPartitionRel lam 2 2 (fun i => if (i : Ordinal) = 0 then lam else ℵ_ 1)
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1220.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1220.lean#L58).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1220.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/1220.lean)
- [erdosproblems.com/1220](https://www.erdosproblems.com/1220)
