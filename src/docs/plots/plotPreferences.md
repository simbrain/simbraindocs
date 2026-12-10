---
title: Plot Preferences
layout: default
parent: Plots
has_children: false
nav_order: 102
---

# Plot Preferences

Plot preferences set the colors used across charts and the defaults for new plots. Open them from `File > Preferences > Plot preferences...`{: .ui} in the Simbrain desktop.

Most of these are defaults: a new plot copies them when it is created and saves its own values with the workspace, so changing a preference does not alter plots that already exist. Each plot's own settings are in its `Edit`{: .ui} menu. The series palette and line width are the exception: they apply whenever a chart is drawn.

## General

- **Series palette**: The colors used to tell plotted data apart. The first time series line, raster row, histogram, or pie slice gets the first color, the next gets the second, and so on. Options are Tableau 10, Okabe-Ito (colorblind safe), and Dark 2. Open time series and raster plots update immediately; histograms and pie charts use it for new data.
- **Line width**: Stroke width of time series lines

## Time Series

- **Fixed width**: If checked, new [time series](timeSeries) only show the most recent time steps
- **Window size**: Number of time steps shown when fixed width is used
- **Recurrence color map**: How distances are mapped to colors in [recurrence plots](timeSeries#recurrence-plots). Options are Jet, Hot, Grayscale, and Cool to hot.

## Heat Map

- **Color map**: How values are mapped to colors in new [heat maps](heatMap). Options are Jet, Hot, Grayscale, and Cool to hot.
- **Fixed width**: If checked, new heat maps only keep the most recent time steps
- **Window size**: Number of time steps kept when fixed width is used

## Raster

- **Dot size**: Size of dots in new [raster plots](rasterPlot)
- **Fixed width**: If checked, new raster plots only show the most recent time steps
- **Window size**: Number of time steps shown when fixed width is used

## Histogram

- **Bins**: Number of bins in new [histograms](histogram)
- **Opacity**: Opacity (0 to 255) of histogram bars, so overlapping series blend

## Pixel Plot

- **Invert brightness**: If checked, new [pixel plots](pixelPlot) show 0 as white and 1 as black

## Bar Chart

- **Bar color**: Bar color of new [bar charts](barChart)

## Projection

- **Hot color**: Color of the current point in new [projection plots](projectionPlot)
- **Base color**: Color of other points, set separately for the light and dark themes
- **Coloring highlight color**: Color that frequently visited (Frequency) or likely next (Markov) points are shaded toward
- **Show labels**: Show text labels associated with points
- **Connect points**: Draw lines between points
- **Use hot point**: If checked, the current point is drawn in the hot color
