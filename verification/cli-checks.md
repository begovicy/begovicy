# Local test report for three command-line tools

The 26 December 2026 run passed **59 tests across three clean checkouts** on Windows. The results below apply to the linked revisions. Hosted CI and other platforms may differ.

| Project and revision | Runtime | Command | Passed |
| --- | --- | --- | ---: |
| [reprostamp · 304c726](https://github.com/begovicy/reprostamp/tree/304c726f6516fd0e857563b85cb5b381c3cf6b98) | Python 3.11.9 | `python -m unittest -v` | 17 |
| [frameaudit · 4fb7d7c](https://github.com/begovicy/frameaudit/tree/4fb7d7c23a16adf533fb025084828c0d5f830b33) | Python 3.11.9 | `python -m unittest -v` | 26 |
| [signalprobe · 6e97052](https://github.com/begovicy/signalprobe/tree/6e97052d0209ca3ab16154bd20034bb9d77524e1) | Node.js 20.20.2 | `node --test` | 16 |

## Reproduce a detected regression

Run this command from the linked Frameaudit checkout.

```sh
python frameaudit.py examples/candidate.csv --baseline examples/baseline.csv --max-p99-regression-pct 10
```

The example models a slower build. Its 99th percentile frame time increased from 10.00 ms to 29.65 ms. The tool reported a 196.5% increase, rejected the 10% threshold and exited with code 1 as expected. The fixture contains fewer than 1,000 frames, so the example demonstrates the decision rule only.

## Test cases

<details>
<summary>reprostamp · 17 passing tests</summary>

- `test_integrity.IntegrityTests.test_atomic_no_overwrite`
- `test_integrity.IntegrityTests.test_directory_not_regular`
- `test_integrity.IntegrityTests.test_duplicate_json_key`
- `test_integrity.IntegrityTests.test_manifest_validation`
- `test_integrity.IntegrityTests.test_roundtrip`
- `test_moves.MoveTests.test_never_matches_modified_or_different_size`
- `test_moves.MoveTests.test_unique_and_ambiguous`
- `test_reprostamp.ManifestTests.test_changes`
- `test_reprostamp.ManifestTests.test_manifest_inside_root`
- `test_reprostamp.ManifestTests.test_reject_unsupported`
- `test_reprostamp.ManifestTests.test_stable_order_and_hash`
- `test_reprostamp.ManifestTests.test_symlinks_rejected`
- `test_summary.SummaryTests.test_exact_byte_changes`
- `test_windows_stat.WindowsStatTests.test_consistent_within_each_api`
- `test_windows_stat.WindowsStatTests.test_cross_api_ctime_difference`
- `test_windows_stat.WindowsStatTests.test_edited_existing_file`
- `test_windows_stat.WindowsStatTests.test_posix_ctime_difference_rejected`

</details>

<details>
<summary>frameaudit · 26 passing tests</summary>

- `test_frameaudit.FrameTests.test_budget_gate_all_budgets`
- `test_frameaudit.FrameTests.test_budget_regression_gate`
- `test_frameaudit.FrameTests.test_constant`
- `test_frameaudit.FrameTests.test_csv`
- `test_frameaudit.FrameTests.test_episode_output_bounded`
- `test_frameaudit.FrameTests.test_episode_ranking_and_timeline`
- `test_frameaudit.FrameTests.test_invalid`
- `test_frameaudit.FrameTests.test_percentile`
- `test_frameaudit.FrameTests.test_stutter`
- `test_frameaudit.FrameTests.test_unrepresentable_timing_rejected`
- `test_regression.RegressionTests.test_budget_mismatch`
- `test_regression.RegressionTests.test_cli_gate_and_report`
- `test_regression.RegressionTests.test_digest_order`
- `test_regression.RegressionTests.test_episodes`
- `test_regression.RegressionTests.test_equal_budget_not_over`
- `test_regression.RegressionTests.test_gate_boundary`
- `test_regression.RegressionTests.test_gate_direction`
- `test_regression.RegressionTests.test_gate_improvement`
- `test_regression.RegressionTests.test_invalid_budget`
- `test_regression.RegressionTests.test_invalid_gate`
- `test_regression.RegressionTests.test_mad_and_duration`
- `test_regression.RegressionTests.test_no_baseline_gate`
- `test_regression.RegressionTests.test_units_and_invalid_csv`
- `test_timeline.TimelineTests.test_bins_cover_capture_exactly`
- `test_timeline.TimelineTests.test_no_empty_bins_and_bounds`
- `test_timeline.TimelineTests.test_report_cli_and_no_overwrite`

</details>

<details>
<summary>signalprobe · 16 passing tests</summary>

- `HTTP success and failure`
- `bounded timeout`
- `retry recovery`
- `preserves result order`
- `rejects invalid URL or concurrency`
- `error budget at boundary`
- `failed requests do not enter successful latency`
- `no successful observations cannot satisfy latency objective`
- `p95 nearest rank and regression`
- `availability precision`
- `invalid objective and sample`
- `bounded observations on local server`
- `invalid observation bounds rejected before network`
- `failure episodes report recovery without inventing observations`
- `rolling windows retain observed failure and latency information`
- `bounded full windows, no partial or invented observations`

</details>

[Project directory](../docs/projects.md) · [Profile](../README.md)
