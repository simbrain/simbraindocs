---
title: Plots
layout: default
has_children: true
nav_order: 65
---

# Plots

Plots show values from other components, usually network activations, as they change. Add one from `Insert > New plot`{: .ui} or the plot button in the toolbar.

A plot shows nothing until it is [coupled](../workspace/couplings) to something. The easiest way is from a network object's right-click menu, which can create a plot that is already coupled, such as `Plot activations`{: .ui}. Some plots take a single number per series and some an array.

Because of [workspace update](../workspace/workspaceUpdate), a plot shows its source one iteration late. To show it in the same iteration, use `File > Edit update sequence...`{: .ui} to replace the default action with actions that update the network, then the coupling, then the plot.

Series colors across all plots are set in [plot preferences](plotPreferences).

# Zooming and Panning

Time series, recurrence, raster, projection, and heat map charts can be zoomed and panned:

- Scroll to zoom around the pointer
- Drag a rectangle to zoom to it
- <kbd>Cmd/Ctrl</kbd>+drag to pan
- Use the zoom in, zoom out, and reset buttons in the toolbar. Reset returns to automatic bounds.

A plot can hold more values than its window has pixels, as when a heat map has more rows than pixels or a bar chart has many bars. Some values then do not show on screen, though they are still in the plot. Zoom in or enlarge the window to see them.

# Common Menus

Every plot's `File`{: .ui} menu can import and export the plot as XML. Its `Edit`{: .ui} menu opens the plot's preferences.

<span id="jfreechart-right-click-menu"></span>Right-clicking most plots, other than pixel plots, opens a menu for copying the chart, saving it as a PNG, printing it, zooming, and editing its titles, axes, fonts, and colors.
