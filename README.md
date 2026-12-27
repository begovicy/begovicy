![Begovic · Data quality and software verification](assets/begovic.svg)

[Türkçe](README.tr.md)  ·  [22 projects](docs/projects.md)  ·  [Test results](verification/cli-checks.md)  ·  [About the orbit](docs/profile-design.md)

I build tools that catch bad data, slow frames and unexpected file changes. I’m based in Istanbul and open to remote junior software development, QA automation and freelance work.

## How fast is too fast for docking?

At **40 cm/s**, a simulated spacecraft meets the speed limit at 120 metres but exceeds it at 60. In [ORBIT](https://github.com/begovicy/begovic-orbit), I use Rust to check a neural controller across a range of initial positions and velocities, including the time between samples.

[Try three cases](docs/orbit.md) · [Rust calculation](https://github.com/begovicy/begovic-orbit/blob/main/src/numeric.rs#L487-L494) · [Reproduction limits](https://github.com/begovicy/begovic-orbit/blob/main/REPRODUCE.md)

**12 of 40 seconds** covered locally under the model assumptions. The remaining 28 seconds are unresolved. Independent numerical review is pending. The public Layer 9 snapshot alone cannot reproduce the 12-second result.

## Tools you can run locally

| Project | What it checks | Example |
| :--- | :--- | :--- |
| [Frameaudit](https://github.com/begovicy/frameaudit) | Flags a frame-time regression. In the fixture, p99 rose from 10.00 to 29.65 ms. | [Run the test](verification/cli-checks.md#reproduce-a-detected-regression) |
| [Reprostamp](https://github.com/begovicy/reprostamp) | Compares file hashes before and after an experiment. | [Report](https://github.com/begovicy/reprostamp/blob/main/docs/visual-report.png) |
| [Signalprobe](https://github.com/begovicy/signalprobe) | Checks multiple HTTP endpoints and returns ordered JSON. | [Report](https://github.com/begovicy/signalprobe/blob/main/docs/visual-report.png) |
| [Stok Atölye](https://github.com/begovicy/stok-atolye) | Tracks stock movements and exports CSV backups. | [Demo](https://github.com/begovicy/stok-atolye/blob/main/docs/demo.gif) |

**59 local tests passed** on Windows across three tools on 26 December 2026.

[Live status of 18 test workflows](docs/projects.md)

[Frameaudit · 26](verification/cli-checks.md) · [Reprostamp · 17](verification/cli-checks.md) · [Signalprobe · 16](verification/cli-checks.md) · [Research archive](https://github.com/begovicy/research-records/blob/main/studies/README.md)

I use AI tools for development and testing. For a project enquiry, [message me on LinkedIn](https://www.linkedin.com/in/emirkantekin/).
