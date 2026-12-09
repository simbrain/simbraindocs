---
title: Quick Start
layout: default
has_children: false
nav_order: 7
---

# Quick Start

The fastest way to see Simbrain in action is to run pre-built [simulations](simulations/) from the `Simulations` menu. Open one and press play in the workspace toolbar to watch it run. This guide covers basic workflows for building and running networks. For more details on building networks, see [Building Basics](network/buildingBasics). For a comprehensive list of keyboard shortcuts across all components, see the [Keyboard Shortcuts](shortcuts) reference page.

If you are going to invest time in learning one thing, we suggest the [keyboard shortcuts](shortcuts). They are extremely useful and a preferred way to do things in Simbrain.

## Info Panels and Hints

When you first launch Simbrain, hints suggest where to start, such as running a simulation and following the Activities section of its guide. Check *Do not show again* to hide it for good. To see hidden hints again, use `File > Reset hints`.

Many simulations include sidebar info panels that explain what the simulation demonstrates and how to interact with it. These panels appear on the side of the workspace and contain helpful documentation specific to each simulation. You can:
- Toggle the info panel visibility using `View > Show/hide info panel` or the info panel button in the toolbar
- Control whether info panels appear by default in `File > Preferences > Workspace preferences > Show info dock by default`

You can keep these sidebar panels visible when exploring simulations; they provide useful context and instructions for understanding what you're seeing.

## Working with Networks

Most of these operations require a [network](network/) window to be in focus (click on it first).

### Creating and selecting objects

- Press <kbd>p</kbd> to add [neurons](network/neurons/) one at a time. They appear where you last clicked.
- Use `Insert > Add neurons...` to add multiple neurons at once via dialog.
- Press <kbd>n</kbd> to select all neurons. Selected objects show green halos.
- Press <kbd>w</kbd> to select all [weights](network/synapses/) (synapses).
- Press <kbd>a</kbd> to select all objects (neurons and weights).
- Use the mouse to lasso around objects to select them.

### Modifying objects

- Press <kbd>r</kbd> to [randomize](utilities/randomizers) selected objects. Try this several times to see different random values. Some subnetworks (like Hopfield) use their own built-in randomizers instead of the default network preference randomizers.
- Press the arrow keys (up or right to increment, down or left to decrement) to adjust activation values of selected neurons and synapse strengths.
- Press <kbd>c</kbd> to clear selected neuron activations (set to zero). For weights, use <kbd>Shift+C</kbd>.
- Press <kbd>Shift+F</kbd> to toggle [clamping](network/neurons/#clamping) on selected neurons. Clamped neurons don't update.
- <kbd>Cmd/Ctrl+C</kbd> to copy, <kbd>Cmd/Ctrl+V</kbd> to paste, <kbd>Cmd/Ctrl+D</kbd> to duplicate.
- Press <kbd>Delete</kbd> or <kbd>Backspace</kbd> to delete selected objects.

### Connecting neurons: the "1-2 and 1-3 tricks"

This is one of the most useful techniques in Simbrain for quickly building networks. See [Building Basics](network/buildingBasics#quick-connect-1-2-and-1-3-tricks) for details. The basic workflow:

1. Select one or more source neurons
2. Press <kbd>1</kbd> to designate them as sources (red halos appear)
3. Select one or more target neurons
4. Press <kbd>2</kbd> to connect all sources to all targets
5. Press <kbd>Esc</kbd> to clear source designations when done

To create a fully connected recurrent network, press <kbd>n</kbd> to select all neurons, then <kbd>1</kbd>, then <kbd>2</kbd>. This connects all neurons to all others (including themselves). Try it with 9 neurons: create them with `Insert > Add neurons...`, press <kbd>n</kbd>, <kbd>1</kbd>, <kbd>2</kbd>, then <kbd>w</kbd>, <kbd>r</kbd> to randomize weights and <kbd>n</kbd>, <kbd>r</kbd> to randomize activations. Press <kbd>Space</kbd> repeatedly to see the dynamics.

### Running networks

- Press <kbd>Space</kbd> to iterate the network once (single step).
- Use the play button to run continuously. Press stop or <kbd>Esc</kbd> to halt.
- Press <kbd>k</kbd> to clear all neuron activations. This is useful combined with randomization: <kbd>k</kbd> then <kbd>r</kbd>.

For more on how network updates work, see [Network Update](network/updateLogic) and [Workspace Update](workspace/workspaceUpdate).

## Useful Network Examples

### Editing neuron properties

1. Select some neurons
2. Press <kbd>Cmd/Ctrl+E</kbd> or double-click to open the property dialog
3. Try changing properties like the clamped setting or [activation function](network/neurons/)
4. Click OK and iterate to see the effects

### Editing weight properties

1. Press <kbd>w</kbd> to select all weights
2. Press <kbd>Cmd/Ctrl+E</kbd> to open the weight properties dialog
3. Try changing the [learning rule](network/synapses/) to Hebbian
4. Press <kbd>a</kbd> then <kbd>r</kbd> to randomize everything
5. Press play and periodically press <kbd>a</kbd> then <kbd>r</kbd>. Watch the weights change size as they learn.

## Connecting Components with Couplings

[Couplings](workspace/couplings) allow you to connect different components together, such as linking network activations to plot visualizations.

### Plotting neuron activation over time

1. Create a network and add some neurons
2. Select the neurons, right-click one, and select `Time series plot of ...`. This creates a [time series plot](plots/timeSeries) coupled to the neurons.
3. Run the network and watch the plot track the neuron's activation

For better visualization, you can turn off auto-range in the time series preferences and manually set bounds.

### Visualizing network state in a bar chart

1. Create a network with several neurons
2. Create a [bar chart](plots/barChart) from `Insert > New plot > Bar chart`
3. Open the [coupling manager](workspace/couplings) with `View > Open coupling manager`
4. On the left, select your network and highlight the neurons
5. On the right, select your bar chart and highlight the bars
6. Click `Add coupling(s)`
7. Run the workspace and observe the bar chart update with neuron activations

### Using projection plots

[Projection plots](plots/projectionPlot) visualize high-dimensional network state in 2D or 3D. To set one up:

1. Create a projection plot from `Insert > New plot > Projection plot`
2. Open the coupling manager
3. Select neurons on the left and dimensions on the right
4. Click `Add coupling(s)`

Each network update creates a point in the projection plot. If you couple more than 25 neurons, use the add dimension button in the projection plot first.

## Useful Key Sequences

These combinations are especially powerful for quickly building and testing networks:

- <kbd>n</kbd> then <kbd>c</kbd>: Clear all neurons (set them to 0)
- <kbd>n</kbd> then <kbd>r</kbd>: Randomize all neurons
- <kbd>w</kbd> then <kbd>r</kbd>: Randomize all weights
- <kbd>a</kbd> then <kbd>r</kbd>: Randomize everything (neurons and weights)
- <kbd>k</kbd> then <kbd>r</kbd>: Clear then randomize neurons (quick reset)
- <kbd>n</kbd> then <kbd>1</kbd> then <kbd>2</kbd>: Quick recurrent network (select all neurons, mark as sources, connect all-to-all)