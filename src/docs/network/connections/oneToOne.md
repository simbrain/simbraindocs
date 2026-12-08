---
title: One To One
layout: default
grand_parent: Networks
parent: Connection Strategies
has_children: false
nav_order: 65
---

# One To One

Connects each source neuron to a single corresponding target neuron based on their spatial positioning on the canvas. This strategy ignores logical ordering (neuron IDs, creation order) and only considers physical X,Y coordinates.

The strategy works by:

1. Examining where neurons are physically positioned on the canvas
2. Determining if each group is arranged vertically (height > width) or horizontally (width > height)
3. Sorting neurons by Y coordinate (if vertical) or X coordinate (if horizontal)
4. Pairing them up in whatever way minimizes crossed connections

In addition to the examples below, diagonal connections can be formed which tend not to cross each other.

## Parameters

- **Bi-directional**: If true, synapses are added in both directions (source→target and target→source).
- **Weight initializer**: Determines how synapse strengths are set. See [Weight Initializers](.) for options.

## Examples

Tip: for non bi-directional cases you can change the direction just by which neurons are designated source vs. target when you use the [1-2 or 1-3 trick](/docs/network/buildingBasics.html#quick-connect-1-2-and-1-3-tricks).

### Vertical arrangement
<img src="/assets/images/oneToOneVertical.svg" alt="Three source neurons each connected upward to the target directly above it" style="width:180px;"/>

### Horizontal arrangement 
<img src="/assets/images/oneToOneHorizontal.svg" alt="Three source neurons each connected rightward to the target beside it" style="width:150px;"/>

### Bidirectional
<img src="/assets/images/oneToOneBidirectional.svg" alt="Three pairs of neurons connected in both directions" style="width:150px;"/>

## Polarity Behavior

This strategy respects source neuron polarity automatically. The excitatory/inhibitory ratio setting controls the distribution of positive and negative weights for nonpolar neurons. Excitatory and inhibitory neurons always maintain their polarity constraint.
