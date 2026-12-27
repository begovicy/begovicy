# ORBIT · How fast is too fast for docking?

Pick a case and predict whether the speed exceeds the limit. Expand each row to check your answer.

Distance is in metres. Speed is in centimetres per second.

`speed limit = 20 + 0.2054 × distance`

<details><summary>120 m · 40 cm/s</summary>

**Within the limit.** 44.648 − 40 = 4.648 cm/s

</details>

<details><summary>60 m · 40 cm/s</summary>

**Over the limit.** 32.324 − 40 = -7.676 cm/s

</details>

<details><summary>60 m · 30 cm/s</summary>

**Within the limit.** 32.324 − 30 = 2.324 cm/s

</details>

A negative margin means the speed exceeds the limit at this instant. These illustrative cases alone say nothing about the whole flight. ORBIT bounds the margin over sets of starting conditions and time intervals. An inconclusive bound leaves the result open.

**12 of 40 seconds** covered locally under the model assumptions. The remaining 28 seconds are unresolved. Independent numerical review is pending. The public Layer 9 snapshot alone cannot reproduce the 12-second result.

[Rust](https://github.com/begovicy/begovic-orbit/blob/main/src/numeric.rs#L487-L494) · [Begovic](../README.md)
