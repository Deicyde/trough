---
declaration: definition
origin: cited
lean: Serializer, Serializer.deserialize_eq_some_iff, Serializer.deserialize_eq_none_iff, Serializer.deserialize_append_eq_none, NonInteractiveArgument.serialize, NonInteractiveArgument.serialize_run, NonInteractiveArgument.serialize_completeness_iff
statement: formalized
---

# NARG byte serialization

Let $T$ be a typed NARG-string space, and $B=\{0,1\}^8$ the byte alphabet. A canonical byte serializer consists of executable functions $\mathsf{ser}:T\to B^*$ and $\mathsf{parse}:B^*\to T\cup\{\bot\}$, with

$$
\mathsf{parse}(\mathsf{ser}(t))=t,\qquad
\mathsf{parse}(b)=t\ \Longrightarrow\ \mathsf{ser}(t)=b.
$$

Its encodings are prefix-free: $\mathsf{ser}(t)\mathbin\Vert s=\mathsf{ser}(t')$ implies $|s|=0$. Thus every nonempty suffix after a complete encoding causes rejection, including one that might otherwise encode a different value. The typed NARG-string space includes every required validity condition, such as subgroup membership or a canonical integer range. The serializer converts typed NARG strings to bytes and parses them back. It is separate from the codec, which encodes protocol messages into sponge units and decodes sponge output into verifier messages. Verifier messages are reconstructed rather than serialized in the NARG string.

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Formalized as [`Serializer`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Serializer), [`Serializer.deserialize_eq_some_iff`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Serializer.deserialize_eq_some_iff), [`Serializer.deserialize_eq_none_iff`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Serializer.deserialize_eq_none_iff), [`Serializer.deserialize_append_eq_none`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Serializer.deserialize_append_eq_none), [`NonInteractiveArgument.serialize`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/NonInteractiveArgument.serialize), [`NonInteractiveArgument.serialize_run`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/NonInteractiveArgument.serialize_run), [`NonInteractiveArgument.serialize_completeness_iff`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/NonInteractiveArgument.serialize_completeness_iff).

## Sources

- [ArkLib blueprint: oracle_reductions/fiat_shamir.tex, line 7](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/fiat_shamir.tex#L7)
