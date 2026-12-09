---
title: Pie Chart
layout: default
parent: Plots
has_children: false
nav_order: 95
---

# Pie Chart

A [pie chart](https://en.wikipedia.org/wiki/Pie_chart) shows the relative sizes of a set of values, such as how activation is spread across a group of neurons. Slices are sized by absolute value, so a large negative value takes as much of the pie as a large positive one.

<img src="../../assets/images/pieChart.png" alt="Pie chart of four neuron activations, sized by absolute value" style="width:360px;"/>

# Preferences

- **Empty pie threshold**: When the sum of absolute values is below this threshold, the chart shows a single "Empty pie" slice, so values near zero are not shown as misleading proportions. Set it to 0 to always show proportions.
