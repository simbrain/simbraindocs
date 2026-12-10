---
title: Convolutional Neural Network
layout: default
grand_parent: Networks
parent: Subnetworks
has_children: false
nav_order: 40
---

# Convolutional Neural Network

A convolutional neural network subnetwork wraps a CNN, so one network update runs a full forward pass through its tensor layers, flattening, and dense layers. CNNs themselves are covered on the [convolutional neural networks](../convolutionalNeuralNetworks) page.

## Creating a CNN

`Insert > Add subnetwork > Convolutional neural network`{: .ui} opens a dialog that builds the network from top to bottom. Set the input tensor shape, add convolution and pooling stages and any dense layers, and set the number of outputs. The dialog shows the shape after each stage, so it is usually the simplest way to build a CNN from scratch.

A CNN can also be built by hand on the canvas. Start with a tensor layer, use its right-click menu to add convolution, pooling, and flatten layers, then wrap the finished pipeline with `Create convolutional neural network`{: .ui}.

## Right Click Menu

Common right-click items are described on the [subnetwork](.) page.

- **Train...**: Open the CNN training dialog
- **Add current data to training set** and **Add current data to testing set**: Add the current input and output activations to the training or testing set
