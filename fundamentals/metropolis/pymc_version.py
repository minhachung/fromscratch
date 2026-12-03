import pymc as pm

with pm.Model() as model:
    x = pm.Normal("x", mu=0, sigma=1)

    trace = pm.sample(
        draws=5000,
        tune=1000,
        chains=4,
        step=pm.Metropolis(),
        random_seed=42
    )

samples = trace.posterior["x"].values
