
from src.nifty_mc.pricing import monte_carlo_option_price
from src.nifty_mc.statistics import black_scholes_price


def test_mc_call_close_to_black_scholes():

    mc = monte_carlo_option_price(
        S0=100,
        K=100,
        r=0.05,
        sigma=0.20,
        T=1,
        n_paths=500000,
        seed=42,
    )

    bs = black_scholes_price(
        100, 100, 0.05, 0.20, 1
    )

    assert abs(mc["price"] - bs) < 0.15


def test_put_call_prices_positive():

    call = monte_carlo_option_price(
        100, 100, 0.05, 0.20, 1, 10000,
        option_type="call",
    )

    put = monte_carlo_option_price(
        100, 100, 0.05, 0.20, 1, 10000,
        option_type="put",
    )

    assert call["price"] > 0
    assert put["price"] > 0
