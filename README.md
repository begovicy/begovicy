<a href="https://github.com/begovicy/orbitlab/blob/eb7848f17f0b71761ede5ee41213850f7e36d49e/docs/shooting.md"><img src="assets/engineering-identity.svg" width="100%" alt="BEGOVIC — Open systems, measurable results. Computed Earth–Moon orbit and numerical convergence."></a>

Independent open-source engineering from Türkiye. I build numerical methods, optimization engines and practical software with inspectable implementations and reproducible evidence.

[**Research and experiments**](#research-and-experiments) · [**Engineering systems**](#engineering-systems) · [**All projects**](docs/projects.md) · [**Türkçe**](README.tr.md)

## Research and experiments

### 01 — ORBITLAB / computational astrodynamics

<a href="https://github.com/begovicy/orbitlab/blob/eb7848f17f0b71761ede5ee41213850f7e36d49e/docs/shooting.md"><img src="https://raw.githubusercontent.com/begovicy/orbitlab/eb7848f17f0b71761ede5ee41213850f7e36d49e/docs/shooting.gif" width="100%" alt="Computed halo orbit correction and residual convergence"></a>

Spatial restricted three-body dynamics, variational equations and differential correction. A perturbed catalog orbit is corrected using an analytical state-transition matrix and checked using a separately implemented DOP853 / HYBR numerical method.

| Numerical experiment | Result |
| :--- | ---: |
| Full-period position closure, perturbed seed | 3.36 × 10⁻² LU |
| Full-period position closure, corrected orbit | 8.51 × 10⁻¹¹ LU |
| Accepted Newton updates | 3 |
| Local test suite at recorded revision | 44 passed |

[Repository](https://github.com/begovicy/orbitlab) · [Method and limits](https://github.com/begovicy/orbitlab/blob/eb7848f17f0b71761ede5ee41213850f7e36d49e/docs/shooting.md) · [Verification data](https://github.com/begovicy/orbitlab/blob/eb7848f17f0b71761ede5ee41213850f7e36d49e/benchmarks/shooting-verification.json) · [MP4](https://github.com/begovicy/orbitlab/blob/eb7848f17f0b71761ede5ee41213850f7e36d49e/docs/shooting.mp4)

<sub>Idealized CR3BP numerical experiment with a deliberate perturbation of a published JPL catalog example. These values describe closure within a mathematical model, not physical flight accuracy, mission certification or an external endorsement.</sub>

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/begovicy/planar-estimation"><img src="https://raw.githubusercontent.com/begovicy/planar-estimation/main/docs/replay.svg" width="100%" alt="Computed state-estimation comparison"></a>
<h3><a href="https://github.com/begovicy/planar-estimation">02 — State estimation</a></h3>
Kalman filtering, innovation gating and offline RTS smoothing for irregular, noisy measurements.
<p><a href="https://github.com/begovicy/planar-estimation/tree/main/benchmarks">Benchmarks</a> · <a href="https://github.com/begovicy/planar-estimation/blob/main/examples/noisy-replay.csv">Input data</a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/begovicy/prometheus-thermal"><img src="https://raw.githubusercontent.com/begovicy/prometheus-thermal/main/assets/demo.gif" width="100%" alt="Computed thermal diffusion experiment"></a>
<h3><a href="https://github.com/begovicy/prometheus-thermal">03 — Thermal modeling</a></h3>
Conservative finite-volume heat conduction with interface resistance and analytical benchmark cases.
<p><a href="https://github.com/begovicy/prometheus-thermal/blob/main/docs/numerics.md">Method</a> · <a href="https://github.com/begovicy/prometheus-thermal/tree/main/benchmarks">Benchmarks</a></p>
</td>
</tr>
</table>

## Engineering systems

| Domain | Projects |
| :--- | :--- |
| Numerical and physical systems | [Circuit Lab](https://github.com/begovicy/circuit-lab) · [Rainwater Balance](https://github.com/begovicy/rainwater-balance) · [Genesis Survival](https://github.com/begovicy/genesis-survival) |
| Model evaluation and reproducibility | [Evaldelta](https://github.com/begovicy/evaldelta) · [Meridian](https://github.com/begovicy/meridian-lab) · [Reprostamp](https://github.com/begovicy/reprostamp) |
| Reliability and performance | [Frameaudit](https://github.com/begovicy/frameaudit) · [Signalprobe](https://github.com/begovicy/signalprobe) · [Envshape](https://github.com/begovicy/envshape) |
| Local-first products | [Vardiya](https://github.com/begovicy/vardiya) · [Fieldwork](https://github.com/begovicy/fieldwork) · [Hane](https://github.com/begovicy/hane) · [Stok Atölye](https://github.com/begovicy/stok-atolye) · [Belge](https://github.com/begovicy/belge) · [File Twin](https://github.com/begovicy/file-twin) · [Caption Workbench](https://github.com/begovicy/caption-workbench) |

## Open research standard

- Publish the model, assumptions, source code and failure conditions.
- Compare numerical results with reference methods where possible; distinguish synthetic experiments from observations.
- Publish raw data, test commands and reproducible media instead of decorative claims.
- Treat local tests, hosted CI, external review and production deployment as distinct evidence.

Current projects are early-stage software and research prototypes. No safety-critical certification is claimed.

[Full directory and verification links](docs/projects.md) · [Contribution guide](CONTRIBUTING.md) · [Profile visual reproduction](docs/profile-design.md)

[Quality roadmap](QUALITY.md) | [Previous portfolio verification, 24 Dec 2026](verification/2026-12-24.md) | [Previous portfolio verification, 25 Dec 2026](verification/2026-12-25.md) | [Previous profile and release links](https://github.com/begovicy/begovicy/blob/b7fe475/README.md)
