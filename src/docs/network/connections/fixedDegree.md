---
title: Fixed Degree
layout: default
grand_parent: Networks
parent: Connection Strategies
has_children: false
nav_order: 30
---

# Fixed Degree

Gives each neuron a fixed number of connections, in or out, to randomly chosen neurons, optionally only within a radius.

## Parameters

- **Degree**: The number of connections allowed to or from each neuron.

- **Indegree / outdegree**: Whether the degree counts connections into each neuron or out of it

- **Use radius** and **Radius**: Only connect neurons within this distance, in pixels

- **Allow self connections**: Whether synapses from neurons to themselves are allowed.

- **Weight initializer**: Determines how synapse strengths are set. See [Weight Initializers](.) for options.
