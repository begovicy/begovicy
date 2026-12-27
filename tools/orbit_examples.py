"""Validate each ORBIT answer against its own input pair."""
import re
from decimal import Decimal


BASE = 20
SLOPE = Decimal("0.2054")


def check_examples(markdown, *, turkish):
    coefficient = str(SLOPE)
    if turkish:
        formula = f"hız sınırı = {BASE} + {coefficient.replace('.', ',')} × mesafe"
    else:
        formula = f"speed limit = {BASE} + {coefficient} × distance"
    if re.findall(r"^`([^`]+)`$", markdown, re.M) != [formula]:
        raise ValueError("Missing or incorrect ORBIT speed-limit formula")

    blocks = re.findall(
        r"<details>\s*<summary>(.*?)</summary>\s*(.*?)\s*</details>",
        markdown, re.S,
    )
    if len(blocks) != 3 or len(dict(blocks)) != 3:
        raise ValueError("Expected three distinct ORBIT cases")
    answers = dict(blocks)
    for distance, speed in [(120, 40), (60, 40), (60, 30)]:
        title = f"{distance} m · {speed} cm/s"
        limit = BASE + SLOPE * distance
        margin = limit - speed
        labels = ("Sınırın altında", "Sınır aşıldı") if turkish else (
            "Within the limit", "Over the limit"
        )
        equation = f"{limit:.3f} − {speed} = {margin:.3f} cm/s"
        if turkish:
            equation = equation.replace(".", ",")
        expected = f"**{labels[int(margin < 0)]}.** {equation}"
        if answers.get(title) != expected:
            raise ValueError(f"Incorrect answer for {title}: expected {expected}")
