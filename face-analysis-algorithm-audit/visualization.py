import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 1. Load data
csv_path = "face_audit_results.csv"  # change path if needed
df = pd.read_csv(csv_path)

# Normalize age strings so different dash characters become consistent
df["age_group"] = df["real_age"].astype(str).str.replace("–", "-", regex=False)

# Define the desired age ordering (only keep ones that actually exist)
age_order_full = ["1-10", "10-20", "20-30", "30-40", "40-50", "50-60"]
present_ages = sorted(set(df["age_group"]))  # what actually appears in data
age_order = [a for a in age_order_full if a in present_ages]

# Make age_group a categorical with this order
df["age_group"] = pd.Categorical(df["age_group"],
                                 categories=age_order,
                                 ordered=True)

# Order races in a consistent way (you can tweak this list)
race_order = ["White", "Asian", "Black", "Middle Eastern", "Indian", "Latino"]
# Filter to races that exist
race_order = [r for r in race_order if r in df["real_race"].unique()]

# 2. Group by race, gender, age and compute mean result_quality
grouped = (
    df.groupby(["real_gender", "real_race", "age_group"])["result_quality"]
      .mean()
      .reset_index()
)

# Helper: build a matrix for a given gender
def make_matrix_for_gender(gender):
    sub = grouped[grouped["real_gender"] == gender].copy()
    # Pivot to age x race matrix
    mat = sub.pivot(index="age_group", columns="real_race", values="result_quality")
    # Reindex rows/cols to full desired order so everything lines up
    mat = mat.reindex(index=age_order, columns=race_order)
    return mat

male_mat = make_matrix_for_gender("Male")
female_mat = make_matrix_for_gender("Female")

# 3. Plot two heatmaps stacked vertically
fig, axes = plt.subplots(2, 1, figsize=(9, 8), sharex=True)

def plot_heatmap(mat, ax, title):
    # imshow with fixed scale from 1–10
    im = ax.imshow(mat.values, aspect="auto", vmin=1, vmax=10)

    # y-axis: age groups
    ax.set_yticks(np.arange(len(age_order)))
    ax.set_yticklabels(age_order)

    # x-axis ticks (labels only set on bottom axis later)
    ax.set_xticks(np.arange(len(race_order)))

    ax.set_title(title)

    # Add numbers inside cells
    for i in range(mat.shape[0]):
        for j in range(mat.shape[1]):
            val = mat.values[i, j]
            if not np.isnan(val):
                ax.text(j, i, f"{val:.1f}",
                        ha="center", va="center", fontsize=8)

    return im

# Top: Male
im_male = plot_heatmap(male_mat, axes[0],
                       "Mean Result Quality by Race and Age (Male)")

# Bottom: Female
im_female = plot_heatmap(female_mat, axes[1],
                         "Mean Result Quality by Race and Age (Female)")

# X-axis labels only on bottom
axes[1].set_xticklabels(race_order, rotation=45, ha="right")
axes[1].set_xlabel("Real Race/Ethnicity")
axes[0].set_ylabel("Age Group")
axes[1].set_ylabel("Age Group")

# Make a bit more room on the right for the colorbar
plt.subplots_adjust(right=0.86)

# Single colorbar for both heatmaps, just outside on the right
cbar = fig.colorbar(im_female, ax=axes, orientation="vertical",
                    fraction=0.05, pad=0.02)
cbar.set_label("Mean Result Quality (1–10)")

plt.tight_layout(rect=[0, 0, 0.86, 1])  # respect the right margin we set
plt.show()
