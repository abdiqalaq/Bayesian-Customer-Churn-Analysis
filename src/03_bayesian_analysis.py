
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import beta

# Project directories
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/processed/cleaned_churn.csv"
RESULTS = ROOT / "results"
FIGURES = ROOT / "figures"

RESULTS.mkdir(exist_ok=True)
FIGURES.mkdir(exist_ok=True)

# Reproducibility
rng = np.random.default_rng(42)

# Load cleaned dataset
if not DATA.exists():
    raise FileNotFoundError(
        f"Cleaned dataset not found: {DATA}"
    )

df = pd.read_csv(DATA)

# Ensure churn is binary
df["Churn"] = df["Churn"].replace(
    {"Yes": 1, "No": 0}
)

if not df["Churn"].isin([0, 1]).all():
    raise ValueError("Churn must contain only 0 and 1.")

print("\n===== BAYESIAN CUSTOMER CHURN ANALYSIS =====")
print("Dataset shape:", df.shape)

# Prior distribution
alpha_prior = 1
beta_prior = 1

# Contract groups
contracts = ["Month-to-month", "One year", "Two year"]

results = []
posteriors = {}

# Calculate posterior distributions
for contract in contracts:

    group = df[df["Contract"] == contract]

    n = len(group)
    k = int(group["Churn"].sum())

    if n == 0:
        raise ValueError(f"No customers in {contract}")

    alpha_post = alpha_prior + k
    beta_post = beta_prior + n - k

    posterior_mean = alpha_post / (
        alpha_post + beta_post
    )

    lower, upper = beta.ppf(
        [0.025, 0.975], alpha_post, beta_post
    )

    posteriors[contract] = (
        alpha_post, beta_post
    )

    results.append({
        "Contract": contract,
        "Customers": n,
        "Churned": k,
        "Observed_Churn_Rate": k / n,
        "Posterior_Alpha": alpha_post,
        "Posterior_Beta": beta_post,
        "Posterior_Mean": posterior_mean,
        "CI_Lower": lower,
        "CI_Upper": upper
    })

# Save posterior results
results_df = pd.DataFrame(results)

print("\n===== POSTERIOR RESULTS =====")
print(results_df.round(4).to_string(index=False))

results_df.to_csv(
    RESULTS / "bayesian_posterior_results.csv",
    index=False
)

# H1: Bayesian hypothesis testing
n_samples = 100_000

month_samples = rng.beta(
    *posteriors["Month-to-month"],
    size=n_samples
)

two_year_samples = rng.beta(
    *posteriors["Two year"],
    size=n_samples
)

difference = month_samples - two_year_samples

probability_h1 = np.mean(difference > 0)
probability_5pp = np.mean(difference > 0.05)

diff_lower, diff_upper = np.quantile(
    difference, [0.025, 0.975]
)

print("\n===== HYPOTHESIS H1 =====")
print(f"Posterior probability: {probability_h1:.4%}")
print(f"Probability difference > 5pp: {probability_5pp:.4%}")
print(f"Mean difference: {difference.mean():.4f}")
print(f"95% credible interval: [{diff_lower:.4f}, {diff_upper:.4f}]")

hypothesis_results = pd.DataFrame([{
    "Hypothesis": "H1",
    "Posterior_Probability": probability_h1,
    "Probability_Difference_Above_5pp": probability_5pp,
    "Mean_Difference": difference.mean(),
    "CI_Lower": diff_lower,
    "CI_Upper": diff_upper
}])

hypothesis_results.to_csv(
    RESULTS / "bayesian_hypothesis_h1.csv",
    index=False
)

# Plot posterior distributions
x = np.linspace(0, 1, 2000)

plt.figure(figsize=(10, 6))

for contract, (a, b) in posteriors.items():
    plt.plot(
        x,
        beta.pdf(x, a, b),
        label=contract,
        linewidth=2
    )

plt.title("Posterior Churn Probability by Contract")
plt.xlabel("Churn Probability")
plt.ylabel("Posterior Density")
plt.legend()
plt.grid(alpha=0.2)
plt.tight_layout()

plt.savefig(
    FIGURES / "posterior_distributions.png",
    dpi=300
)
plt.close()

# Plot posterior difference
plt.figure(figsize=(10, 6))

plt.hist(
    difference,
    bins=60,
    density=True,
    alpha=0.7
)

plt.axvline(0, linestyle="--", label="No difference")
plt.axvline(diff_lower, linestyle=":", label="95% CrI lower")
plt.axvline(diff_upper, linestyle=":", label="95% CrI upper")

plt.title("Posterior Difference in Churn Probability")
plt.xlabel("Month-to-month minus Two-year")
plt.ylabel("Posterior Density")
plt.legend()
plt.tight_layout()

plt.savefig(
    FIGURES / "posterior_difference.png",
    dpi=300
)
plt.close()

print("\nBayesian analysis completed successfully.")
print("Results saved in:", RESULTS)
print("Figures saved in:", FIGURES)
