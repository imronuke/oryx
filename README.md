# Oryx

Oryx is a small Python package for pin-by-pin, multi-group neutron diffusion
calculations on assembly/core layouts. It builds material cross sections,
pin-level assemblies, planar assembly maps, and axial core stacks, then solves a
criticality problem with a finite-difference diffusion matrix.

The current interface is script-oriented: define materials and geometry in
Python, register the geometry with `oryx.set_geometry(...)`, and call
`oryx.run()`.

## Requirements

- Python
- NumPy
- SciPy

## Installation

From the repository root:

```bash
python -m pip install -e .
```

## Quick Start

This one-group example defines a 3 x 3 pin assembly, stacks two identical axial
planes, applies reflective boundary conditions, and runs the criticality solve.

```python
import numpy as np

import oryx

oryx.set_number_groups(n_group=1)

fuel = oryx.Material("UO2")
fuel.set_transport_xs([0.9])
fuel.set_absorption_xs([0.02])
fuel.set_fission_xs([0.1])
fuel.set_production_xs([0.1])
fuel.set_spectrum([1.0])
fuel.set_scattering_xs(np.array([[0.8]]))

moderator = oryx.Material("H2O")
moderator.set_transport_xs([1.1])
moderator.set_absorption_xs([0.002])
moderator.set_fission_xs([0.0])
moderator.set_production_xs([0.0])
moderator.set_spectrum([1.0])
moderator.set_scattering_xs(np.array([[1.2]]))

assembly = oryx.Assembly(nx=3, ny=3, xpitch=3.0, ypitch=3.0)
assembly.set_assembly([
    fuel, fuel,      fuel,
    fuel, moderator, fuel,
    fuel, fuel,      fuel,
])

plane = oryx.Planar(nx=1, ny=1)
plane.set_planar([assembly])

core = oryx.Core()
core.set_core(
    [plane, plane],
    [1.0, 1.0],
    [1, 1],
)

geom = oryx.Geometry(core)
for direction in ("west", "east", "north", "south", "top", "bottom"):
    geom.set_boundary_conditions(direction, "reflective")

oryx.set_geometry(geom)
oryx.run()
```

Run the included version:

```bash
python examples/ex2.py
```

## Model Setup

The public setup flow is:

1. Set the number of energy groups with `oryx.set_number_groups(n_group)`.
2. Create `oryx.Material` instances and set transport, absorption, fission,
   production, fission spectrum, and scattering cross sections.
3. Create one or more `oryx.Assembly` objects and fill each pin map with
   `Material` objects.
4. Create `oryx.Planar` objects and fill each assembly map with assemblies.
   Use `None` for omitted assemblies.
5. Create an `oryx.Core` with axial planar stack, axial heights, and axial
   subdivision counts.
6. Create `oryx.Geometry`, set all six boundary conditions, register it with
   `oryx.set_geometry(geom)`, and call `oryx.run()`.

Boundary condition names are `reflective`, `zero_incoming`, and `zero_flux`.
Directions are `west`, `east`, `north`, `south`, `top`, and `bottom`.

Cross-section vector lengths must match `n_group`; scattering cross sections
must have shape `(n_group, n_group)`. Assemblies share class-level dimensions,
so all assemblies in a run must use the same pin counts and pitches. Planars
similarly share the same assembly-map dimensions.

## Output

`oryx.run()` prints:

- a k-effective convergence table,
- maximum relative flux and fission-source errors per outer iteration,
- assembly-averaged power under `Assembly-averaged values:`,
- assembly-averaged flux by energy group under `Assembly-averaged values:`,
- `Simulation completed normally.` after convergence.

The solver stores the latest global state in `oryx.simulation.Simulation`,
including `keff`, `flux`, and `geometry`.

## Examples

- `examples/ex2.py`: small one-group smoke-test problem.
- `examples/ex.py` and `examples/ex2_mg.py`: compact two-group problems.
- `examples/IAEA2D.py` and `examples/IAEA3D.py`: IAEA-style benchmark inputs.
- `examples/C5G7_2D.py`: C5G7-style seven-group input.
- `examples/KAIST_3A.py`: KAIST 3A-style seven-group input.
- `examples/convert.py` and `examples/c5g7_preproc.py`: helper scripts for
  preparing map and cross-section snippets.

Larger examples can be substantially slower than `examples/ex2.py`.

## Development Notes

There is no automated test suite in the repository yet. After an editable
install, a practical smoke test for solver or setup changes is:

```bash
python examples/ex2.py
```

From a checkout that has not been installed, include the repository root on
`PYTHONPATH`:

```bash
PYTHONPATH=. python examples/ex2.py
```

For numerical changes, compare k-effective, convergence behavior, and
assembly-averaged power/flux against an independently reviewed reference or a
previous trusted run.
