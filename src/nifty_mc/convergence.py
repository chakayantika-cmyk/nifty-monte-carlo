
import pandas as pd

from .pricing import monte_carlo_option_price
from .statistics import black_scholes_price


def run_convergence_experiment(
    S0=100,
    K=100,
    r=0.05,
    sigma=0.20,
    T=1.0,
    option_type="call",
    seed=42,
):

    path_counts = [
        100,
        500,
        1000,
        5000,
        10000,
        50000,
        100000,
        500000,
    ]

    theoretical_price = black_scholes_price(
        S0, K, r, sigma, T, option_type
    )

    results = []

    for n in path_counts:

        result = monte_carlo_option_price(
            S0=S0,
            K=K,
            r=r,
            sigma=sigma,
            T=T,
            n_paths=n,
            option_type=option_type,
            seed=seed,
        )

        result["theoretical_price"] = theoretical_price

        result["absolute_error"] = abs(
            result["price"] - theoretical_price
        )

        results.append(result)

    return pd.DataFrame(results)
