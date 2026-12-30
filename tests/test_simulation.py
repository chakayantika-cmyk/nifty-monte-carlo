
import numpy as np
import pytest

from src.nifty_mc.simulation import simulate_terminal_prices


def test_simulation_reproducible():

    a = simulate_terminal_prices(
        100, 0.05, 0.20, 1, 1000, 42
    )

    b = simulate_terminal_prices(
        100, 0.05, 0.20, 1, 1000, 42
    )

    assert np.allclose(a, b)


def test_simulation_positive_prices():

    prices = simulate_terminal_prices(
        100, 0.05, 0.20, 1, 1000, 42
    )

    assert np.all(prices > 0)


def test_invalid_path_count():

    with pytest.raises(ValueError):

        simulate_terminal_prices(
            100, 0.05, 0.20, 1, 1, 42
        )
