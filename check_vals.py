import numpy as np
from .simulation import Simulation as sim
from .geometry import Geometry as geo

class NodeGroup:
    """
    A class to store linearized data of node and group energy.
    """

    Ng = sim.n_group * geo.N

    def __init__(self):
        self.val = np.zeros(sim.n_group * geo.N)

    # --- elementwise multiplication ---
    def __mul__(self, other):
        if isinstance(other, NodeGroup):
            return NodeGroup.from_array(self.val * other.val)
        else:  # scalar
            return NodeGroup.from_array(self.val * other)

    # --- scalar reverse multiplication (e.g. 2 * a) ---
    def __rmul__(self, other):
        return self.__mul__(other)

    # --- elementwise division: a / b ---
    def __truediv__(self, other):
        if isinstance(other, NodeGroup):
            return NodeGroup.from_array(self.val / other.val)
        else:
            return NodeGroup.from_array(self.val / other)

    # --- scalar left-division: 1 / a ---
    def __rtruediv__(self, other):
        # other is scalar
        return NodeGroup.from_array(other / self.val)

    # --- utility for constructing NodeGroup from an existing array ---
    @classmethod
    def from_array(cls, arr):
        obj = cls.__new__(cls)           # bypass __init__
        obj.val = np.array(arr, copy=True)
        return obj


class Node:
    """
    A class to store linearized data of node
    """

    def __init__(self):
        """Initialize"""
        self.val = np.zeros(geo.N)

class XS:
    """
    A class to store XS data
    """

    def __init__(self):
        """Initialize"""
        self.D = NodeGroup()
        self.sigr = NodeGroup()
        self.nuf = NodeGroup()
        self.sigs = np.empty(sim.n_group, dtype=NodeGroup)

    def set_initial_xs(self):
        """ set XS """
        i = 0
        for g in range(sim.n_group):
            for n in range(geo.N):
                self.D[i] = 1. / (3. * )
                i += 1






    


def check_region(regs, name):
    """Validate geometry division."""

    # Convert input to numpy array
    try:
        regs = np.asarray(regs, dtype=float)
    except Exception:
        raise TypeError(f"{name} must be convertible to a numeric numpy array")

    # Need at least 2 points to form 1 interval
    if len(regs) < 2:
        raise ValueError(f"{name} must contain at least two entries to define regions")

    return regs


def check_division(divs, regs, name):
    """
    Validate geometry division.
    """

    # Convert division counts to integer array
    try:
        divs = np.asarray(divs, dtype=int)
    except Exception:
        raise TypeError(f"{name} must be convertible to an integer numpy array")

    if np.any(divs <= 0):
        raise ValueError(f"{name} must contain only positive integers")

    # Convert region boundaries
    try:
        regs = np.asarray(regs, dtype=float)
    except Exception:
        raise TypeError(f"{name}: region coordinates must be numeric")

    # Check region count
    if len(regs) - 1 != len(divs):
        raise ValueError(f"{name}: number of divisions must equal number of regions")

    # Compute total number of cells
    N = int(divs.sum())

    # Allocate the output array
    dels = np.empty(N, dtype=float)

    # Fill in each region's uniform cell widths
    index = 0
    for n_div, x0, x1 in zip(divs, regs[:-1], regs[1:]):
        width = (x1 - x0) / n_div
        dels[index:index + n_div] = width
        index += n_div

    return divs, dels, N

# Precompute sorted edges once
x_edges = np.concatenate(([0], np.cumsum(self.xdiv)))
y_edges = np.concatenate(([0], np.cumsum(self.ydiv)))
z_edges = np.concatenate(([0], np.cumsum(self.zdiv)))

def find_idx(edges, x):
    return np.clip(
        np.searchsorted(edges, x, side='right') - 1,
        0,
        len(edges) - 1
    )