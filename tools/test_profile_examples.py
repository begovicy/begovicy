"""Run with python tools/test_profile_examples.py."""
import unittest
from pathlib import Path

from orbit_examples import check_examples


class ProfileExamples(unittest.TestCase):
    def test_bilingual_answers(self):
        for suffix, old, new in [
            ("", "0.2054", "0.0254"),
            (".tr", "0,2054", "0,0254"),
            ("", "20 +", "21 +"),
            ("", "= 4.648", "= 9.999"),
            (".tr", "= 4,648", "= 9,999"),
            ("", "Within the limit.", "Over the limit."),
            (".tr", "32,324 − 40", "33,324 − 40"),
            ("", "60 m · 30", "60 m · 40"),
            ("", "= -7.676", "= 7.676"),
        ]:
            with self.subTest(change=new):
                page = Path(__file__).resolve().parents[1] / f"docs/orbit{suffix}.md"
                content = page.read_text(encoding="utf8")
                check_examples(content, turkish=bool(suffix))
                self.assertIn(old, content)
                with self.assertRaises(ValueError):
                    check_examples(content.replace(old, new, 1), turkish=bool(suffix))


if __name__ == "__main__":
    unittest.main()
