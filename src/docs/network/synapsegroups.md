---
title: Synapse Groups
layout: default
parent: Networks
has_children: false
nav_order: 110
---

# Synapse Groups

Synapse groups are managed sets of synapses connecting a source [neuron collection](./neuroncollections) to a target neuron collection. Each synapse still links individual neurons, while the group provides a single object for creating, editing, visualizing, and enabling or disabling the whole connection.

## When to Use Synapse Groups

Synapse groups and [weight matrices](arraysMatrices) both represent connections between layers, but they are targeted at different use cases. Use a synapse group when you want the connection to remain a set of individual synapses, especially for sparse connectivity, neuron polarity constraints, delays, per-synapse behavior, or computational neuroscience models.

Use a weight matrix when speed and array-based computation are more important, or when you want operations that treat the connection as a single matrix, such as spectral analysis, whole-matrix initialization, or machine-learning-style updates (with a synapse group a matrix representation is available which supports all these operations, but the structure itself is not shown as a matrix or as easy to reason about as a matrix).

## Connection Strategy Integration

Synapse groups are associated with a [connection strategy](connections), which holds randomizers and parameters related to the connectivity of the synapse group. This allows you to specify connection parameters such as probability distributions, distance functions, and connectivity patterns. You can make incremental adjustments by modifying parameters and reapplying them (for example, slowly increasing sparsity), and dynamically reconfigure the group by changing connection strategies without recreating the entire group.

## Polarity and Weight Sign Management

Synapse groups automatically respect source [neuron polarity](neurons#polarity):

- **Automatic polarity enforcement**: Every synapse's weight sign is determined by its source neuron's polarity constraint
- **Excitatory neurons**: Always create positive weights
- **Inhibitory neurons**: Always create negative weights
- **Nonpolar neurons (default)**: The connection strategy's excitatory/inhibitory ratio determines weight signs
- **Mixed populations**: The strategy balances excitatory, inhibitory, and nonpolar neurons to achieve the requested ratio when possible

You can adjust the excitatory/inhibitory ratio through the connection strategy parameters, but excitatory and inhibitory neurons will always maintain their polarity constraint. See [Connection Strategies](connections) for more details.

<!-- TODO: Show some pics -->

Synapse groups are created in the same way synapses are. See [building basics](buildingBasics). You can select a source neuron collection and press <kbd>1</kbd> and target neuron collection and press <kbd>3</kbd> or use appropriate menu commands.

## Synapse Group Properties

The synapse group dialog contains four tabs, each of which links to another component used elsewhere in Simbrain, with an apply button that applies changes to the group.

- **Weights**: Allows you to edit the individual synapse strengths using a [synapse adjustment dialog](synapses/synapseAdjustment)

- **Update rule**: Allows you to set all of the update rules (that is, local learning rules) of the synapses in this group at once. Note that only one rule can be specified in this dialog. If multiple rules are desired then synapses must be made visible and edited directly, or a [custom simulation](../simulations) can be used.

- **Connection strategy**: See [connection strategy](connections). Each synapse group is associated with a connection strategy that can be incrementally adjusted.

- **Weight matrix**: Allows you to view and edit synapse strengths in a tabular format. Cells represent connections between source neurons (rows) and target neurons (columns). Values can be edited directly, randomized, or loaded/saved from .csv files. The viewer can be opened from the synapse group properties dialog or by right-clicking on a synapse group and selecting `Show weight matrix...`.



## Right Click Menu

- **Edit synapse group...**: Edit group properties. This opens the group properties panel which includes the above sections. This is the same as double-clicking on the interaction box.

- **Delete synapse group**: Delete the synapse group

- **Rename synapse group...**: Change the name of the synapse group

- **Select synapses**: Select all synapses in the group. Primarily useful when synapses are visible.

- **Select incoming neurons**: Selects all pre-synaptic neurons for synapses in this group

- **Select outgoing neurons**: Selects all post-synaptic neurons for synapses in this group

- **Show weight matrix...**: Shows the weight matrix viewer for this group of synapses

- **Clamp synapses / Unclamp synapses**: Clamps or unclamps all synapses in this group. When clamped, learning will cease.

- **Disable synapses / Enable synapses**: Enables or disables all synapses in this group. When disabled, they stop passing information along (functionally equivalent to temporarily removing the group).

- **Toggle visibility of selected synapse groups**: Toggles whether individual synapses in the group are visible (<kbd>Cmd/Ctrl+T</kbd>)

- **Create SynapseGroup coupling**: Create couplings to send or receive data from other Simbrain components (see [couplings](../../workspace/couplings.html))

