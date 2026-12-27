![Emirkan Tekin · Python, SQL, Rust · Data validation and QA automation](assets/emirkan-orbit.png)

**[LinkedIn](https://www.linkedin.com/in/emirkantekin/)** · [22 projects](docs/projects.md) · [Test report](verification/cli-checks.md) · [Türkçe](README.tr.md)

I’m Emirkan, a software developer in Istanbul. I build tools that catch data errors and performance regressions. I’m available for **remote junior developer and QA automation roles** and freelance projects.

## What a failing test looks like

In Frameaudit’s sample, the 99th percentile frame time rose from **10.00 ms to 29.65 ms**. That exceeded the 10% limit, so the tool returned a failing exit code. [Run the example](verification/cli-checks.md#reproduce-a-detected-regression)

## Selected projects

**[Frameaudit](https://github.com/begovicy/frameaudit)** · Python<br>
Compare two frame-time logs and fail a build if the slowdown exceeds your limit. [See the regression](verification/cli-checks.md#reproduce-a-detected-regression)

**[Reprostamp](https://github.com/begovicy/reprostamp)** · Python<br>
Record file hashes before an experiment and see which files changed, appeared or disappeared. [Inspect the report](https://github.com/begovicy/reprostamp/blob/main/docs/visual-report.png)

**[Signalprobe](https://github.com/begovicy/signalprobe)** · Node.js<br>
Check several HTTP endpoints and get ordered JSON results for an automation script. [View the checks](https://github.com/begovicy/signalprobe/blob/main/docs/visual-report.png)

**[Stok Atölye](https://github.com/begovicy/stok-atolye)** · Web<br>
Track stock movements, spot low inventory and export a shop's records to CSV. [Watch the demo](https://github.com/begovicy/stok-atolye/blob/main/docs/demo.gif)

**59 local tests passed** on Windows on 26 December 2026. Select a badge for the exact revisions, commands and test cases.

[![frameaudit · 26 tests passed](assets/frameaudit-tests.svg)](verification/cli-checks.md) [![reprostamp · 17 tests passed](assets/reprostamp-tests.svg)](verification/cli-checks.md) [![signalprobe · 16 tests passed](assets/signalprobe-tests.svg)](verification/cli-checks.md)

## Research in Rust

[BEGOVIC ORBIT](https://github.com/begovicy/begovic-orbit) checks a neural controller for a simulated spacecraft docking task. Under the model's numerical assumptions, the run classified **31,829 regions as SAFE through 12 seconds**. That covers 30% of the 40-second time horizon. Independent numerical review is still pending. The public source snapshot lacks the full checkpoint archive needed to reproduce the 12-second run.

[Coverage chart](https://github.com/begovicy/begovic-orbit/blob/main/figures/coverage.svg) · [Reproduction limits](https://github.com/begovicy/begovic-orbit/blob/main/REPRODUCE.md) · [19 research records](https://github.com/begovicy/research-records/blob/main/studies/README.md) · [Orbitlab trajectory data](docs/identity-data.json)

## Work with me

I use AI tools for coding and testing. My projects include sample data and repeatable checks.

Have a recurring CSV check, a flaky API, or a performance regression to investigate? [Send me a short description and the result you need](https://www.linkedin.com/in/emirkantekin/).
