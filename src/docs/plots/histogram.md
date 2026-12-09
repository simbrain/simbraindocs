---
title: Histogram
layout: default
parent: Plots
has_children: false
nav_order: 85
---

# Histogram

A [histogram](https://en.wikipedia.org/wiki/Histogram) shows how a set of values is distributed, such as the activations of a neuron array or the strengths of a weight matrix as a network runs or trains. Bins divide the range of the data equally.

In this example, many neurons are at their minimum and maximum values, because bounded neurons are clipped at their bounds.

<img src="../../assets/images/histogram.png" alt="Histogram of activations with tall bars at the minimum and maximum values" style="width:420px;"/>

Several datasets can be shown at once, each in its own color, as in the [synapse adjustment dialog](../network/synapses/synapseAdjustment).

# Panel Controls

- **# of bins** and **Set bins**: Enter a number of bins and apply it
- **Clear**: Remove all data
