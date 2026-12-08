---
title: Neuron Collections
layout: default
parent: Networks
has_children: false
nav_order: 100
---

# Neuron Collections

A neuron collection is a lightweight grouping of free neurons. The term "collection" is meant to connote a loose aggregation. The collection provides a shared handle for labeling, moving, connecting, and coupling, but there are no constraints on the neurons themselves or how they are updated.

<img src="/assets/images/neuronCollections.png" alt="neuron collections" style="width:300px;"/>

Collections are flexible: neurons can belong to multiple collections simultaneously, and neurons within a collection can use different update rules. Create a collection from scratch with `Insert > Add neuron collection...`, or select existing neurons and press <kbd>Cmd/Ctrl+G</kbd> to wrap them in a collection. Collections have a green interaction box. Deleting a collection leaves the neurons intact.

Neuron collections can be connected to other collections, neuron arrays, and subnetworks using [weight matrices](../arraysMatrices) or [synapse groups](../synapsegroups). Synapse groups connect neuron collections using individual synapses; weight matrices provide a faster matrix-based connection. Use the [1-2 trick](../buildingBasics.html#quick-connect-1-2-and-1-3-tricks) for matrix-based connections or the [1-3 trick](../buildingBasics.html#quick-connect-1-2-and-1-3-tricks) for individual synapse management.

## Edit Dialog

Double-clicking the interaction box opens the collection editor:

- **Label**: Display name for the collection
- **Neuron type**: The update rule applied to neurons in the collection

Additional tabs provide access to:

- **Neurons**: Configure individual neuron properties
- **Layout**: Arrange neurons spatially (see [layouts](../ui/layouts))
- **Input data**: Set up input patterns for testing (see [input tables](../ui/testInputs))

## Right Click Menu

- **Edit...**: Opens the collection properties dialog
- **Rename neuron collection...**: Change the display name
- **Remove neuron collection**: Remove the collection wrapper (neurons remain)
- **Apply layout...**: Rearrange neurons using layout algorithms (keyboard shortcut: <kbd>Cmd/Ctrl+L</kbd>)
- **Select neurons**: Select all neurons in the collection
- **Edit neurons...**: Open an editor for all neurons in the collection
- **Select incoming synapses**: Select synapses targeting this collection
- **Select outgoing synapses**: Select synapses originating from this collection
- **Clamp neurons / Unclamp neurons**: Toggle [clamping](../neurons#clamping) on all neurons
- **Connect selected objects with weight matrix**: Connect to other layers using a weight matrix
- **Connect selected neuron groups with synapse group**: Connect using a synapse group
- **Set as source / Clear source**: Mark or clear this collection as source for connection operations
- **Create supervised model**: Set up supervised learning (keyboard shortcut: <kbd>Cmd/Ctrl+M</kbd>)
- **Input data...**: Open the input data dialog
- **Add current pattern to input data...**: Add current activations to the input data table
- **Plot**: Create a plot of the collection's activations over time
- **Add Image World**: Creates an image world coupled to this collection and clamps its neurons so they can clearly display image input. Clamping can lead to unexpected behavior. **Note:** If you later remove the image world, you may need to unclamp the neurons. You can also create the coupling manually using [Add inputs](../../workspace/couplings#add-inputs-and-set-activation).
- **Record activations**: Record activation values to a coupled [Data World](../../worlds/dataworld)
- **Create NeuronCollection coupling**: Create [couplings](../../workspace/couplings) to or from other Simbrain components
