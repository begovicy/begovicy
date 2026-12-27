# The orbit in the banner

The gold point marks sample 46 of 129 in an idealized Earth–Moon simulation from [Orbitlab](https://github.com/begovicy/orbitlab/tree/eb7848f17f0b71761ede5ee41213850f7e36d49e). The horizontal and vertical scales are equal. Colour indicates order along the path. The dotted circles are decorative.

The docking controller discussed in [ORBIT](https://github.com/begovicy/begovic-orbit) is a separate experiment.

## Rebuild and check

From this repository, use Python 3.10 or later with the standard library.

```sh
python tools/profile_banner.py
python tools/check_profile.py
```

The generator reads [129 coordinate pairs](identity-data.json) and writes [the SVG banner](../assets/begovic.svg). The older engineering identity graphic can still be generated with `tools/render_identity.py`.
