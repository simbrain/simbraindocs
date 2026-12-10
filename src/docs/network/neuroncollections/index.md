---
title: Neuron Collections
layout: default
parent: Networks
has_children: false
nav_order: 100
---

# Neuron Collections

A neuron collection is a lightweight grouping of free neurons. The term "collection" is meant to connote a loose aggregation. It gives the neurons a shared handle for labeling, moving, connecting, and coupling, but puts no constraints on the neurons or how they update.

<img src="/assets/images/neuronCollections.png" alt="Two overlapping neuron collections, each with a green interaction box" style="width:300px;"/>

A neuron can belong to several collections, and the neurons in a collection can use different update rules. Create a collection with `Insert > Add neuron collection...`{: .ui}, or select neurons and press <kbd>Cmd/Ctrl+G</kbd>. Collections have a green interaction box, and deleting one leaves its neurons.

Collections connect to other collections, neuron arrays, and subnetworks by [weight matrices](../arraysMatrices), which are faster, or [synapse groups](../synapsegroups), made of individual synapses. The [1-2 trick](../buildingBasics#quick-connect-1-2-and-1-3-tricks) makes a weight matrix and the 1-3 trick a synapse group.

## Edit Dialog

Double-click the interaction box to edit the collection:

- **Label**
- **Neuron type**: Update rule of all its neurons
- **Neurons** tab: The neurons' properties
- **Layout** tab: See [layouts](../ui/layouts)
- **Input data** tab: See [input tables](../ui/testInputs)

## Right Click Menu

- **Edit...**, **Rename neuron collection...**
- **Remove neuron collection**: Remove the collection, leaving its neurons
- **Apply layout...**: Rearrange neurons using layout algorithms (keyboard shortcut: <kbd>Cmd/Ctrl+L</kbd>)
- **Select neurons**, **Edit neurons...**
- **Select incoming synapses**, **Select outgoing synapses**
- **Clamp neurons / Unclamp neurons**: Toggle [clamping](../neurons#clamping) on all neurons
- **Connect selected objects with weight matrix**: Connect to other layers using a weight matrix
- **Connect selected neuron groups with synapse group**: Connect using a synapse group
- **Set as source / Clear source**: Mark or clear this collection as source for connection operations
- **Create supervised model**: Set up supervised learning (keyboard shortcut: <kbd>Cmd/Ctrl+M</kbd>)
- **Input data...**: Open the input data dialog
- **Add current pattern to input data...**: Add current activations to the input data table
- **Plot**: Plot the collection's activations
- **Add Image World**: Creates an image world coupled to this collection and clamps its neurons so they display the image. If you later remove the image world, you may need to unclamp the neurons. You can also create the coupling manually using [Add inputs](../../workspace/couplings#add-inputs-and-set-activation).
- **Record activations**: Record activation values to a coupled [Data World](../../worlds/dataworld)
- **Create NeuronCollection coupling**: Create [couplings](../../workspace/couplings) to or from other Simbrain components
