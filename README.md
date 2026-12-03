# Markov Chain Monte Carlo Methods From Scratch 

### Educational Purposes

Each methods contain mathematics (explanation) document and NumPy from scratch codes (and using a production library of choice). Thought there were not many resources that explain MCMC from scratch in one repository, so I created one. 

### What is Markov Chain Monte Carlo? 

Markov Chain Monte Carlo (MCMC) is a family of algorithms that generates samples from a probability distribution that is difficult to sample from directly. 

**Markov Property**

$$
P(X_{t+1}\mid X_t,\ldots,X_0)
=P(X_{t+1}\mid X_t)
$$

Or in other words, it means that $$P(X_{t+1})$$ is **ONLY** dependent on the immediate previous state.

**Stationary Distribution**

MCMC constructs a Markov chain whose stationary distribution is the target distribution $\pi$.

$$
\pi P=\pi
$$

Under appropriate convergence conditions:

$$
X_t\xrightarrow{d}\pi
$$

**Monte Carlo Estimation**

Once samples are generated, expectations can be approximated by:

$$
\mathbb{E}_{\pi}[f(X)]
\approx \frac{1}{N}\sum_{i=1}^{N}f(X_i)
$$

**Bayesian Inference**

MCMC is particularly useful in Bayesian statistics because it allows posterior sampling without explicitly calculating the normalizing constant.

$$
p(\theta\mid D)\propto p(D\mid\theta)p(\theta)
$$

- $\theta$: Model parameters
- $D$: Observed data
- $p(\theta)$: Prior
- $p(D\mid\theta)$: Likelihood
- $p(\theta\mid D)$: Posterior

# Fundamental MCMC Methods 
1. Metropolis
2. Metropolis-Hastings
3. Random-Walk Metropolis
4. Independence Random-Walk Metropolis
5. Gibbs Sampling
6. Blocked Gibbs Sampling
7. Collapsed Gibbs Sampling
8. Slice Sampling 

# 2. Gradient-Based MCMC 

tbd

# 3. Scalable MCMC for Deep Learning 

tbd

# 4. MCMC for difficult probability distributions 

tbd

# 5. Advanced Research-level methods 

tbd



