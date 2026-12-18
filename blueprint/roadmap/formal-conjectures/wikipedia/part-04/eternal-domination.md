---
declaration: theorem
origin: cited
lean: EternalDomination.eternal_domination_boxProd
statement: formalized
---

# Eternal domination

> Guards occupy a set $D$ of vertices of a finite graph $G$. An attacker repeatedly picks a vertex
> $v \notin D$. The defender must move one guard from a neighbour $u \in D$ of $v$ to $v$. The set $D$
> is an eternal dominating set if the defender can answer every sequence of attacks. The eternal
> domination number $\gamma_\infty(G)$ is the minimum size of an eternal dominating set.
>
> It is known that $\alpha(G) \le \gamma_\infty(G) \le \theta(G)$, where $\alpha(G)$ is the
> independence number and $\theta(G)$ is the clique cover number [GHH05]. Moreover,
> $\gamma_\infty(G) \le \alpha(G)(\alpha(G) + 1)/2$ [KM07].
>
> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Eternal_dominating_set)
> - [GHH05] Goddard, W., Hedetniemi, S. M. and Hedetniemi, S. T., *Eternal security in graphs*.
>   J. Combin. Math. Combin. Comput. 52 (2005), 169-180.
> - [KM07] Klostermeyer, W. F. and MacGillivray, G., *Eternal security in graphs of fixed
>   independence number*. J. Combin. Math. Combin. Comput. 63 (2007), 97-101.
> - [KM16] Klostermeyer, W. F. and Mynhardt, C. M., *Protecting a graph with mobile guards*.
>   Appl. Anal. Discrete Math. 10 (2016), 1-29.

*Quoted from [FormalConjectures/Wikipedia/EternalDomination.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/EternalDomination.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `EternalDomination.eternal_domination_boxProd`

Open: stated without proof.

> Is $\gamma_\infty(G \mathbin{\square} H) \ge \gamma_\infty(G)\gamma_\infty(H)$ for all finite
> graphs $G$ and $H$? This is the analogue of Vizing's conjecture for eternal domination.
> See also the survey [KM16].

```lean
theorem eternal_domination_boxProd :
    ∀ (V W : Type) [Fintype V] [DecidableEq V] [Fintype W] [DecidableEq W]
      (G : SimpleGraph V) (H : SimpleGraph W),
      eternalDominationNumber G * eternalDominationNumber H ≤
        eternalDominationNumber (G □ H)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/EternalDomination.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/EternalDomination.lean#L84).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/EternalDomination.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/EternalDomination.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Eternal_dominating_set)
