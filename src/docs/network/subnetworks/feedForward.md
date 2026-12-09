---
title: Feed Forward
layout: default
grand_parent: Networks
parent: Subnetworks
has_children: false
nav_order: 50
---

# Feedforward Network

A feedforward network is a sequence of [neuron arrays](../arraysMatrices) connected by all-to-all [weight matrices](../arraysMatrices). [Backprop networks](backprop) and [SRN networks](simpleRecurrentNetwork) are specialized types of feedforward networks. Activation in the input layer of a feedforward network propagates forward through the network, layer by layer, with no recurrent connections.

<img src="/assets/images/feedForward.svg" alt="Input, hidden, and output layers, each fully connected to the layer above it" style="width:280px;"/>

Feedforward networks provide a flexible base structure for building custom neural networks. The basic feedforward network doesn't include training capabilities, but serves as a foundation for more specialized supervised learning networks.

## Creation Dialog

- **Number of layers:** Enter a number and press the change button to show fields for each layer. Layer 1 is the input layer.
- **Number of neurons:** Size of each layer
- **Neuron type:** Update rule of each layer. By default, layers use variants of a [discrete sigmoidal](../neurons/sigmoidal) neuron.

## Right Click Menu

Only the [common items](.#common-menu-items).
