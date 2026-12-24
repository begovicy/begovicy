<p align="center"><img src="assets/hero.png" width="100%" alt="BEGOVIC — independent open-source research in computation, science and engineering"/></p>

<p align="center"><a href="https://github.com/begovicy?tab=repositories">Repositories</a> &nbsp; / &nbsp; <a href="https://github.com/begovicy/meridian-lab/blob/main/ROADMAP.md">Research roadmap</a> &nbsp; / &nbsp; <a href="#computational-demonstrations">Experiments</a></p>

## Research portfolio

Nine open-source software prototypes in scientific computing, AI evaluation, biostatistics, energy systems and reliable infrastructure. The images below link directly to their public repositories.

| | |
| :---: | :---: |
| [![meridian-lab](assets/meridian-lab.png)](https://github.com/begovicy/meridian-lab) | [![orbitlab](assets/orbitlab.png)](https://github.com/begovicy/orbitlab) |
| [![genesis-survival](assets/genesis-survival.png)](https://github.com/begovicy/genesis-survival) | [![prometheus-thermal](assets/prometheus-thermal.png)](https://github.com/begovicy/prometheus-thermal) |
| [![evaldelta](assets/evaldelta.png)](https://github.com/begovicy/evaldelta) | [![frameaudit](assets/frameaudit.png)](https://github.com/begovicy/frameaudit) |
| [![reprostamp](assets/reprostamp.png)](https://github.com/begovicy/reprostamp) | [![signalprobe](assets/signalprobe.png)](https://github.com/begovicy/signalprobe) |
| [![envshape](assets/envshape.png)](https://github.com/begovicy/envshape) | **Open development**<br>Public source, MIT licenses and documented limitations. |


## What the software looks like when running

### ORBITLAB interactive workbench

[![Actual screenshot of ORBITLAB running in a browser](https://raw.githubusercontent.com/begovicy/orbitlab/main/assets/workbench.png)](https://github.com/begovicy/orbitlab#interactive-browser-workbench)

Run the local application with `python webapp.py`. The screenshot shows an actual completed numerical simulation. [Installation and usage](https://github.com/begovicy/orbitlab#interactive-browser-workbench) · [v0.3.0](https://github.com/begovicy/orbitlab/releases/tag/v0.3.0).

### Command-line tools

The remaining tools currently run through a terminal. Every repository includes an actual captured command output, not a mock-up of a graphical application.

| Project | Actual CLI output |
| --- | --- |
| [orbitlab](https://github.com/begovicy/orbitlab) | [Preview](https://github.com/begovicy/orbitlab/blob/main/assets/cli-preview.png) · [Full output](https://github.com/begovicy/orbitlab/blob/main/assets/cli-output.txt) |
| [evaldelta](https://github.com/begovicy/evaldelta) | [Preview](https://github.com/begovicy/evaldelta/blob/main/assets/cli-preview.png) · [Full output](https://github.com/begovicy/evaldelta/blob/main/assets/cli-output.txt) |
| [frameaudit](https://github.com/begovicy/frameaudit) | [Preview](https://github.com/begovicy/frameaudit/blob/main/assets/cli-preview.png) · [Full output](https://github.com/begovicy/frameaudit/blob/main/assets/cli-output.txt) |
| [genesis-survival](https://github.com/begovicy/genesis-survival) | [Preview](https://github.com/begovicy/genesis-survival/blob/main/assets/cli-preview.png) · [Full output](https://github.com/begovicy/genesis-survival/blob/main/assets/cli-output.txt) |
| [prometheus-thermal](https://github.com/begovicy/prometheus-thermal) | [Preview](https://github.com/begovicy/prometheus-thermal/blob/main/assets/cli-preview.png) · [Full output](https://github.com/begovicy/prometheus-thermal/blob/main/assets/cli-output.txt) |
| [reprostamp](https://github.com/begovicy/reprostamp) | [Preview](https://github.com/begovicy/reprostamp/blob/main/assets/cli-preview.png) · [Full output](https://github.com/begovicy/reprostamp/blob/main/assets/cli-output.txt) |
| [meridian-lab](https://github.com/begovicy/meridian-lab) | [Preview](https://github.com/begovicy/meridian-lab/blob/main/assets/cli-preview.png) · [Full output](https://github.com/begovicy/meridian-lab/blob/main/assets/cli-output.txt) |
| [envshape](https://github.com/begovicy/envshape) | [Preview](https://github.com/begovicy/envshape/blob/main/assets/cli-preview.png) · [Full output](https://github.com/begovicy/envshape/blob/main/assets/cli-output.txt) |
| [signalprobe](https://github.com/begovicy/signalprobe) | [Preview](https://github.com/begovicy/signalprobe/blob/main/assets/cli-preview.png) · [Full output](https://github.com/begovicy/signalprobe/blob/main/assets/cli-output.txt) |

## Computational demonstrations

The animations are generated from the published project implementations. No stock footage or simulated clinical evidence is used.

### Orbital dynamics

[![RK4 orbit trajectory animation](https://raw.githubusercontent.com/begovicy/orbitlab/main/assets/demo.gif)](https://github.com/begovicy/orbitlab/blob/main/assets/demo.mp4)

[Source](https://github.com/begovicy/orbitlab) · [Video](https://github.com/begovicy/orbitlab/blob/main/assets/demo.mp4) · [Numerical verification](https://github.com/begovicy/orbitlab/blob/main/docs/validation.md)

### Heat conduction

[![Layered heat conduction animation](https://raw.githubusercontent.com/begovicy/prometheus-thermal/main/assets/demo.gif)](https://github.com/begovicy/prometheus-thermal/blob/main/assets/demo.mp4)

[Source](https://github.com/begovicy/prometheus-thermal) · [Video](https://github.com/begovicy/prometheus-thermal/blob/main/assets/demo.mp4) · [Numerical method](https://github.com/begovicy/prometheus-thermal/blob/main/docs/numerics.md)

### Survival estimation

[![Kaplan-Meier animation from synthetic cohorts](https://raw.githubusercontent.com/begovicy/genesis-survival/main/assets/demo.gif)](https://github.com/begovicy/genesis-survival/blob/main/assets/demo.mp4)

[Source](https://github.com/begovicy/genesis-survival) · [Video](https://github.com/begovicy/genesis-survival/blob/main/assets/demo.mp4) · [Validation](https://github.com/begovicy/genesis-survival/blob/main/docs/validation.md)

The survival example uses fabricated records and is not clinical evidence. The thermal example uses illustrative material properties. The orbital model is an idealized two-body calculation.

## Shared research infrastructure

```mermaid
flowchart LR
    A["Meridian: plan and execute"] --> B["Domain computation"]
    B --> C["Recorded artifacts"]
    C --> D["Repeat and verify"]
```

The implemented [Meridian–Orbitlab workflow](https://github.com/begovicy/meridian-lab/blob/main/docs/physics-workflow.md) completed three repetitions on one machine with matching declared artifacts. This is local repeatability, not independent scientific replication.

## Open development

All nine software projects publish their implementation, tests and MIT license. Each documents its security boundaries and supports private vulnerability reporting. Current releases are early-stage research prototypes; independent review, production validation and broader platform testing remain outstanding.

The portfolio artwork is schematic. Scientific animation generation is documented in [media reproduction](docs/media.md), with [source code](tools/render_media.py). Contributions and reproducible bug reports are welcome.
