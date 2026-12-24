# BEGOVIC

Open-source research software for reproducible computation, numerical modeling and dependable systems. The current portfolio consists of independently runnable experimental tools; the long-term objective is a shared research infrastructure supporting multiple scientific and engineering domains.

## Research software

| Project | Research capability | Current release |
| :--- | :--- | :--- |
| [Meridian](https://github.com/begovicy/meridian-lab) | Local DAG orchestration, experiment repetition and artifact provenance | [0.2.0](https://github.com/begovicy/meridian-lab/releases/tag/v0.2.0) |
| [Orbitlab](https://github.com/begovicy/orbitlab) | Numerical integrators validated against an analytical two-body solution | [0.2.0](https://github.com/begovicy/orbitlab/releases/tag/v0.2.0) |
| [Evaldelta](https://github.com/begovicy/evaldelta) | Paired and clustered bootstrap evaluation of model scores | [0.2.0](https://github.com/begovicy/evaldelta/releases/tag/v0.2.0) |
| [Frameaudit](https://github.com/begovicy/frameaudit) | Frame-time distributions, temporal stutter diagnostics and regression gates | [0.2.0](https://github.com/begovicy/frameaudit/releases/tag/v0.2.0) |

## Shared engineering infrastructure

| Project | Capability |
| :--- | :--- |
| [Reprostamp](https://github.com/begovicy/reprostamp) | Deterministic file manifests, integrity verification and offline diffs |
| [Signalprobe](https://github.com/begovicy/signalprobe) | Bounded synthetic availability measurements and objective gates |
| [Envshape](https://github.com/begovicy/envshape) | Configuration contracts without reporting secret values |

## Reproducible experiments

The [Meridian–Orbitlab integration](https://github.com/begovicy/meridian-lab/blob/main/docs/physics-workflow.md) executes two numerical trajectory calculations, compares their convergence, and repeats the entire workflow in fresh workspaces. The local integration experiment completed three times with matching declared artifact digests. It demonstrates repeatability on one machine, not independent scientific replication.

The [Orbitlab numerical validation protocol](https://github.com/begovicy/orbitlab/blob/main/docs/validation.md) documents the analytical reference, error definitions, and convergence measurements. Raw benchmark results and the implementation are public.

## Research direction

Current work concentrates on reproducibility and dependable computational tools. Planned research directions include computational biology, energy systems, autonomous systems, and scientific machine learning. These are future investigation areas, not completed technologies or claims of discovery.

## Open development

All seven software projects publish their implementation, tests and MIT license. Each repository documents its security boundaries and supports private vulnerability reporting. The current releases are early-stage prototypes; independent review, production validation and broader platform testing remain outstanding.

Issues, reproducible bug reports, methodological criticism and contributions are welcome.
