---
declaration: definition
origin: cited
lean: Verifier.knowledgeSoundness, Verifier.knowledgeSoundnessWith
statement: formalized
---

# Knowledge Soundness

A reduction satisfies **(straightline) knowledge soundness** with error $\epsilon \geq 0$ and with respect to input relation $\mathcal{R}_{\mathrm{in}}$ and output relation $\mathcal{R}_{\mathrm{out}}$ if:

- there exists a straightline extractor $E$, such that
- for every input statement $\mathbb{x}_{\text{in}}$, every private-input type and private input of the prover, and every (malicious) prover, all chosen after $E$,
- if the execution with the honest verifier results in a pair $(\mathbb{x}_{\text{out}}, \mathbb{w}_{\text{out}})$,

then the probability that $(\mathbb{x}_{\text{out}}, \mathbb{w}_{\text{out}})$ is valid for $\mathcal{R}_{\mathrm{out}}$ and yet the extractor fails to produce a witness $\mathbb{w}'_{\text{in}}$ such that $(\mathbb{x}_{\text{in}}, \mathbb{w}'_{\text{in}})$ is valid for $\mathcal{R}_{\mathrm{in}}$ is at most $\epsilon$.

Note that the extractor failing outright (it is a partial computation) counts as a win for the adversary: whenever the prover convinces the verifier, the extractor is obliged to succeed and produce a valid witness. (Excluding extractor failure from the bad event would render the definition vacuous, as the always-failing extractor would satisfy it for any verifier.) In contrast, runs in which the protocol execution itself fails (e.g. the verifier aborts) impose no obligation on the extractor, matching the convention for plain soundness.

The same game for one named extractor $E$ is $\mathsf{knowledgeSoundnessWith}$; knowledge soundness is its existential closure over $E$.

## Depends on

- [Type Signature of a Verifier](../part-01/def-verifier.md)
- [Interactive Reduction Execution](../part-01/def-reduction-run.md)
- [Straightline Extractor](def-straightline-extractor.md)

## Lean

Formalized as [`Verifier.knowledgeSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Verifier.knowledgeSoundness), [`Verifier.knowledgeSoundnessWith`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Verifier.knowledgeSoundnessWith).

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 685](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/oracle_reductions/defs.tex#L685)
