# Profile identity / reproduction

The masthead is not an AI-generated decorative illustration. It uses the XY trajectory and four measured shooting residuals from ORBITLAB's numerical correction experiment, recorded at revision [eb7848f](https://github.com/begovicy/orbitlab/tree/eb7848f17f0b71761ede5ee41213850f7e36d49e).

The compact input snapshot is [identity-data.json](identity-data.json). The generator uses Python's standard library:

```sh
python tools/render_identity.py
```

Output: `assets/engineering-identity.svg`. The orbit projection uses equal spatial scales. The convergence inset is a logarithmic residual sequence, not a time series or a claim of physical measurement. The numerical report and source revision are linked on the profile. The data are from an idealized Earth–Moon CR3BP simulation.

Design: a restrained dark technical masthead, evidence-first research feature, fewer featured projects, and a complete separate project directory. No fabricated stars, contribution counts, affiliations or certifications.
