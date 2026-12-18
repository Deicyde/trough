---
declaration: theorem
origin: cited
lean: ConferenceGraph.conference_graph_exists
statement: formalized
---

# Existence of conference graphs

> A conference graph is a strongly regular graph with parameters $v$, $k = (v-1)/2$,
> $\lambda = (v-5)/4$ and $\mu = (v-1)/4$. If one exists, then $v \equiv 1 \pmod 4$ and $v$ is a
> sum of two squares [BCN89]. The Paley graphs are conference graphs on $q$ vertices for every prime
> power $q \equiv 1 \pmod 4$. It is open whether a conference graph exists for every $v > 1$ that
> satisfies the necessary conditions. A conference graph on $85$ vertices was constructed in 2026
> [Ve26].
>
> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Conference_graph)
> - [BCN89] Brouwer, A. E., Cohen, A. M. and Neumaier, A., *Distance-Regular Graphs*.
>   Springer-Verlag, Berlin, 1989.
> - [BV22] Brouwer, A. E. and Van Maldeghem, H., *Strongly Regular Graphs*, Section 8.2.
>   Cambridge University Press, 2022.
> - [Ve26] Verma, H., *A symmetric conference matrix of order 86*.
>   [arXiv:2610.08893](https://arxiv.org/abs/2610.08893) (2026).

*Quoted from [FormalConjectures/Wikipedia/ConferenceGraph.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/ConferenceGraph.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `ConferenceGraph.conference_graph_exists`

Open: stated without proof.

> Does a conference graph exist for every $v > 1$ with $v \equiv 1 \pmod 4$ such that $v$ is a sum
> of two squares?

```lean
theorem conference_graph_exists :
    ∀ v > 1, v % 4 = 1 → (∃ a b : ℕ, a ^ 2 + b ^ 2 = v) →
      ∃ G : SimpleGraph (Fin v), ∃ _ : DecidableRel G.Adj, IsConferenceGraph G
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/ConferenceGraph.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/ConferenceGraph.lean#L67).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/ConferenceGraph.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/ConferenceGraph.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Conference_graph)
