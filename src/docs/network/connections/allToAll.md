---
title: All To All
layout: default
grand_parent: Networks
parent: Connection Strategies
has_children: false
nav_order: 10
---

# All to All

Connects every source neuron to every target neuron. It is the strategy used by the [1-2 trick](../buildingBasics#quick-connect-1-2-and-1-3-tricks), with all weights excitatory, and by default by the 1-3 trick.

<img src="/assets/images/allToAll.svg" alt="Each of three source neurons connected to each of three targets" style="width:180px;"/>

## Parameters

- **Self-connections allowed**: Whether connections where the source and target are the same neuron are allowed. Only applicable if the source and target neurons overlap.
- **Bi-directional**: If true, synapses are added in both directions (source→target and target→source).
- **Weight initializer**: Determines how synapse strengths are set. See [Weight Initializers](.) for options.
