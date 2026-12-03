# Metropolis Algorithm

## Overview

The Metropolis algorithm is a Markov Chain Monte Carlo (MCMC) method used to generate samples from a target probability distribution $\pi(x)$.

It constructs a Markov chain by proposing new states and accepting or rejecting them based on their relative probability densities.

## Mathematical Foundation

### 1. Initialization

Start at an arbitrary initial state:

$$
X_0=x_0
$$

### 2. Proposal

Generate a candidate state using a symmetric proposal distribution:

$$
x'=X_t+\epsilon
$$

where

$$
\epsilon\sim\mathcal{N}(0,\sigma^2)
$$

### 3. Acceptance Probability

Calculate the probability of accepting the proposed state:

$$
\alpha(X_t,x')=\min\left(1,\frac{\pi(x')}{\pi(X_t)}\right)
$$

- If the proposed state has a higher probability density, always accept it.
- If the proposed state has a lower probability density, accept it with some probability.

### 4. Acceptance or Rejection

Generate a uniform random variable:

$$
u\sim\text{Uniform}(0,1)
$$

The next state is determined by:

$$
X_{t+1}=
\begin{cases}
x', & u\leq\alpha\\
X_t, & u>\alpha
\end{cases}
$$

### 5. Repeat

Repeat the process to construct a Markov chain:

$$
X_0\rightarrow X_1\rightarrow X_2\rightarrow\cdots\rightarrow X_N
$$

Under appropriate convergence conditions, the chain converges in distribution to the target distribution $\pi$.

## Why It Works

The Metropolis algorithm satisfies detailed balance:

$$
\pi(x)P(x,y)=\pi(y)P(y,x)
$$

This ensures that the target distribution is stationary:

$$
\pi P=\pi
$$

