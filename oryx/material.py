import numpy as np
from .simulation import Simulation as sim

class Material:
    """
    A class to store and manipulate oryx material data.
    """

    def __init__(self, name):
        """Initialize with material data."""
        if not isinstance(name, str):
            raise ValueError("name must be a string")
        self.name = name
        self.sigma_tr  = None
        self.sigma_a   = None
        self.sigma_r   = None
        self.D         = None
        self.sigma_s   = None
        self.sigma_f   = None
        self.nusigma_f = None
        self.chi       = None

    def set_transport_xs(self, sigma_tr):
        """Set the transport cross-section per energy group."""
        self.sigma_tr = check_xs(sigma_tr, "transport xs", is_2d=False)
        self.D = 1.0 / (3.0 * self.sigma_tr)

    def set_absorption_xs(self, sigma_a):
        """Set the transport cross-section per energy group."""
        self.sigma_a = check_xs(sigma_a, "transport xs", is_2d=False)
        if self.sigma_s is not None:
            self.sigma_r = calculate_removal(self.sigma_a, self.sigma_s)

    def set_fission_xs(self, sigma_f):
        """Set the fission cross-section per energy group."""
        self.sigma_f = check_xs(sigma_f, "fission xs", is_2d=False)

    def set_production_xs(self, nusigma_f):
        """Set the average number of neutrons per fission per energy group."""
        self.nusigma_f = check_xs(nusigma_f, "production xs", is_2d=False)

    def set_spectrum(self, chi):
        """Set the fission spectrum per energy group."""
        self.chi = check_xs(chi, "fission energy spectrum", is_2d=False)

    def set_scattering_xs(self, scat0):
        """Set the scattering matrix for the material."""
        self.sigma_s = check_xs(scat0, "scattering xs", is_2d=True)
        if self.sigma_a is not None:
            self.sigma_r = calculate_removal(self.sigma_a, self.sigma_s)

    def finalize_xsec(self):
        """Finalize the cross-section data."""
        if self.D.size == 0:
            self.D = 1.0 / (3.0 * self.sigma_tr)
            scatter_out = self.sigma_s.sum(axis=1) - np.diag(self.sigma_s)
            self.sigma_r = self.sigma_a + scatter_out

def calculate_removal(siga, sigs):
    """ Calculate removal xs """
    scatter_out = sigs.sum(axis=1) - np.diag(sigs)
    return siga + scatter_out

def check_xs(sigma, name, is_2d=False):
    """Validate the size and type of a macro cross-section array."""
    # Convert to ndarray if needed
    try:
        sigma = np.asarray(sigma)
    except Exception:
        raise TypeError(f"{name} must be a list or numpy array")

    # Determine expected shape
    expected_shape = (
        (sim.n_group, sim.n_group) if is_2d 
        else (sim.n_group,)
    )

    # Validate shape
    if sigma.shape != expected_shape:
        raise ValueError(
            f"{name} must have shape {expected_shape}, got {sigma.shape}"
        )

    return sigma





    
