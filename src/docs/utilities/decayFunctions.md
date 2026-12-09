---
title: Decay Functions
layout: default
parent: Utilities
has_children: false
---

# Decay Functions

A decay function scales an influence by distance, returning a factor between 0 and 1 that can act as a strength or a probability. [Odor World](../worlds/odorworld) uses them for how smells fade with distance, and [distance-based connections](../network/connections/distanceBased) use them for how connection probability falls off.

Each function peaks at *Peak distance* and falls to 0 at *Dispersion* on either side. Peak distance is usually 0, so the function simply falls off from the source. The figure shows the four functions with a nonzero peak distance.

<img src="/assets/images/decayFunctions.svg" alt="Step, linear, exponential, and Gaussian decay curves, each centered on the same peak" style="width:560px;"/>

## Common Properties

- **Dispersion**: Distance from the peak at which the factor reaches 0
- **Peak distance**: Distance at which the factor is largest
- **Base multiplier**: Scales the whole function, so the peak equals this value

All four functions are set by dispersion. To get a particular slope, rate, or standard deviation, convert as described below.

## Step Decay Function

Full strength within dispersion of the peak and 0 beyond it, for all-or-nothing zones of influence.

## Linear Decay Function

Falls in a straight line from the peak to 0 at dispersion. For a slope $$m$$ (negative), set dispersion to $$-1/m$$.

## Exponential Decay Function

Falls exponentially from the peak and is cut off at dispersion. For a decay rate $$\lambda$$, set dispersion to $$5/\lambda$$.

## Gaussian Decay Function

A bell curve centered on the peak. Unlike the others it is not cut off, so it stays slightly above 0 beyond dispersion. For a standard deviation $$\sigma$$, set dispersion to $$2\sigma$$. The factor is about 0.61 at one standard deviation and 0.14 at dispersion.
