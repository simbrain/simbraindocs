---
title: Time Series
layout: default
parent: Plots
has_children: false
nav_order: 115
---

# Time Series

A [time series plot](https://en.wikipedia.org/wiki/Time_series) shows how values change over simulation time, such as the membrane potential of a [spiking neuron](../network/spikingneurons).

<img src="../../assets/images/timeSeries.png" alt="A spiking neuron driven by a clamped input, next to a time series of its membrane potential showing regular spikes" style="width:600px;"/>

# Panel Controls

- **Add**: Add a series
- **Legend**: Click a series to hide it. A hidden series keeps recording but is ignored by auto range, and its recurrence plot is hidden. Hover over a series and click `✕` to remove it.
- **Clear**: Remove all data
- **Zoom in**, **Zoom out**, **Reset view**: See [zooming and panning](.#zooming-and-panning)
- View, mode, and threshold controls for [recurrence plots](#recurrence-plots)

# Preferences

- **Auto range**: Scale the y-axis to fit the data. Because the data always fill the window, small changes can look large. Training error, for example, can seem to keep falling when only the scale is changing. Use the bounds below, or turn auto range off, to keep a steady scale.
- **Range lower bound** and **Range upper bound**: Range of the y-axis when auto range is off
- **Auto range minimum upper bound**: With auto range on, the top of the range never falls below this value
- **Auto range maximum lower bound**: With auto range on, the bottom of the range never rises above this value
- **Fixed width**: Show only the most recent time steps
- **Window size**: Number of time steps shown when fixed width is on

# Recurrence Plots

A [recurrence plot](https://en.wikipedia.org/wiki/Recurrence_plot) shows when a series returns to states it visited before. Each series gets a square plot with time on both axes. A cell at (i, j) is marked when the states at times i and j are close. Repeating patterns show up as diagonal lines, and fixed points as filled blocks.

Use the `View`{: .ui} menu or the toolbar to show the time series only, the time series with recurrence plots below it, or the recurrence plots only. With more than one series, each gets its own tab. Recurrence plots cover the same window as the time series.

<img src="../../assets/images/timeSeriesRecurrence.png" alt="An oscillating neuron and a noisy neuron plotted together, with the oscillator's recurrence plot below repeating in a regular lattice" style="width:440px;"/>

These settings are on the *Recurrence* tab of the plot's properties:

- **Mode**: Threshold marks pairs of times whose states are within the threshold distance, in the series' color. Spectrum colors every pair by its distance and adds a colorbar.
- **Threshold**: Fraction of the largest pairwise distance within which two states count as recurrent. Enabled in threshold mode.
- **Color map**: How distances map to colors. Enabled in spectrum mode. The default for new plots is set in [plot preferences](plotPreferences).
- **Embedding dimension**: Number of consecutive samples treated as one state, using [time-delay embedding](https://en.wikipedia.org/wiki/Takens%27s_theorem). A value of 1 compares raw values.
- **Embedding delay**: Lag in samples between the components of each embedded state. Enabled when the embedding dimension is greater than 1.
