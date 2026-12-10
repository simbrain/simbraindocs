---
title: Input Tables
layout: default
parent: UI and Tools
grand_parent: Networks
has_children: false
nav_order: 40
---

# Input Tables

An input table holds a set of input patterns for [neurons](../buildingBasics), [neuron collections](../neuroncollections/), or [neuron arrays](../arraysMatrices), one pattern per row and one column per neuron, to apply one at a time. It is a quick way to test how a network responds to different inputs, to debug it, and to check a trained network against known patterns.

To create one, right-click neurons and choose `Create input table`{: .ui}, or right-click a layer and choose `Input data`{: .ui}. The table starts as an identity matrix, which you can edit. To capture an interesting pattern, right-click a layer and choose `Add current pattern to input data`{: .ui}, which adds the current activations as a row.

## Toolbar

- **Insert row** / **Delete rows**
- **Apply inputs**: Send the selected row to the neurons
- **Auto advance**: Move to the next row after applying, to step through a sequence
- **Workspace mode**: Iterate the workspace after applying, so activity spreads through connected layers

## How Inputs Are Applied

Clamped neurons are set to the input values and hold them. Unclamped neurons receive the values as input, and their activation then depends on their update rule, state, and other inputs.
