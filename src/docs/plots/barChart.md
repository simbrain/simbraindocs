---
title: Bar Chart
layout: default
parent: Plots
has_children: false
nav_order: 75
---

# Bar Chart

Shows an array of values as bars, using an [array coupling](../workspace/couplings#coupling-types). For example, it is often useful to show the activations of a group of neurons in a bar chart and watch how they change as the simulation runs, to get a sense of the relative activation of each neuron.

<img src="../../assets/images/barChart.png" alt="Bar chart of five positive and negative values" style="width:360px;"/>

# Preferences

- **Lower bound** and **Upper bound**: Range of the y-axis when auto range is off
- **Auto range**: Scale the y-axis to fit the largest bar. Because the bars always fill the window, small values can look large. Turn it off to compare magnitudes over time.
- **Bar color**
