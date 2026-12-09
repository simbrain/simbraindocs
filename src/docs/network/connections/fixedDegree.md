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

<img src="/assets/images/fixedDegree.svg" alt="With a fixed outdegree of 2, each of three sources connects to exactly two randomly chosen targets. With a fixed indegree of 3, each of three targets receives connections from exactly three sources" style="width:440px;"/>

## Parameters

- **Degree**: The number of connections allowed to or from each neuron.

- **Indegree / outdegree**: Whether the degree counts connections into each neuron or out of it

- **Use radius** and **Radius**: Only connect neurons within this distance, in pixels

- **Allow self connections**: Whether synapses from neurons to themselves are allowed.

- **Weight initializer**: Determines how synapse strengths are set. See [Weight Initializers](.) for options.
