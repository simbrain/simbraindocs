---
title: Backprop
layout: default
grand_parent: Networks
parent: Subnetworks
has_children: false
nav_order: 20
---

# Backprop Network

A backprop network is a [feed forward](feedForward) network trained with backpropagation, one of the most widely used methods for training neural networks. It learns to map inputs to targets by adjusting its weights to reduce the error between its outputs and the targets. Once trained, it can be used on its own or linked to other Simbrain components.

Create one with `Insert > Add subnetwork > Backprop`{: .ui}. The creation dialog sets the layers and neuron types, as for a [feed forward](feedForward) network. By default the input layer is linear and the hidden and output layers are logistic sigmoids, which suits many classification and regression tasks.

## Training

Double-click the interaction box to open the training dialog. Training follows the general [supervised learning](../learning/supervisedLearning) process. The validation tab tests the trained network on new patterns.

## Right Click Menu

Common right-click items are described on the [subnetwork](.) page.

- **Train...:** Open the training dialog
