from scipy.stats import norm

target = norm(loc=0, scale=1)

samples = metropolis(
    log_prob=target.logpdf,
    x0=0,
    n_samples=10000,
    step_size=1.0
)
