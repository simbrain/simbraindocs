---
title: Synapse Groups
layout: default
parent: Networks
has_children: false
nav_order: 110
---

# Synapse Groups

A synapse group is a managed set of synapses from a source [neuron collection](neuroncollections) to a target collection. Each synapse still links two neurons, but the group gives a single object for creating, editing, showing, and enabling or disabling the whole connection. Create one like a synapse, with the [1-3 trick](buildingBasics#quick-connect-1-2-and-1-3-tricks) or the right-click menu.

<img src="/assets/images/synapseGroup.svg" alt="A synapse group drawn as a single arrow with its interaction box, and the same group with its individual synapses showing" style="width:420px;"/>

## When to Use Synapse Groups

Synapse groups and [weight matrices](arraysMatrices) both connect layers, for different uses. Use a synapse group when the connection should stay a set of individual synapses, especially for sparse connectivity, neuron [polarity](neurons/#polarity), delays, per-synapse behavior, or computational neuroscience models.

Use a weight matrix when speed matters, or for operations that treat the connection as one matrix, such as spectral analysis, whole-matrix initialization, or machine-learning-style training. A synapse group has a matrix form that supports these, but it is not drawn as a matrix or as easy to reason about as one.

## Connection Strategy

Each group has a [connection strategy](connections), which sets its connectivity and weights, and respects the [polarity](neurons/#polarity) of its source neurons. Changing the strategy and reapplying it rebuilds the group without recreating it. With [sparse](connections/sparse), connectivity can be adjusted step by step, for example slowly increasing the density.

## Synapse Group Properties

Double-click the group's interaction box to edit it. Each tab applies its changes to the whole group.

- **Weights**: Adjust the synapse strengths with the [synapse adjustment dialog](synapses/synapseAdjustment)
- **Update rule**: Set the learning rule of every synapse in the group. To use several rules, make the synapses visible and edit them directly, or use a [custom simulation](../simulations)
- **Connection strategy**: See [connection strategies](connections)
- **Weight matrix**: View and edit the strengths in a table, with source neurons as rows and targets as columns. Values can be randomized or loaded from and saved to .csv files. Also opened with `Show weight matrix...`{: .ui} in the right-click menu

## Right Click Menu

- **Edit synapse group...**, **Delete synapse group**, **Rename synapse group...**
- **Select synapses**: Mainly useful when synapses are visible
- **Select incoming neurons** and **Select outgoing neurons**: Select the source or target neurons
- **Show weight matrix...**
- **Clamp synapses / Unclamp synapses**: Clamped synapses do not learn
- **Disable synapses / Enable synapses**: Disabled synapses pass no activity, as if the group were removed
- **Toggle visibility of selected synapse groups** (<kbd>Cmd/Ctrl+T</kbd>): Show or hide the individual synapses
- **Create SynapseGroup coupling**: See [couplings](../workspace/couplings)

