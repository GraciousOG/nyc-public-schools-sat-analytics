import pandas as pd
import numpy as np

# 1. Load and validate
schools = pd.read_csv("schools.csv")
print("Shape:", schools.shape)  # expect (375, 7)
print("\nMissing values per column:\n", schools.isna().sum())
print("Duplicate school names / rows:", schools.school_name.duplicated().sum(), schools.duplicated().sum())

score_cols = ["average_math", "average_reading", "average_writing"]
print("\nScore ranges:\n", schools[score_cols].agg(["min", "max"]))
print("\nPercent tested range:\n", schools.percent_tested.agg(["min", "max"]))

# Check building code prefix matches borough
prefix = {
    "M": "Manhattan",
    "X": "Bronx",
    "K": "Brooklyn",
    "Q": "Queens",
    "R": "Staten Island",
}
mismatch = schools[schools.building_code.str[0].map(prefix) != schools.borough]
print("Borough/building mismatches:", len(mismatch))

# 2. Combined score (maximum 2,400)
schools["total_SAT"] = schools[score_cols].sum(axis=1)

# 3. Theme A: Math performance (Q1, Q2)
best_math = (
    schools[schools.average_math >= 0.8 * 800][["school_name", "borough", "average_math"]]
    .sort_values("average_math", ascending=False)
)
by_borough = schools.groupby("borough").agg(
    schools=("school_name", "count"),
    meets_math=("average_math", lambda x: (x >= 640).sum()),
)
by_borough["share_pct"] = (by_borough.meets_math / by_borough.schools * 100).round(2)

# 4. Theme B: Overall and section performance (Q3, Q4, Q5)
top10 = schools.nlargest(10, "total_SAT", keep="all")[["school_name", "borough", "total_SAT"]]
for col in score_cols:
    print(
        f"{col} -> Highest: {schools.loc[schools[col].idxmax(), 'school_name']} | "
        f"Lowest: {schools.loc[schools[col].idxmin(), 'school_name']}"
    )
section_means = schools[score_cols].mean().round(2)

# 5. Theme C: Boroughs (Q6, Q7, Q8)
borough_summary = schools.groupby("borough").agg(
    schools=("school_name", "count"),
    math=("average_math", "mean"),
    reading=("average_reading", "mean"),
    writing=("average_writing", "mean"),
    combined=("total_SAT", "mean"),
    std_combined=("total_SAT", "std"),
).round(2)
largest_std = borough_summary.std_combined.idxmax()

gap = schools.groupby("borough").total_SAT.agg(["max", "min"])
gap["gap"] = gap["max"] - gap["min"]

# 6. Theme D: Test participation (Q9, Q10, Q11)
tested = schools.dropna(subset=["percent_tested"])
r = tested.percent_tested.corr(tested.total_SAT)
q1, q3 = tested.percent_tested.quantile([0.25, 0.75])
top_quarter = tested[tested.percent_tested >= q3].total_SAT.mean()
bottom_quarter = tested[tested.percent_tested <= q1].total_SAT.mean()
missing = schools[schools.percent_tested.isna()]
print(f"\nParticipation correlation (r): {r:.2f}")
print(f"Missing vs present participation mean SAT: {missing.total_SAT.mean():.2f} vs {tested.total_SAT.mean():.2f}")

# 7. Theme E: Support needs and shared buildings (Q12, Q13, Q14)
below50 = {c: schools[schools[c] < 400].borough.value_counts() for c in score_cols}
shared = schools.groupby("building_code").filter(lambda d: len(d) > 1)
spread = shared.groupby("building_code").total_SAT.agg(lambda x: x.max() - x.min())
lowest10 = schools.nsmallest(10, "total_SAT", keep="all")

# 8. Metric to monitor: Support-Need Rate (share of schools below 1,200)
support_need = (
    schools.assign(need=schools.total_SAT < 1200)
    .groupby("borough")
    .need.mean()
    .mul(100)
    .round(1)
)
print("\nSupport-Need Rate (%) by Borough:\n", support_need)
