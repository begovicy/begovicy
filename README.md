# BEGOVIC

Independent engineering research from Türkiye. Focused on numerical software, verifiable computation and reproducible experiments.

## Focus areas

- Rust systems development
- Continuous-time neural network verification
- Exact rational and interval arithmetic
- Reproducible research and structural auditing

## Featured work

### BEGOVIC ORBIT — research milestone

Rust-based continuous-time verification research on the ARCH-COMP spacecraft docking benchmark.

| Recorded result | Value |
| :--- | ---: |
| Conditional coverage of original initial set, 0–9 s | 100% |
| SAFE leaves | 22,832 |
| Unresolved leaves at 9 s | 0 |
| Warm checkpoint reuse speedup (64-leaf partial Layer 10 pilot) | 8.87× |

The timing comparison is against the project's full recurrent replay path on the same pilot; including the t=9 s cache loading gives 2.75×. The full 40-second horizon and independent numerical audit remain incomplete. Not a physical flight-safety certification.

[Source snapshot and evidence](https://github.com/begovicy/begovic-orbit) · [Reproduction instructions](https://github.com/begovicy/begovic-orbit/blob/main/REPRODUCE.md). The complete checkpoint archive remains local; a fresh checkout compiles but does not reproduce the full numerical result.

### [research-records](https://github.com/begovicy/research-records)

19 research records, including reproducible experiments, measured prototypes, negative findings and audit logs.

[Research catalogue](https://github.com/begovicy/research-records/blob/main/studies/README.md) · [Evidence](https://github.com/begovicy/research-records/blob/main/docs/RESEARCH.md)

## Verification principles

SHA-256 manifests · exact volume closure using `BigRational` · negative corruption tests · explicit assumptions and limitations.

Structural checks and local numerical experiments are distinct from independent proof review and deployment validation.

[Other engineering projects](docs/projects.md) · [Research quality roadmap](QUALITY.md)
