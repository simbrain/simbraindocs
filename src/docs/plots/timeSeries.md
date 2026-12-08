---
title: Time Series
layout: default
parent: Plots
has_children: false
nav_order: 115
---

# Time Series

A [time series plot](https://en.wikipedia.org/wiki/Time_series) allows you to track changes in a set of variables over time. Time is represented on the x-axis. Here time corresponds to simulation time in Simbrain. For example, the spike pattern of a [spiking neuron](../network/spikingneurons.md) can be viewed by attaching the spiking neuron to a time series plot, as in this example. 

<img src="../../assets/images/timeSeries.png" alt="A spiking neuron driven by a clamped input, next to a time series of its membrane potential showing regular spikes" style="width:600px;"/> <br />

# Panel Controls

- **Add**: Add a time series to the plot.
- **Legend**: Click a series' swatch or name to hide or show it. A hidden series is drawn with a hollow swatch and muted name. It keeps recording data, but auto range ignores it and its recurrence plot is hidden. Hover over an entry and click the `✕` to remove that series.
- **Clear**: Clear all data from the plot.
- **Plot properties**: Open the properties dialog for the plot.
- **Zoom in**, **Zoom out**, **Reset view**: See [zooming and panning](.#zooming-and-panning).
- View, mode, and threshold controls for [recurrence plots](#recurrence-plots).

# Preferences
- **Auto range**: When selected, the y-axis is automatically scaled so that the series with the greatest magnitude fits inside the window. It can be useful to turn this off to get a better sense of overall changes in magnitude, since while it is on they will fill up the window.

When auto range is enabled, the y-axis continuously adjusts to fit the current data range. This can create a misleading impression that values are changing more dramatically than they actually are. For example, when tracking training error, auto-range can make it appear that error is improving significantly when in fact the scale is simply adjusting to show smaller values more prominently. This same issue can occur in [bar charts](barChart) where relative values can appear misleadingly large or small. To address this, you can use the auto range bounds settings below to constrain how much the range can adjust, or turn off auto range entirely and set fixed bounds using Range Lower Bound and Range Upper Bound.

- **Range lower bound**: Minimum value of the y-axis (when auto range is off).
- **Range upper bound**: Maximum value of the y-axis (when auto range is off).
- **Auto range minimum upper bound**: When auto range is on and this option is enabled, if the computed maximum value is less than this bound, the range will be set to this value. This prevents the range from becoming too small and helps maintain a consistent scale for better comparison over time.
- **Auto range maximum lower bound**: When auto range is on and this option is enabled, if the computed minimum value is greater than this bound, the range will be set to this value. This prevents the range from shifting upward too much and helps maintain a consistent scale.
- **Fixed width**: When selected, maintains a fixed amount of time points displayed in the plot.
- **Window size**: Width of the x-axis (number of time points to display when fixed width is enabled).

# Recurrence Plots

A [recurrence plot](https://en.wikipedia.org/wiki/Recurrence_plot) shows when a series returns to states it visited before. Each series gets a square plot with time on both axes. A cell at (i, j) is marked when the states at times i and j are close. Repeating patterns show up as diagonal lines, and fixed points as filled blocks.

Use the `View` menu or the toolbar to show the time series only, the time series with recurrence plots below it, or the recurrence plots only. With more than one series, each gets its own tab. Recurrence plots cover the same window as the time series.

These settings are on the `Recurrence` tab of the plot's properties:

- **Mode**: Threshold marks pairs of times whose states are within the threshold distance, in the series' color. Spectrum colors every pair by its distance and adds a colorbar.
- **Threshold**: Fraction of the largest pairwise distance within which two states count as recurrent. Enabled in threshold mode.
- **Color map**: How distances map to colors. Enabled in spectrum mode. The default for new plots is set in [plot preferences](plotPreferences).
- **Embedding dimension**: Number of consecutive samples treated as one state, using [time-delay embedding](https://en.wikipedia.org/wiki/Takens%27s_theorem). A value of 1 compares raw values.
- **Embedding delay**: Lag in samples between the components of each embedded state. Enabled when the embedding dimension is greater than 1.

# Menus

## File

- **Import from xml**: Load a previously saved time series.
- **Export to xml**: Save the current time series.
- **Rename**: Rename the time series window.
- **Close**: Close the time series window.

## Edit

- **Plot properties**: See [preferences](#preferences).

## View

Choose what the window shows: *Time series only*, *Time series and recurrence*, or *Recurrence only*.

## Help

- **Help**: Link to Simbrain Documentation

## Right-Click Menu

- The context menu is a [JFreeChart menu](./#jfreechart-right-click-menu).
