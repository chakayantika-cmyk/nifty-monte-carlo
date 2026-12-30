
import matplotlib.pyplot as plt


def plot_convergence(df, save_path=None):

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.plot(
        df["n_paths"],
        df["price"],
        marker="o",
        label="Monte Carlo Estimate",
    )

    ax.axhline(
        df["theoretical_price"].iloc[0],
        color="red",
        linestyle="--",
        label="Black-Scholes Benchmark",
    )

    ax.set_xscale("log")

    ax.set_xlabel("Number of Simulations")
    ax.set_ylabel("Option Price")

    ax.set_title("Monte Carlo Option Pricing Convergence")

    ax.legend()
    ax.grid(True, alpha=0.3)

    if save_path:
        fig.savefig(
            save_path,
            dpi=300,
            bbox_inches="tight",
        )

    plt.show()
    plt.close(fig)
