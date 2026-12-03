import numpy as np

def log_prob(x):
    return -0.5 * x**2

def metropolis(log_prob, x0, n_samples=10000, step_size=1.0):
    x = x0
    samples = []

    for _ in range(n_samples):
        proposal = x + np.random.normal(0, step_size)

        log_alpha = min(0, log_prob(proposal) - log_prob(x))

        if np.log(np.random.uniform()) < log_alpha:
            x = proposal

        samples.append(x)

    return np.array(samples)

samples = metropolis(log_prob, x0=0)
