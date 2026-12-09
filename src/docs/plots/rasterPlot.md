---
title: Raster Plot
layout: default
parent: Plots
has_children: false
nav_order: 110
---

# Raster Plot

A raster plot shows spikes across a group of neurons over time. Each row is a neuron, and a dot at time $$t$$ in row $$i$$ means neuron $$i$$ spiked at time $$t$$. Vertical bands mean many neurons spiked together, a sign of synchrony or oscillation, and their spacing gives the frequency. In this example the neurons share an oscillating input.

<img src="../../assets/images/rasterPlot.png" alt="Raster plot of forty neurons whose spikes cluster in periodic vertical bands" style="width:500px;"/>

Non-spiking neurons can also be plotted. A dot is then shown whenever activation exceeds the [spike threshold](#spike-threshold).

# Panel Controls

- **Add**: Add another series, shown in its own color
- **Legend**: Hover over a series and click `✕` to remove it
- **Clear Graph Data**: Remove all data

# Preferences

- **Dot size**
- **<span id="fixed-width">Fixed width</span>**: Show only the most recent time steps. Otherwise all data are kept, which can use a lot of memory.
- **Window size**: Number of time steps shown when fixed width is on
- **<span id="spike-threshold">Spike threshold</span>**: For non-spiking neurons, activation above this value counts as a spike
