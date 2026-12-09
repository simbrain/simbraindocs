---
title: One To One
layout: default
grand_parent: Networks
parent: Connection Strategies
has_children: false
nav_order: 65
---

# One To One

Connects each source neuron to one target neuron, pairing them by position on the canvas rather than by creation order. Each group is treated as a row or a column, whichever it is closer to, and its neurons are sorted along it and paired so that connections cross as little as possible. Groups placed diagonally to each other are paired the same way.

## Parameters

- **Bi-directional**: If true, synapses are added in both directions (source→target and target→source).
- **Weight initializer**: Determines how synapse strengths are set. See [Weight Initializers](.) for options.

## Examples

The direction depends on which neurons are the source and which the target when you use the [1-2 or 1-3 trick](/docs/network/buildingBasics.html#quick-connect-1-2-and-1-3-tricks).

### Vertical arrangement
<img src="/assets/images/oneToOneVertical.svg" alt="Three source neurons each connected upward to the target directly above it" style="width:180px;"/>

### Horizontal arrangement 
<img src="/assets/images/oneToOneHorizontal.svg" alt="Three source neurons each connected rightward to the target beside it" style="width:150px;"/>

### Bidirectional
<img src="/assets/images/oneToOneBidirectional.svg" alt="Three pairs of neurons connected in both directions" style="width:150px;"/>
