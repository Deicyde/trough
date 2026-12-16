---
declaration: definition
origin: cited
lean: OracleSpec.randomOracle
statement: formalized
---

# Random Oracle

A random oracle is implemented as a caching oracle that uses lazy sampling:

- On first query: generates a uniform random response and caches it
- On repeated queries: returns the cached response

## Depends on

- [Oracle Computation](def-oracle-computation.md)
- [Handling Oracle Queries](def-handling-oracle-queries.md)

## Lean

Formalized as [`OracleSpec.randomOracle`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/OracleSpec.randomOracle).

## Sources

- [ArkLib blueprint: vcv/defs.tex, line 108](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/vcv/defs.tex#L108)
