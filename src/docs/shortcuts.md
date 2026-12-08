---
title: Keyboard Shortcuts
layout: default
has_children: false
nav_order: 8
---

# Keyboard Shortcuts

This page provides a comprehensive reference to keyboard shortcuts in Simbrain, organized by component.

## Using Shortcuts

Component-specific shortcuts only work when that component is in focus. Click on the component window first. Many actions also appear in menus and toolbars where you can hover to see their shortcuts. In this documentation, <kbd>Cmd/Ctrl</kbd> means the Command key (⌘) on Mac and the Control key on Windows and Linux.

## Most Important Shortcuts

These network shortcuts are the ones worth learning first. See [Useful Sequences](#useful-sequences) for common combinations.

- <kbd>p</kbd>: Add a neuron where you last clicked
- <kbd>n</kbd>: Select all [neurons](network/neurons/)
- <kbd>a</kbd>: Select all objects (neurons and weights)
- <kbd>w</kbd>: Select all [weights](network/synapses/)
- <kbd>1</kbd> <kbd>2</kbd> and <kbd>1</kbd> <kbd>3</kbd> tricks: Quick ways to connect neurons. See [Quick-Connect](network/buildingBasics#quick-connect-1-2-and-1-3-tricks)
- <kbd>Space</kbd>: Iterate the network once
- <kbd>k</kbd>: Clear all neuron activations
- <kbd>s</kbd> / <kbd>d</kbd>: Selection mode and [wand mode](network/wand/)

## Desktop and Workspace

These shortcuts work at the desktop level (when no component is focused) or affect the entire [workspace](workspace/):

- <kbd>Cmd/Ctrl+N</kbd>: Create a new [network](network/)
- <kbd>Cmd/Ctrl+O</kbd>: Open a workspace file
- <kbd>Cmd/Ctrl+S</kbd>: Save the current workspace
- <kbd>Cmd/Ctrl+K</kbd>: Clear desktop (remove all components)
- <kbd>Cmd/Ctrl+Q</kbd>: Quit Simbrain
- <kbd>Space</kbd>: Iterate workspace once
- <kbd>F6</kbd>: Run workspace continuously
- <kbd>Esc</kbd>: Stop workspace

## All Components

These shortcuts work for any component when it has focus:

- <kbd>Cmd/Ctrl+O</kbd>: Open a file of the appropriate type for this component
- <kbd>Cmd/Ctrl+S</kbd>: Save the current component
- <kbd>Cmd/Ctrl+W</kbd>: Close the component

## Network Component

### Selection and Navigation

- <kbd>n</kbd>: Select all [neurons](network/neurons/)
- <kbd>w</kbd>: Select all [weights](network/synapses/)
- <kbd>a</kbd>: Select all objects (neurons and weights)
- <kbd>Cmd/Ctrl+A</kbd>: Select all objects (alternative)
- <kbd>Cmd/Ctrl+Shift+E</kbd>: Select all excitatory synapses
- <kbd>Cmd/Ctrl+Shift+I</kbd>: Select all inhibitory synapses
- <kbd>Esc</kbd>: Clear selection and remove source neuron designations
- <kbd>s</kbd>: Selection mode (default mode)
- <kbd>d</kbd>: [Wand mode](network/wand/) (paint activation patterns for testing). Press repeatedly to cycle through wand actions. S and D are adjacent, making it easy to switch between selection and wand modes
- <kbd>Shift+D</kbd>: In wand mode, cycle backward through wand actions
- <kbd>x</kbd>: In wand mode, swap the primary and secondary wand actions
- <kbd>Shift</kbd>+drag: In wand mode, apply the secondary wand action
- <kbd>h</kbd>: Pan mode
- <kbd>t</kbd>: Add a text annotation

### Creating Objects

- <kbd>p</kbd>: Add a single neuron where you last clicked
- <kbd>y</kbd>: Add [neuron array](network/arraysMatrices) dialog
- <kbd>Cmd/Ctrl+G</kbd>: Add selected neurons to a neuron collection

### Editing and Modifying

- <kbd>Cmd/Ctrl+E</kbd>: Edit properties of selected objects
- <kbd>Cmd/Ctrl+C</kbd>: Copy selected items
- <kbd>Cmd/Ctrl+V</kbd>: Paste copied items
- <kbd>Cmd/Ctrl+X</kbd>: Cut selected items
- <kbd>Cmd/Ctrl+D</kbd>: Duplicate selected items
- <kbd>Cmd/Ctrl+Z</kbd>: [Undo](network/buildingBasics#undoredo-capabilities) last structural change
- <kbd>Cmd/Ctrl+Y</kbd> or <kbd>Cmd/Ctrl+Shift+Z</kbd>: [Redo](network/buildingBasics#undoredo-capabilities) last undone action
- <kbd>Delete</kbd> or <kbd>Backspace</kbd>: Delete selected items

### Connecting Neurons

- <kbd>1</kbd>: Set selected neurons as source neurons (red halos)
- <kbd>2</kbd>: Connect source neurons to selected target neurons (all-to-all)
- <kbd>Shift+2</kbd>: Same as 2 but allows self-connections
- <kbd>3</kbd>: Open custom [connection](network/connections/) dialog

### Modifying Values

- <kbd>r</kbd>: [Randomize](utilities/randomizers) selected objects (neurons, weights, neuron collections, subnetworks). The randomizer used depends on what is selected: Subnetworks use the subnetwork's built-in randomizers (configurable in the subnetwork's properties). Manually selected weights or weight matrices or individual neurons or synapses use the weight or activation randomizer configured in [network preferences](network/ui/networkPreferences#randomizers)
- <kbd>Cmd/Ctrl+B</kbd>: Randomize biases of selected neurons
- <kbd>c</kbd>: Clear selected object activations (set to 0). Works on neurons, neuron collections, and subnetworks
- <kbd>k</kbd>: Clear all neuron activations (selects them first, then clears)
- <kbd>Shift+C</kbd>: Clear selected neurons and weights (sets weights to 0, use with caution)
- <kbd>Shift+F</kbd>: Toggle [clamping](network/neurons/#clamping) on selected neurons
- <kbd>↑</kbd> or <kbd>→</kbd>: Increment selected neuron activations
- <kbd>↓</kbd> or <kbd>←</kbd>: Decrement selected neuron activations
- <kbd>Shift</kbd>+arrow keys: Nudge selected objects (move them a few pixels)

### Running and Testing

- <kbd>Space</kbd>: Iterate the network once (single step)
- <kbd>5</kbd>: Toggle weight visibility (improves performance when off)

### Layout and View

- <kbd>Cmd/Ctrl+L</kbd>: Apply [layout](network/ui/layouts) to selected neuron collection
- <kbd>Cmd/Ctrl+0</kbd>: Reset zoom to 100%
- <kbd>Cmd/Ctrl++</kbd> or <kbd>Cmd/Ctrl+=</kbd>: Zoom in
- <kbd>Cmd/Ctrl+-</kbd> or <kbd>Cmd/Ctrl+_</kbd>: Zoom out

### Advanced

- <kbd>Cmd/Ctrl+R</kbd>: [Weight randomization](network/synapses/synapseAdjustment) dialog (with synapses selected)
- <kbd>Cmd/Ctrl+T</kbd>: Toggle visibility of selected [synapse groups](network/synapsegroups)
- <kbd>Cmd/Ctrl+M</kbd>: Create [supervised model](network/learning/supervisedModels) from selected layers
- <kbd>Cmd/Ctrl+,</kbd>: [Network preferences](network/ui/networkPreferences)
- <kbd>Alt+R</kbd>: Toggle vertical/horizontal layout for neuron arrays
- <kbd>Alt+D</kbd>: Print debug info to console (terminal only)
- <kbd>Shift+I</kbd>: Diagonalize selected weight matrices

## Odor World

See [Odor World](worlds/odorworld) for more details.

- <kbd>Cmd/Ctrl+A</kbd>: Select all entities
- <kbd>Cmd/Ctrl+P</kbd>: Add agent (mouse by default)
- <kbd>p</kbd>: Add entity (cheese by default)
- <kbd>Delete</kbd> or <kbd>Backspace</kbd>: Delete selected entities
- <kbd>Cmd/Ctrl+E</kbd>: Edit selected entity
- <kbd>t</kbd>: Show or hide trails
- <kbd>Cmd/Ctrl+,</kbd>: World preferences
- <kbd>Cmd/Ctrl+0</kbd>: Reset zoom to 100%
- <kbd>Cmd/Ctrl++</kbd> or <kbd>Cmd/Ctrl+=</kbd>: Zoom in
- <kbd>Cmd/Ctrl+-</kbd> or <kbd>Cmd/Ctrl+_</kbd>: Zoom out

## Image World

See [Image World](worlds/imageworld) for more details.

- <kbd>a</kbd>: Previous image in album
- <kbd>d</kbd>: Next image in album
- <kbd>s</kbd>: Take snapshot (add current image to album)

## Text World

See [Text World](worlds/textworld) for more details.

- <kbd>Cmd/Ctrl+F</kbd>: Find and replace
- <kbd>Cmd+Backspace</kbd>: Delete to the start of the line (Mac)

## Useful Sequences

- <kbd>p</kbd>, then [1-2 trick](network/buildingBasics#1-2-trick-quick-default-connections) to connect neurons
- <kbd>n</kbd>, <kbd>1</kbd>, <kbd>Shift+2</kbd>, <kbd>a</kbd>, <kbd>r</kbd> for a quick recurrent network
- <kbd>k</kbd> to clear all activations
- <kbd>n</kbd> or <kbd>w</kbd>, then <kbd>r</kbd>, <kbd>c</kbd>, or arrow keys, then <kbd>Space</kbd> to test

