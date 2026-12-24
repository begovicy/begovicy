# BEGOVIC — Product quality program

Goal: 100 substantive open-source projects, useful to people in Türkiye and internationally, with exceptional product design and verifiable engineering. SpaceX is an aspirational benchmark, not a claim of affiliation, equivalent certification, or superiority. 17 public software repositories were verified; the profile is not counted. No empty repositories to inflate the total.

## Release evidence

- Define a real user problem, competing alternatives and a defensible differentiator.
- Design the full workflow, including loading, empty, error, recovery and keyboard states. Use a distinctive visual language per product; motion must support meaning and respect reduced-motion preferences.
- Support Turkish and English where relevant, with locale-aware formats and accessible navigation. CLI libraries need excellent CLI/docs rather than a gratuitous GUI.
- Record architecture, limitations, threat model, dependencies and licenses. Minimize data collection; local-first products remain local unless a new workflow explicitly requires cloud services.
- Verify unit, integration and applicable browser/device tests; measure performance on documented workloads. Never mark an unrun or failing check as passed.
- Publish reproducible source, build/install instructions, release artifacts as appropriate, genuine screenshots, GIF/MP4 demonstrations of actual UI and honest benchmark results. No fake testimonials, metrics or external endorsements.
- Use Figma for interface design; GitHub for source and release evidence; Notion for project decisions; Linear/Airtable for work tracking when applicable; Adobe/Canva for presentation; Vercel/Cloudflare/Supabase/MongoDB for projects that actually need them; Sentry/PostHog only with privacy review and suitable opt-in. Audio/video plugins may support media products, not substitute for real demonstrations. No unnecessary paid services, broad access changes or uploading private data.

## Current portfolio and proposed next substantial work

These are proposed milestones, not completed features or promised delivery dates.

| Repository | Domain | Next substantial milestone |
| --- | --- | --- |
| [belge](https://github.com/begovicy/belge) | PDF / Turkish everyday use | OCR with local opt-in, real resolution-aware preview, install package |
| [hane](https://github.com/begovicy/hane) | Household finance | Encrypted working ledger, reconcile transfers, robust restore and export |
| [caption-workbench](https://github.com/begovicy/caption-workbench) | Media accessibility | Turkish UI, local speech recognition with clear model licenses, visual export |
| [file-twin](https://github.com/begovicy/file-twin) | Desktop file management | Safe review workflow, signed packaging, real-world benchmark |
| [fieldwork](https://github.com/begovicy/fieldwork) | Data analysis | Accessible visual query workspace, dataset lineage, robust import |
| [orbitlab](https://github.com/begovicy/orbitlab) | Orbital dynamics | Mission scenario design, validated numerical reference cases, 3D inspection |
| [prometheus-thermal](https://github.com/begovicy/prometheus-thermal) | Energy research | Multi-dimensional models, boundary tests and visual experiments |
| [genesis-survival](https://github.com/begovicy/genesis-survival) | Research statistics | Uncertainty diagnostics, reproducible public data examples, research-only limitations |
| [planar-estimation](https://github.com/begovicy/planar-estimation) | Robotics estimation | Sensor replay UI and consistency diagnostics |
| [circuit-lab](https://github.com/begovicy/circuit-lab) | Electronics | Schematic editor, solver verification and interactive sweeps |
| [rainwater-balance](https://github.com/begovicy/rainwater-balance) | Water engineering | Scenario comparison and local-data import, no site safety claims |
| [meridian-lab](https://github.com/begovicy/meridian-lab) | Experiment infrastructure | Run graph inspection, lineage reports, reproducibility evidence |
| [evaldelta](https://github.com/begovicy/evaldelta) | AI evaluation | Dataset comparison workbench and statistical diagnostics |
| [reprostamp](https://github.com/begovicy/reprostamp) | Integrity verification | Manifest comparison and portable verification workflow |
| [frameaudit](https://github.com/begovicy/frameaudit) | Performance analysis | Interactive frame timeline and representative traces |
| [signalprobe](https://github.com/begovicy/signalprobe) | Service reliability | Availability dashboard and repeatable local tests |
| [envshape](https://github.com/begovicy/envshape) | Configuration safety | Schema editor and redacted validation diagnostics |

## Quality gate

A project may be labeled an experimental prerelease before all gates pass, but not production-ready. Record evidence for each release; unknown stays unknown. Scientific, financial and safety-related products must explicitly distinguish numerical or synthetic results from real-world validation.
