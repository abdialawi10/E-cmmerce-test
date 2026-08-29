import pandas as pd
from math import sqrt, erf

df = pd.read_csv("../data/funnel_sessions.csv")

summary = df.groupby("variant").agg(
    sessions=("session_id","count"),
    purchases=("purchase","sum"),
    revenue=("revenue","sum")
).reset_index()
summary["conversion_rate"] = summary["purchases"] / summary["sessions"]
summary["revenue_per_session"] = summary["revenue"] / summary["sessions"]

print(summary.round(4))

# Two-proportion z-test implemented without external stats packages
c = summary.set_index("variant")
p1 = c.loc["Control","conversion_rate"]
p2 = c.loc["New Landing Page","conversion_rate"]
n1 = c.loc["Control","sessions"]
n2 = c.loc["New Landing Page","sessions"]
x1 = c.loc["Control","purchases"]
x2 = c.loc["New Landing Page","purchases"]

pooled = (x1+x2)/(n1+n2)
se = sqrt(pooled*(1-pooled)*(1/n1+1/n2))
z = (p2-p1)/se
cdf = 0.5*(1+erf(abs(z)/sqrt(2)))
p_value = 2*(1-cdf)

print(f"Z-score: {z:.3f}")
print(f"Two-sided p-value: {p_value:.4f}")
