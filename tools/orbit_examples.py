"""Validate each ORBIT answer against its own input pair."""
import re
from decimal import Decimal


def check_examples(markdown, *, turkish):
    blocks = re.findall(
        r"<details>\s*<summary>(.*?)</summary>\s*(.*?)\s*</details>",
        markdown, re.S,
    )
    if len(blocks) != 3 or len(dict(blocks)) != 3:
        raise ValueError("Expected three distinct ORBIT cases")
    answers = dict(blocks)
    for distance, speed in [(120, 40), (60, 40), (60, 30)]:
        title = f"{distance} m · {speed} cm/s"
        limit = 20 + Decimal("0.2054") * distance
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
