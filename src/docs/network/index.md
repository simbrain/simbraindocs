---
title: Networks
layout: default
has_children: true
nav_order: 15
---

# Network

A network is a simulated neural circuit. For a quick start, see the [quick start](../quickstart) or [this video](https://www.youtube.com/watch?v=dvJvY1zVQUE), which links to short clips on common operations such as adding and connecting neurons.

A network can contain several kinds of objects, or network models, from free neurons and synapses to neuron arrays, weight matrices, and more complex structures. The Simbrain philosophy is to allow arbitrary combinations of them, linked by synapses, synapse groups, or weight matrices. This page gives a brief overview of the main kinds. To start building, see [building networks](buildingBasics).

<img src="/assets/images/networkModels.svg" alt="Free neurons, collections, arrays and matrices, tensor layers, and subnetworks are all network models, which can be selected, edited, connected, randomized, copied, and saved in the same way" style="width:600px;"/>

# Main Object Types

## Free Neurons and Synapses

Free neurons and synapses are "classic" Simbrain: nodes and connections arranged in any way with a familiar point-and-click interface, each with its own rule. See [neurons](neurons/) and [synapses](synapses/).

<img src="/assets/images/freeNodes.png" alt="Free neurons connected by individual synapses" style="width:300px;"/>

## Neuron Collections and Synapse Groups

Free neurons and synapses can be grouped into [neuron collections](neuroncollections/) and [synapse groups](synapsegroups). A neuron collection is a lightweight wrapper for labeling neurons, moving them as a unit, and connecting them to other layers.

<img src="/assets/images/neuronCollections.png" alt="Two overlapping neuron collections, each with a green interaction box" style="width:300px;"/>

## Neuron Arrays and Weight Matrices

[Neuron arrays and weight matrices](arraysMatrices) are the array-based alternative, standard in modern neural networks. They are much faster and more conventional, though less intuitive at first. Neuron collections and neuron arrays can be connected to each other.

<img src="/assets/images/neuronArrayWeightMatrix.png" alt="A neuron array connected to another by a weight matrix" style="width:450px;"/>

## Tensor Layers and Convolutional Neural Networks

Tensor layers hold image-like data with channel, height, and width dimensions, and can be connected by convolution, pooling, and flattening connectors to build [convolutional neural networks](convolutionalNeuralNetworks).

<img src="/assets/images/cnn/tensor.png" alt="A tensor layer drawn as a stack of channel images" style="width:250px;"/>

## Subnetworks

[Subnetworks](subnetworks/) are combinations of network models, such as neurons, neuron arrays, and tensor layers, with their own data and update, such as backprop networks and restricted Boltzmann machines.

<img src="/assets/images/rbm.png" alt="A restricted Boltzmann machine subnetwork with visible and hidden layers" style="width:550px;"/>
