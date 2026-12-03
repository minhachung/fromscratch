import arviz as az
import matplotlib.pyplot as plt

print(az.summary(trace))

az.plot_trace(trace)
az.plot_posterior(trace)
az.plot_autocorr(trace)

plt.show()
