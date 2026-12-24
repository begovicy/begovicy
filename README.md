<a href="https://github.com/begovicy"><img src="assets/engineering-identity.svg" width="100%" alt="BEGOVIC — independent open-source engineering, science and useful software"></a>

Independent open-source work from Türkiye, with a focus on scientific computing, engineering and local-first products. Inspect the source, reproduce the results or download a working application.

[Türkçe](README.tr.md) · [Projects](#project-directory) · [Research and results](#research-and-results) · [Releases](#release-and-test-status) · [All repositories](https://github.com/begovicy?tab=repositories)

## Selected products

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/begovicy/fieldwork"><img src="https://raw.githubusercontent.com/begovicy/fieldwork/main/docs/explorer-demo.gif" alt="Fieldwork running a real local SQL analysis" width="100%"></a>
      <h3><a href="https://github.com/begovicy/fieldwork">Fieldwork</a></h3>
      Explore CSV files visually without SQL, filter and summarize records, create charts, download results, or build reproducible analyses. Runs entirely on your computer.
      <p><a href="https://github.com/begovicy/fieldwork#start">Get started</a> · <a href="https://github.com/begovicy/fieldwork/blob/main/examples/community-energy.zip">Example analysis</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/begovicy/orbitlab"><img src="https://raw.githubusercontent.com/begovicy/orbitlab/main/assets/workbench.png" alt="Orbitlab showing the trajectory and numerical error plots of an actual integration" width="100%"></a>
      <h3><a href="https://github.com/begovicy/orbitlab">Orbitlab</a></h3>
      Explore orbital dynamics, compare numerical integrators against an analytical reference, and inspect the trajectory and error at any sampled time.
      <p><a href="https://github.com/begovicy/orbitlab#interactive-browser-workbench">Get started</a> · <a href="https://github.com/begovicy/orbitlab/blob/main/assets/demo.mp4">Simulation video</a></p>
    </td>
  </tr>
</table>

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/begovicy/file-twin"><img src="https://raw.githubusercontent.com/begovicy/file-twin/main/docs/desktop-review.png" alt="File Twin desktop application showing matching files from a generated sample archive" width="100%"></a>
      <h3><a href="https://github.com/begovicy/file-twin">File Twin</a></h3>
      A read-only desktop file explorer that identifies matching file contents, provides searchable results and exports reports.
      <p><a href="https://github.com/begovicy/file-twin/releases/tag/v0.5.0">Windows download</a> · <a href="https://github.com/begovicy/file-twin#command-line-windows-linux-macos">Command line</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/begovicy/caption-workbench"><img src="https://raw.githubusercontent.com/begovicy/caption-workbench/main/docs/studio-demo.gif" alt="Caption Workbench running locally with subtitle timing and editing controls" width="100%"></a>
      <h3><a href="https://github.com/begovicy/caption-workbench">Caption Workbench</a></h3>
      Edit and synchronize subtitles with local media, inspect timing and readability, and export SRT or WebVTT without uploading files.
      <p><a href="https://github.com/begovicy/caption-workbench#start">Get started</a> · <a href="https://github.com/begovicy/caption-workbench/blob/main/docs/mobile.png">Mobile layout</a></p>
    </td>
  </tr>
</table>

### [Hane — everyday budgeting in Türkiye](https://github.com/begovicy/hane)

[![Hane, running with fabricated Turkish household budget data](https://raw.githubusercontent.com/begovicy/hane/main/docs/cashflow-demo.gif)](https://github.com/begovicy/hane)

A Turkish-language offline household ledger for income, bills, installment plans, recurring payments and upcoming expenses. Open locally, no registration or bank connection required. [Download](https://github.com/begovicy/hane/releases/tag/v0.5.0) · [Mobile layout](https://github.com/begovicy/hane/blob/main/docs/hane-mobile.png)

### [Belge — local PDF workspace](https://github.com/begovicy/belge)

[![Actual Belge browser workflow: assemble, reorder, rotate and duplicate PDF pages](https://raw.githubusercontent.com/begovicy/belge/main/docs/demo.gif)](https://github.com/begovicy/belge)

Visual PDF assembly with light/dark themes, adjustable thumbnails, ordered page ranges, keyboard navigation and local export. [Download and setup](https://github.com/begovicy/belge/releases/tag/v0.4.0) · [Video](https://github.com/begovicy/belge/blob/main/docs/demo.mp4)

### [Stok Atölye — local inventory planning](https://github.com/begovicy/stok-atolye)

[![Actual inventory movements, stock thresholds and replenishment planning](https://raw.githubusercontent.com/begovicy/stok-atolye/main/docs/demo.gif)](https://github.com/begovicy/stok-atolye)

Turkish local-first inventory workbench with validated movement history, reorder targets and portable backups. [Video](https://github.com/begovicy/stok-atolye/blob/main/docs/demo.mp4) · [Source and instructions](https://github.com/begovicy/stok-atolye)

All seven applications run locally. The walkthroughs are assembled from real browser or simulation captures using generated sample inputs; they do not represent deployed customer data.

## Research and results

### Orbitlab — spatial three-body dynamics

[![Computed Earth–Moon and Saturn–Titan periodic orbit projections](https://raw.githubusercontent.com/begovicy/orbitlab/main/docs/cr3bp-catalog.svg)](https://github.com/begovicy/orbitlab/blob/main/docs/cr3bp.md)

Version 0.4 adds adaptive six-state propagation and 36-component variational equations. Two periodic orbit records from the published NASA/JPL API examples are reproduced with normalized position closure errors of 4.26 × 10⁻¹⁰ and 2.39 × 10⁻¹². These are numerical closure diagnostics in an idealized model, not spacecraft navigation accuracy or NASA validation.

[Research method and reproduction](https://github.com/begovicy/orbitlab/blob/main/docs/cr3bp.md) · [Release 0.4.0](https://github.com/begovicy/orbitlab/releases/tag/v0.4.0)

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/begovicy/planar-estimation"><img src="https://raw.githubusercontent.com/begovicy/planar-estimation/main/docs/replay.svg" alt="Comparison of simulated truth, Kalman filter, gated filter and offline smoother" width="100%"></a>
      <h3><a href="https://github.com/begovicy/planar-estimation">State estimation</a></h3>
      Recover position and velocity from noisy or incomplete sensor logs. Compare estimates against a known synthetic trajectory.
      <p><a href="https://github.com/begovicy/planar-estimation/blob/main/examples/noisy-replay.csv">Input data</a> · <a href="https://github.com/begovicy/planar-estimation/blob/main/examples/estimated-replay.csv">Output</a> · <a href="https://github.com/begovicy/planar-estimation/tree/main/benchmarks">Benchmarks</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/begovicy/prometheus-thermal"><img src="https://raw.githubusercontent.com/begovicy/prometheus-thermal/main/assets/demo.gif" alt="Computed temperature evolution across layers of a material" width="100%"></a>
      <h3><a href="https://github.com/begovicy/prometheus-thermal">Thermal modeling</a></h3>
      Model heat transport through layered materials using a conservative finite-volume method. Inspect energy balance and numerical convergence.
      <p><a href="https://github.com/begovicy/prometheus-thermal/blob/main/docs/numerics.md">Method</a> · <a href="https://github.com/begovicy/prometheus-thermal/tree/main/benchmarks">Benchmarks</a> · <a href="https://github.com/begovicy/prometheus-thermal/blob/main/assets/demo.mp4">Video</a></p>
    </td>
  </tr>
</table>

### Reproducible numerical results

| Experiment | Result | Reproduce |
| :--- | :--- | :--- |
| Orbital integration | At 1,024 steps over one normalized elliptic period (e = 0.3), RK4 maximum position error was 1.60 × 10⁻⁹; observed convergence order was 4.07. | [Method and benchmark](https://github.com/begovicy/orbitlab#validation-results) |
| State estimation | Over 64 synthetic trials with outliers and missing observations, median position RMSE was 2.274 without gating, 1.024 with gating and 0.438 with offline smoothing. | [Experiment and limitations](https://github.com/begovicy/planar-estimation#numerical-experiments) |

These are local, idealized numerical experiments, not measurements from deployed robots, spacecraft or clinical studies. The smoother uses future observations; gating slightly worsened the clean-data experiment. Independent validation is still needed.

## Project directory

### Scientific computing

| Project | What it does |
| :--- | :--- |
| [Orbitlab](https://github.com/begovicy/orbitlab) | Compare two-body integrators; propagate spatial restricted three-body catalog orbits and analyze variational dynamics. |
| [Prometheus Thermal](https://github.com/begovicy/prometheus-thermal) | Solve one-dimensional heat conduction in layered materials. |
| [Genesis Survival](https://github.com/begovicy/genesis-survival) | Estimate survival curves and restricted mean survival time from right-censored data. Research use only. |
| [Planar Estimation](https://github.com/begovicy/planar-estimation) | Estimate state from irregular, noisy position observations and export uncertainty. |

### Electronics and engineering

| Project | What it does |
| :--- | :--- |
| [Circuit Lab](https://github.com/begovicy/circuit-lab) | Analyze linear DC circuits, verify conservation laws and compare component values. [Computed example](https://github.com/begovicy/circuit-lab/blob/main/docs/divider.svg). |

### Water and environmental engineering

| Project | What it does |
| :--- | :--- |
| [Rainwater Balance](https://github.com/begovicy/rainwater-balance) | Compare non-potable water storage options against daily rainfall, demand and stress scenarios. [Computed example](https://github.com/begovicy/rainwater-balance/blob/main/docs/capacity.svg). |

### Data and research infrastructure

| Project | What it does |
| :--- | :--- |
| [Fieldwork](https://github.com/begovicy/fieldwork) | Explore CSV data with visual summaries, charts, SQL and local exports. |
| [Meridian](https://github.com/begovicy/meridian-lab) | Execute experiment workflows, record artifact hashes and check repeatability. |
| [Evaldelta](https://github.com/begovicy/evaldelta) | Compare paired model scores with bootstrap uncertainty estimates. |
| [Reprostamp](https://github.com/begovicy/reprostamp) | Create and verify SHA-256 file manifests. |

### Everyday tools

| Project | What it does |
| :--- | :--- |
| [File Twin](https://github.com/begovicy/file-twin) | Find matching files without deleting anything; review local HTML or JSON reports. [Desktop application](https://github.com/begovicy/file-twin/blob/main/docs/desktop-review.png) · [Download](https://github.com/begovicy/file-twin/releases/tag/v0.5.0). |
| [Caption Workbench](https://github.com/begovicy/caption-workbench) | Edit captions, synchronize media and publish captioned MP4 offline. |
| [Hane](https://github.com/begovicy/hane) | Turkish household budgeting, recurring bills, installment schedules and payment outlook. |
| [Belge](https://github.com/begovicy/belge) | Local Turkish PDF page organizer and export. |
| [Stok Atölye](https://github.com/begovicy/stok-atolye) | Local inventory, stock movements and replenishment planning. |

### Software engineering

| Project | What it does |
| :--- | :--- |
| [Frameaudit](https://github.com/begovicy/frameaudit) | Diagnose frame pacing and compare performance captures. |
| [Signalprobe](https://github.com/begovicy/signalprobe) | Observe HTTP availability, latency and error budgets. |
| [Envshape](https://github.com/begovicy/envshape) | Validate environment configuration without exposing secret values. |

## Release and test status

Public release history, source and automated test runs. Some cross-platform checks have not passed or finished; consult the current runs before adopting a release. All listed software is currently early-stage.

| Project | Releases | CI |
| :--- | :---: | :---: |
| [fieldwork](https://github.com/begovicy/fieldwork) | [Versions](https://github.com/begovicy/fieldwork/releases) | [Runs](https://github.com/begovicy/fieldwork/actions) |
| [orbitlab](https://github.com/begovicy/orbitlab) | [Versions](https://github.com/begovicy/orbitlab/releases) | [Runs](https://github.com/begovicy/orbitlab/actions) |
| [meridian-lab](https://github.com/begovicy/meridian-lab) | [Versions](https://github.com/begovicy/meridian-lab/releases) | [Runs](https://github.com/begovicy/meridian-lab/actions) |
| [planar-estimation](https://github.com/begovicy/planar-estimation) | [Versions](https://github.com/begovicy/planar-estimation/releases) | [Runs](https://github.com/begovicy/planar-estimation/actions) |
| [prometheus-thermal](https://github.com/begovicy/prometheus-thermal) | [Versions](https://github.com/begovicy/prometheus-thermal/releases) | [Runs](https://github.com/begovicy/prometheus-thermal/actions) |
| [genesis-survival](https://github.com/begovicy/genesis-survival) | [Versions](https://github.com/begovicy/genesis-survival/releases) | [Runs](https://github.com/begovicy/genesis-survival/actions) |
| [evaldelta](https://github.com/begovicy/evaldelta) | [Versions](https://github.com/begovicy/evaldelta/releases) | [Runs](https://github.com/begovicy/evaldelta/actions) |
| [frameaudit](https://github.com/begovicy/frameaudit) | [Versions](https://github.com/begovicy/frameaudit/releases) | [Runs](https://github.com/begovicy/frameaudit/actions) |
| [reprostamp](https://github.com/begovicy/reprostamp) | [Versions](https://github.com/begovicy/reprostamp/releases) | [Runs](https://github.com/begovicy/reprostamp/actions) |
| [signalprobe](https://github.com/begovicy/signalprobe) | [Versions](https://github.com/begovicy/signalprobe/releases) | [Runs](https://github.com/begovicy/signalprobe/actions) |
| [envshape](https://github.com/begovicy/envshape) | [Versions](https://github.com/begovicy/envshape/releases) | [Runs](https://github.com/begovicy/envshape/actions) |
| [rainwater-balance](https://github.com/begovicy/rainwater-balance) | [Versions](https://github.com/begovicy/rainwater-balance/releases) | [Runs](https://github.com/begovicy/rainwater-balance/actions) |
| [circuit-lab](https://github.com/begovicy/circuit-lab) | [Versions](https://github.com/begovicy/circuit-lab/releases) | [Runs](https://github.com/begovicy/circuit-lab/actions) |
| [file-twin](https://github.com/begovicy/file-twin) | [Versions](https://github.com/begovicy/file-twin/releases) | [Runs](https://github.com/begovicy/file-twin/actions) |
| [caption-workbench](https://github.com/begovicy/caption-workbench) | [Versions](https://github.com/begovicy/caption-workbench/releases) | [Runs](https://github.com/begovicy/caption-workbench/actions) |
| [hane](https://github.com/begovicy/hane) | [Versions](https://github.com/begovicy/hane/releases) | [Runs](https://github.com/begovicy/hane/actions) |
| [belge](https://github.com/begovicy/belge) | [Versions](https://github.com/begovicy/belge/releases) | [Runs](https://github.com/begovicy/belge/actions) |
| [stok-atolye](https://github.com/begovicy/stok-atolye) | [Versions](https://github.com/begovicy/stok-atolye/releases) | CI not yet configured |

## Collaboration

Open to reproducible research, technical feedback and scoped collaborations with developers, students and research groups in Türkiye and internationally. Contributions in English and Turkish are welcome.

[Product quality standards and roadmap](QUALITY.md) · [Latest verification — 365 local tests](verification/2026-12-25.md) · [Contribution guide](CONTRIBUTING.md) · [Propose a collaboration](https://github.com/begovicy/begovicy/issues/new) · [Türkçe proje rehberi](README.tr.md)

## Working principles

Publish working source, documented methods and examples that others can run. Keep limitations visible, use reproducible numerical experiments where possible, and welcome bug reports with minimal reproducible inputs.

All eighteen software projects are MIT-licensed. Current versions are early-stage software and research prototypes; independent reviews and deployment-specific validation remain necessary.

[Profile source and media tools](https://github.com/begovicy/begovicy) · [MIT license](LICENSE)
