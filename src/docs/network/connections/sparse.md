---
title: Sparse
layout: default
grand_parent: Networks
parent: Connection Strategies
has_children: false
nav_order: 100
---

# Sparse

Creates a subset of all possible connections between source and target neurons, controlled by a density parameter.

<img src="/assets/images/sparse.svg" alt="The same source and target neurons connected at density 0.25 and at density 0.5" style="width:360px;"/>

Unlike other strategies, Sparse keeps existing connections and adjusts them to reach the target density, adding connections when the density is too low and randomly removing them when it is too high. Going from 10% to 20% density adds only the missing 10%, and applying the same density again changes nothing. This makes it possible to tune connectivity without losing carefully set weights.

## Parameters

- **Connection density**: Fraction of all possible connections to make. 1 is the same as all to all.

- **Equalize efferents**: Give every source neuron the same number of outgoing connections. With 10 targets and density 0.5, each source connects to exactly 5. Otherwise each connects to 5 on average, some to 3 and others to 7.

- **Allow self connection**: Whether connections where the source and target are the same neuron are allowed. Only applicable if the source and target neuron sets overlap.

- **Weight initializer**: Determines how synapse strengths are set. See [Weight Initializers](.) for options.
