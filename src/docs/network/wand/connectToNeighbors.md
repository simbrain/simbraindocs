---
title: Connect to Neighbors
layout: default
parent: Wand Tool
grand_parent: Networks
has_children: false
---

# Connect to Neighbors Action

Paints local connectivity: connects each neuron the wand touches to the other neurons within a radius of it.

<img src="/assets/images/wandConnectToNeighbors.svg" alt="The wand touches one neuron in a grid, which connects to the eight neurons inside a larger dashed neighbor radius" style="width:300px;"/>

# Parameters

- **Connection strategy**: The [connection strategy](../connections/) used to connect each touched neuron to its neighbors, and to set the new weights
- **Radius**: Distance within which neurons count as neighbors

For [common properties](.#common-properties) like Letter, Color, and Radius, see the main wand tool page.
