# Media reproduction

The cover art is schematic, not a result plot. The three animated demonstrations are computed from the existing public project implementations: ORBITLAB, GENESIS SURVIVAL and PROMETHEUS THERMAL. The latter two use illustrative or fabricated data. No real patient data is used.

Use a parent directory containing the nine project checkouts and the profile repository named begovicy. Python 3.10+, Pillow and FFmpeg with libx264 support are needed. The script uses Windows Segoe UI and Consolas fonts; change FONTDIR and font names for other operating systems. From the profile repository:

```sh
python tools/render_media.py
```

This regenerates cover PNGs in each project and profile, plus the three GIFs, MP4 videos and final still images. The generation tool is not required to run any of the research projects. Reproduction depends on the versions of the sibling projects and the rendering environment. Each video uses the same frames as its GIF. Videos are linked rather than relying on custom iframe or JavaScript embedding, which GitHub Markdown does not generally support.
