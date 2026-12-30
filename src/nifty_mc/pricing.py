
import numpy as np

from .simulation import simulate_terminal_prices


def monte_carlo_option_price(
    S0: float,
    K: float,
    r: float,
    sigma: float,
    T: float,
    n_paths: int,
    option_type: str = "call",
    seed: int = 42,
) -> dict:

    if K <= 0:
        raise ValueError("Strike must be positive")

    if option_type not in ("call", "put"):
        raise ValueError("option_type must be call or put")

    ST = simulate_terminal_prices(
        S0=S0,
        r=r,
        sigma=sigma,
        T=T,
        n_paths=n_paths,
        seed=seed,
    )

    if option_type == "call":
        payoff = np.maximum(ST - K, 0)

    else:
        payoff = np.maximum(K - ST, 0)

    discounted_payoff = np.exp(-r * T) * payoff

    price = np.mean(discounted_payoff)

    standard_error = (
        np.std(discounted_payoff, ddof=1)
        / np.sqrt(n_paths)
    )

    return {
        "price": float(price),
        "standard_error": float(standard_error),
        "ci_low": float(price - 1.96 * standard_error),
        "ci_high": float(price + 1.96 * standard_error),
        "n_paths": n_paths,
        "option_type": option_type,
    }
