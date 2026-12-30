
from pathlib import Path

from src.nifty_mc.convergence import run_convergence_experiment
from src.nifty_mc.visualization import plot_convergence


def main():

    output_dir = Path("results")
    figure_dir = output_dir / "figures"

    output_dir.mkdir(exist_ok=True)
    figure_dir.mkdir(exist_ok=True)

    df = run_convergence_experiment(
        S0=100,
        K=100,
        r=0.05,
        sigma=0.20,
        T=1.0,
        option_type="call",
        seed=42,
    )

    print("\nMonte Carlo Convergence Results\n")

    print(df.to_string(index=False))

    df.to_csv(
        output_dir / "convergence.csv",
        index=False,
    )

    plot_convergence(
        df,
        save_path=figure_dir / "convergence.png",
    )

    print("\nResults saved successfully!")


if __name__ == "__main__":
    main()
