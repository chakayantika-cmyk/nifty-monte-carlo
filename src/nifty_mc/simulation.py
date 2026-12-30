
import numpy as np


def simulate_terminal_prices(
    S0: float,
    r: float,
    sigma: float,
    T: float,
    n_paths: int,
    seed: int = 42,
) -> np.ndarray:
    """
    Simulate terminal asset prices under risk-neutral GBM.

    Parameters
    ----------
    S0 : Initial asset price
    r : Annual risk-free rate
    sigma : Annualized volatility
    T : Time to maturity in years
    n_paths : Number of Monte Carlo paths
    seed : Random seed for reproducibility

    Returns
    -------
    np.ndarray
        Simulated terminal asset prices
    """

    if S0 <= 0:
        raise ValueError("S0 must be positive")

    if sigma < 0:
        raise ValueError("sigma cannot be negative")

    if T < 0:
        raise ValueError("T cannot be negative")

    if n_paths < 2:
        raise ValueError("n_paths must be at least 2")

    rng = np.random.default_rng(seed)

    Z = rng.standard_normal(n_paths)

    ST = S0 * np.exp(
        (r - 0.5 * sigma**2) * T
        + sigma * np.sqrt(T) * Z
    )

    return ST
