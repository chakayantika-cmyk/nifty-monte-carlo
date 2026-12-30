# Monte Carlo Options Pricing & Convergence Analysis

A quantitative finance research project implementing Monte Carlo European option pricing under Geometric Brownian Motion (GBM), with statistical convergence analysis and Black-Scholes benchmarking.

## Overview

This project studies the accuracy and computational behavior of Monte Carlo methods for pricing European options.

The simulation estimates discounted expected payoffs under a risk-neutral stochastic process and compares the numerical results against the analytical Black-Scholes solution.

## Features

- Risk-neutral Geometric Brownian Motion simulation
- European call and put option pricing
- Monte Carlo standard error estimation
- Confidence interval construction
- Black-Scholes analytical benchmark
- Pricing error and convergence analysis
- Reproducible simulation using random seeds
- Automated unit tests
- CSV results and publication-quality convergence plots

## Mathematical Model

The underlying asset follows:

\[
dS_t = rS_tdt + \sigma S_tdW_t
\]

The terminal asset price is simulated using:

\[
S_T = S_0\exp\left((r-\frac{\sigma^2}{2})T+\sigma\sqrt{T}Z\right)
\]

For a European call option:

\[
C = e^{-rT}E[\max(S_T-K,0)]
\]

For a European put option:

\[
P = e^{-rT}E[\max(K-S_T,0)]
\]

## Technologies

- Python
- NumPy
- Pandas
- SciPy
- Matplotlib
- Pytest

## Project Structure

```text
nifty-monte-carlo/
├── src/nifty_mc/
│   ├── simulation.py
│   ├── pricing.py
│   ├── convergence.py
│   ├── statistics.py
│   └── visualization.py
├── tests/
├── notebooks/
├── results/
├── data/
├── run_experiment.py
├── config.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/nifty-monte-carlo.git
cd nifty-monte-carlo
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Experiment

```bash
python run_experiment.py
```

## Run Tests

```bash
pytest -v
```

## Results

The experiment produces:

- Monte Carlo pricing estimates
- Standard errors and confidence intervals
- Black-Scholes comparison
- Convergence data in CSV format
- Convergence visualization