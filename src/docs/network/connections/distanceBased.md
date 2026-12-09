---
title: Distance Based
layout: default
grand_parent: Networks
parent: Connection Strategies
has_children: false
nav_order: 20
---

# Distance Based

Creates connections probabilistically based on the spatial distance between neurons, using configurable [decay functions](../../utilities/decayFunctions).

<img src="/assets/images/distanceBased.svg" alt="One neuron in a sheet connects mostly to its near neighbors and rarely to distant ones, because connection probability falls off with distance" style="width:420px;"/>

The connection probability between two neurons falls off with distance according to a decay function. In polarity mode, there is a separate decay function for each combination of source and target [polarity](../neurons/#polarity), so that, for example, excitatory neurons can connect over long distances while inhibitory neurons connect locally. Each decay function's base multiplier scales the overall probability.

## Parameters

- **Use polarity mode**: Use a separate decay function for each polarity combination
- **Decay function**: The [decay function](../../utilities/decayFunctions) for all connections, when polarity mode is off
- **Exc → Exc**, **Exc → Inh**, **Inh → Exc**, **Inh → Inh**, **Non-polar**: Decay functions for each combination, in polarity mode. Non-polar covers connections involving neurons without polarity
- **Allow self connections**

## Computational Neuroscience Context

Distance-dependent connectivity is widely used to model cortical and hippocampal circuits. Connection probability falls with distance because of axonal costs and wiring constraints, often modeled with Gaussian or exponential profiles. Polarity mode reflects the finding that inhibitory interneurons tend to connect more locally than excitatory pyramidal cells. See [Perin et al. (2011)](https://www.pnas.org/doi/10.1073/pnas.1016051108) on cortical microcircuits, [Song et al. (2005)](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.0030068) on cortical connectivity statistics, and [Sporns & Betzel (2016)](https://www.annualreviews.org/doi/10.1146/annurev-psych-122414-033634) for broader network perspectives.
