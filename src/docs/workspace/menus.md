---
title: Menus
layout: default
parent: Workspace
has_children: false
nav_order: 30
---

# Menus

## File

- **Open workspace file (.zip)...**: Opens a workspace from a stored .zip file. That is, open a configuration of workspace components (networks, worlds, plots, etc.), couplings, and update actions. Keyboard shortcut: Cmd/Ctrl-O.

- **Save workspace**: Save the current workspace as a .zip file. All components, couplings, and update actions are saved. Keyboard shortcut: <kbd>Cmd/Ctrl+S</kbd>.

- **Save workspace as...**: Save the current workspace and specify a name for the file.

- **Clear desktop**: Remove all components and couplings from current workspace, and remove any additional windows from the desktop. Keyboard shortcut: <kbd>Cmd/Ctrl+K</kbd>.

- **Edit update sequence...**: Open the Edit Update Sequence dialog; see [update](update).

- **Preferences**: Submenu for the global preference dialogs: workspace [preferences](preferences), and default properties for networks, odor worlds, and plots.

- **Reset hints**: Hints hidden with Do not show again will appear again.

- **Quit Simbrain**: Exit the application. Keyboard shortcut: <kbd>Cmd/Ctrl+Q</kbd>.

## View

- **Open coupling manager...**: Open the [Coupling Manager](couplings.html) to create and manage couplings between components. Also available from the toolbar.

- **Bottom dock**: Show/hide bottom panels including Components, Terminal, and Performance tabs. See [Property Tabs](propertyTabs) for details.

- **Show/hide info panel**: Toggle visibility of info panel. This panel shows documentation and help content for various features. This option is only enabled when there is content to display.

- **Resize windows**: Resize all windows on screen so they fit on the current desktop. Helpful when windows get lost offscreen, or when opening a workspace created on a larger monitor than the one you are using.

- **Gather windows**: Places all desktop windows in the upper left corner of the desktop and resizes them. Helpful when windows get lost offscreen, or when opening a workspace created on a larger monitor than the one you are using.

- **Show component bounds...**: Open a dialog showing the current positions and sizes of all workspace components. This is useful when laying out a workspace manually and then transferring those bounds into a simulation script or sharing them with an AI assistant; see the fuller workflow discussion in [Simulations and Scripting](../simulations/).

## Insert

- **Network**: Insert a new [Network](../network/) component into the workspace. Keyboard shortcut: <kbd>Cmd/Ctrl+N</kbd>.

- **New plot > Bar chart**: Insert a new [Bar Chart](../plots/barChart).

- **New plot > Heat map**: Insert a new [Heat Map](../plots/heatMap).

- **New plot > Histogram**: Insert a new [Histogram](../plots/histogram).

- **New plot > Pie chart**: Insert a new [Pie Chart](../plots/pieChart).

- **New plot > Pixel plot**: Insert a new [Pixel Plot](../plots/pixelPlot).

- **New plot > Projection plot**: Insert a new [Projection Plot](../plots/projectionPlot).

- **New plot > Raster plot**: Insert a new [Raster Plot](../plots/rasterPlot).

- **New plot > Time series**: Insert a new [Time Series](../plots/timeSeries).

- **New world > Data World**: Insert a new [Data World](../worlds/dataworld.html).

- **New world > Odor World**: Insert a new [OdorWorld](../worlds/odorworld.html).

- **New world > Image World**: Insert a new [Image World](../worlds/imageworld.html).

- **New world > Text World**: Insert a new [Text World](../worlds/textworld.html).

- **Document viewer**: Insert a new [Document Viewer](../utilities/docviewer.html).

- **Console**: Insert a new Simbrain [Console](../utilities/terminal.html).

## Simulations

The `Simulations` menu is automatically populated with available simulations from the simulation framework. These are organized simulations that demonstrate various neural network concepts and can be invoked by selecting them from the menu. See [simulations](../simulations) for more information on creating and using simulations.

## Help

- **Documentation**: Open the main documentation page at [docs.simbrain.net](https://docs.simbrain.net/).

- **Quick start**: Open the [Quick Start](../quickstart.html) page with information about getting started with Simbrain.

- **Keyboard shortcuts**: Open the [Keyboard Shortcuts](../shortcuts.html) page with a comprehensive reference of all keyboard shortcuts organized by component.

- **Show/hide info panel**: Toggle visibility of the info panel. Same as `View > Show/hide info panel`.

- **Credits**: Open the Simbrain credits page.

- **About Simbrain** (non-macOS only): Display version and build information. On macOS, use the native About menu in the application menu.
