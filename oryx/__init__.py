import time

from .material import Material
from .geometry import Geometry, Assembly, Planar, Core
from .simulation import Simulation as sim
from .fdm import criticality

__all__ = ["Material", "Geometry", "run", "set_number_groups", 
          "Assembly", "Planar", "Core", "set_geometry"]

def set_number_groups(n_group: int):
    """
    Set the number of energy groups.

    Parameters
    ----------
    n : int
        The number of energy groups to set.
    """

    if not isinstance(n_group, int) or n_group < 1:
        raise ValueError("n must be a positive integer")
    sim.n_group = n_group

def set_geometry(geom: Geometry):
    """
    Set problem geometry.

    Parameters
    ----------
    geom : Geometry object
    """

    if not isinstance(geom, Geometry):
        raise ValueError("geom must be a Geometry object")
    sim.geometry = geom
    sim.geometry.final_setup()

def run():
    """
    Run a simulation.
    """

    start = time.perf_counter()
    
    if (sim.geometry is None):
        raise RuntimeError("oryx Geometry object is not defined. " \
        "Use 'oryx.set_geometry(geom)' to set problem geometry")
    
    print_banner()
    criticality()

    elapsed = time.perf_counter() - start
    print_time("Simulation time : ", elapsed)

def print_time(tag, t):
    if t >= 24 * 60 * 60:
        print("   %s | %.2f days" % (tag, t / 86400))
    elif t >= 3600:
        print("   %s | %.2f hours" % (tag, t / 3600))
    elif t >= 60:
        print("   %s | %.2f minutes" % (tag, t / 60))
    else:
        print("   %s | %.2f seconds" % (tag, t))

def print_banner():
    banner = r"""
         ____  _______  ___  __
        / __ \/ ___/ / / / |/_/
       / /_/ / /  / /_/ />  <  
       \____/_/   \__, /_/|_|  
                 /____/          
    """
    print(banner)
    
