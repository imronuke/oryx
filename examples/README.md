# Oryx Examples

This directory contains executable Oryx input scripts, source cross-section
data used while building those inputs, and small helper scripts for formatting
maps or cross-section snippets.

Run examples from the repository root after installing the package:

```bash
python examples/ex2.py
```

From this directory without an editable install, include the repository root on
`PYTHONPATH`:

```bash
PYTHONPATH=.. python ex2.py
```

Each executable input sets global Oryx state, including energy-group count,
assembly dimensions, planar dimensions, geometry, flux, and k-effective. Run
inputs as separate Python processes rather than importing several examples into
one interpreter session.

## Executable Inputs

### `ex2.py`

Small one-group smoke-test problem.

- Energy groups: 1.
- Materials: UO2 fuel and H2O moderator.
- Geometry: one 3 x 3 pin assembly with moderator at the center, one 1 x 1
  planar map, and two axial planes.
- Boundary conditions: reflective on all six sides.
- Use this first when checking that installation and the basic criticality
  solve work.

### `ex2_mg.py`

Compact two-group pin-cell style problem.

- Energy groups: 2.
- Materials: UO2 fuel and H2O moderator.
- Geometry: one 3 x 3 pin assembly with fuel at the center and moderator
  around it, one 1 x 1 planar map, and two axial planes.
- Boundary conditions: reflective on all six sides.
- Useful as a minimal multi-group input.

### `ex.py`

Small two-group heterogeneous core layout.

- Energy groups: 2.
- Materials: UO2 fuel and H2O moderator.
- Geometry: two 3 x 3 assembly designs, two 3 x 3 planar maps, and two axial
  planes. One planar-map position is `None`, so it is omitted from the active
  geometry.
- Boundary conditions: reflective on all six sides.
- Useful for exercising multiple assemblies, multiple planars, and omitted
  assemblies in a compact case.

### `IAEA2D.py`

Two-group IAEA-style 2-D benchmark input.

- Energy groups: 2.
- Materials: three fuel/control compositions (`C1`, `C2`, `C3`) and a
  reflector (`C4`).
- Geometry: 17 x 17 assembly map, 20 x 20 pins per assembly, one axial layer.
  `None` entries define the inactive outside of the core map.
- Boundary conditions: `zero_incoming` on west, east, north, and south;
  reflective on top and bottom.
- Larger than the small examples, but still a single-axial-layer input.

### `IAEA3D.py`

Two-group IAEA-style 3-D benchmark input.

- Energy groups: 2.
- Materials: inner fuel, outer fuel, controlled fuel, reflector, and controlled
  reflector.
- Geometry: 17 x 17 assembly map, 16 x 16 pins per assembly, four planar map
  types, and 18 axial regions. Each axial region has height 20 and five axial
  subdivisions, giving 90 axial diffusion layers.
- Boundary conditions: `zero_incoming` on all six sides.
- This is the largest two-group input in the directory.

### `C5G7_2D.py`

Seven-group C5G7-style 2-D input.

- Energy groups: 7.
- Materials: UO2, three MOX enrichments, fission chamber, guide tube, and
  moderator.
- Geometry: UO2, MOX, and moderator assemblies with 17 x 17 pins per assembly;
  one 3 x 3 planar map; one axial layer.
- Boundary conditions: reflective on west, north, top, and bottom;
  `zero_incoming` on east and south.
- Uses cross-section values corresponding to the tabulated data in
  `C5G7_xs.txt`, but the Python script embeds the values directly.

### `KAIST_3A.py`

Seven-group KAIST 3A-style 2-D input.

- Energy groups: 7.
- Materials: MOX, UO2, burnable-absorber, control-rod, guide-tube, baffle, and
  reflector compositions.
- Geometry: ten 17 x 17 assembly designs, one 5 x 5 planar map, and one axial
  layer.
- Boundary conditions: reflective on west, south, top, and bottom;
  `zero_incoming` on east and north.
- This is the largest seven-group layout in the directory.

## Helper Files

### `C5G7_xs.txt`

Source cross-section table for C5G7-style material data. It contains seven
group data blocks for materials such as UO2, MOX enrichments, fission chamber,
guide tube, and moderator. The executable `C5G7_2D.py` script does not read this
file at runtime; the relevant values are already embedded in Python.

### `convert.py`

Map-formatting helper. It starts from a south-east sector integer map, converts
positive entries to assembly labels such as `A4,` or `A5,`, converts zeroes to
`None,`, reflects the sector to form all four quadrants, and prints an aligned
full-core map snippet. It does not run Oryx or write files.

### `c5g7_preproc.py`

Cross-section-formatting helper. It starts from raw tabulated cross-section and
scattering data, removes unused columns for the Oryx material API, computes
production cross section from fission cross section and nu where needed,
transposes the remaining data into setter-friendly rows, and prints formatted
Python numeric lists. It does not run Oryx or write files.

## Output

Executable inputs call `oryx.run()`. They print the Oryx banner, a criticality
iteration table, assembly-averaged power and flux under
`Assembly-averaged values:`, and `Simulation completed normally.` after
convergence. Reference outputs are not stored in this directory.
