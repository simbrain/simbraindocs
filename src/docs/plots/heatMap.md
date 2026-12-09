---
title: Heat Map
layout: default
parent: Plots
has_children: false
nav_order: 80
---

# Heat Map

A heat map records a vector of continuous values at each workspace update and displays the result as a color-coded image. Time runs along the horizontal axis, and each row represents one element of the incoming vector. 

<img src="/assets/images/heatMapNematode.png" alt="Heat map of activity in a nematode thermotaxis simulation" style="width:700px;"/>

Like a [raster plot](rasterPlot), a heat map shows how a population changes over time. Raster plots mark discrete spikes or threshold crossings, while heat maps retain and display continuous values. This makes steady activity immediately visible: in this example AIZ stays near zero, AIY remains weakly positive, and AIB stays more strongly positive. The changing color bands also make periodicity and phase relationships easy to compare. Here the CPG repeats about every eight time steps, while VMN and DMN repeat about every ten, so the CPG oscillates about 25 percent faster.

Each update adds one column. When the source has names for its values, such as neuron labels, they are shown as row labels.

## Preferences

- **Color map**: Selects how values are mapped to colors. Options are Jet, Hot, Grayscale, and Cool to hot.

- **Auto range**: Expands the color range to cover the values currently retained in the plot. The range remains symmetric around zero so the midpoint color has a consistent meaning.

- **Color range lower bound** and **Color range upper bound**: Set the fixed color range when Auto range is off. Simbrain uses their larger magnitude to maintain a symmetric range around zero.

- **Fixed width**: Keep only the most recent time steps

- **Window size**: Number of time steps kept when Fixed width is on
