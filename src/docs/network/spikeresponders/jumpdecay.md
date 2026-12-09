---
title: Jump and Decay
layout: default
grand_parent: Networks
parent: Spike Responders
has_children: false
nav_order: 20
---

# Jump and Decay

When a spike arrives, the post-synaptic response jumps to the synaptic strength, then decays exponentially back to a baseline:

$$
PSR_{ij}(t) = (w_{ij} - b)\, e^{-\Delta_t / \tau} + b
$$

where $$w_{ij}$$ is the strength of the synapse from neuron $$j$$ to $$i$$, $$\Delta_t$$ is the time since neuron $$j$$ last spiked, $$\tau$$ is the time constant, and $$b$$ is the baseline.

## Parameters


- **Base-Line**: The response with no recent spikes, which it decays toward

- **Time constant**: Time constant of the decay in ms. Larger values decay more slowly.

- **Use convolution**: Add each new jump to the current response instead of replacing it, so closely spaced spikes build on each other
