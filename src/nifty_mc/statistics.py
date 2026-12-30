
from scipy.stats import norm
import numpy as np


def black_scholes_price(
    S0,
    K,
    r,
    sigma,
    T,
    option_type="call",
):

    if S0 <= 0 or K <= 0:
        raise ValueError("Prices and strike must be positive")

    if sigma < 0 or T < 0:
        raise ValueError("Volatility and maturity cannot be negative")

    if option_type not in ("call", "put"):
        raise ValueError("option_type must be call or put")

    if T == 0 or sigma == 0:

        forward_discounted = S0 * np.exp(-r * T)
        discounted_strike = K * np.exp(-r * T)

        if option_type == "call":
            return max(forward_discounted - discounted_strike, 0)

        return max(discounted_strike - forward_discounted, 0)

    d1 = (
        np.log(S0 / K)
        + (r + 0.5 * sigma**2) * T
    ) / (sigma * np.sqrt(T))

    d2 = d1 - sigma * np.sqrt(T)

    if option_type == "call":

        return float(
            S0 * norm.cdf(d1)
            - K * np.exp(-r * T) * norm.cdf(d2)
        )

    return float(
        K * np.exp(-r * T) * norm.cdf(-d2)
        - S0 * norm.cdf(-d1)
    )
