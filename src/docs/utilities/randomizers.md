---
title: Randomizers
layout: default
parent: Utilities
has_children: false
---

# Randomizers

A randomizer draws random numbers from a probability distribution, which you choose, along with its parameters. Randomizers are used wherever Simbrain sets random values, such as neuron activations, weights, and table cells.

The positive-valued distributions (log-normal, exponential, gamma, Pareto, and Poisson) have a *Negate* option, which multiplies each sample by −1, for example to draw inhibitory weights.

## Uniform (real)

Every number between *Floor* and *Ceiling* is equally likely. See [uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution).

## Normal

A Gaussian bell curve with parameters **Mean (μ)** and **Std. dev. (σ)**. See [normal distribution](https://en.wikipedia.org/wiki/Normal_distribution).

## Log-Normal

Values whose logarithm is normally distributed, so they are always positive. Firing rates and synaptic strengths are often modeled this way. See [log-normal distribution](https://en.wikipedia.org/wiki/Log-normal_distribution).

- **Location (μ)**: Mean of the logarithm. Higher values move the peak away from 0.
- **Scale (σ)**: Standard deviation of the logarithm. Higher values spread the values out.

## Exponential

Positive values, often used for times between events. See [exponential distribution](https://en.wikipedia.org/wiki/Exponential_distribution).

- **Rate (λ)**: Higher rates give more small values.

## Gamma

A family that includes the exponential, sometimes used for synaptic strengths and firing rates. See [gamma distribution](https://en.wikipedia.org/wiki/Gamma_distribution).

- **Shape (k)** and **Scale (θ)**

## Pareto

A power law. See [Pareto distribution](https://en.wikipedia.org/wiki/Pareto_distribution).

- **Shape (α)**: The power of the distribution
- **Scale (x)**: The smallest value the distribution produces

## Poisson

Whole-number counts of events in a fixed interval. See [Poisson distribution](https://en.wikipedia.org/wiki/Poisson_distribution).

- **Mean value**: The expected count, also called λ

## Two valued

Returns one of two values. See [Bernoulli distribution](https://en.wikipedia.org/wiki/Bernoulli_distribution).

- **Lower value** and **Upper value**
- **Probability**: Probability of returning the upper value

## Uniform (integer)

Every whole number from *Floor* to *Ceiling*, inclusive, is equally likely.
