import numpy as np
import pandas as pd
import statsmodels.api as sm

# Simulate data
np.random.seed(42)
n = 100
X = np.random.normal(size=n)
epsilon = np.random.normal(size=n)
Y = 2 + 3*X + epsilon

df = pd.DataFrame({"Y": Y, "X": X})

X = sm.add_constant(df["X"])
model = sm.OLS(df["Y"], X).fit()

print(model.summary())
