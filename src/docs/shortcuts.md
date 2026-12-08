---
title: Keyboard Shortcuts
layout: default
has_children: false
nav_order: 8
---

# Keyboard Shortcuts

This page provides a comprehensive reference to keyboard shortcuts in Simbrain, organized by component.

## Using Shortcuts

Component-specific shortcuts only work when that component is in focus. Click on the component window first. Many actions also appear in menus and toolbars where you can hover to see their shortcuts. In this documentation, `Cmd/Ctrl` means the Command key (⌘) on Mac and the Control key on Windows and Linux.

## Most Important Shortcuts

These network shortcuts are the ones worth learning first. See [Useful Sequences](#useful-sequences) for common combinations.

- **p:** Add a neuron where you last clicked
- **n:** Select all [neurons](network/neurons/)
- **a:** Select all objects (neurons and weights)
- **w:** Select all [weights](network/synapses/)
- **1-2 and 1-3 tricks:** Quick ways to connect neurons. See [Quick-Connect](network/buildingBasics#quick-connect-1-2-and-1-3-tricks)
- **Spacebar:** Iterate the network once
- **k:** Clear all neuron activations
- **s / d:** Selection mode and [wand mode](network/wand/)

## Desktop and Workspace

These shortcuts work at the desktop level (when no component is focused) or affect the entire [workspace](workspace/):

- **Cmd/Ctrl-N:** Create a new [network](network/)
- **Cmd/Ctrl-O:** Open a workspace file
- **Cmd/Ctrl-S:** Save the current workspace
- **Cmd/Ctrl-K:** Clear desktop (remove all components)
- **Cmd/Ctrl-Q:** Quit Simbrain
- **Spacebar:** Iterate workspace once
- **F6:** Run workspace continuously
- **Escape:** Stop workspace

## All Components

These shortcuts work for any component when it has focus:

- **Cmd/Ctrl-O:** Open a file of the appropriate type for this component
- **Cmd/Ctrl-S:** Save the current component
- **Cmd/Ctrl-W:** Close the component

## Network Component

### Selection and Navigation

- **n:** Select all [neurons](network/neurons/)
- **w:** Select all [weights](network/synapses/)
- **a:** Select all objects (neurons and weights)
- **Cmd/Ctrl-A:** Select all objects (alternative)
- **Cmd/Ctrl-Shift-E:** Select all excitatory synapses
- **Cmd/Ctrl-Shift-I:** Select all inhibitory synapses
- **Escape:** Clear selection and remove source neuron designations
- **s:** Selection mode (default mode)
- **d:** [Wand mode](network/wand/) (paint activation patterns for testing). Press repeatedly to cycle through wand actions. S and D are adjacent, making it easy to switch between selection and wand modes
- **Shift-D:** In wand mode, cycle backward through wand actions
- **x:** In wand mode, swap the primary and secondary wand actions
- **Shift-drag:** In wand mode, apply the secondary wand action
- **h:** Pan mode
- **t:** Add a text annotation

### Creating Objects

- **p:** Add a single neuron where you last clicked
- **N:** Open dialog to add multiple neurons at once
- **Y:** Add [neuron array](network/arraysMatrices) dialog
- **g:** Create a new [neuron collection](network/neuroncollections/) from scratch
- **Cmd/Ctrl-G:** Add selected neurons to a neuron collection

### Editing and Modifying

- **Cmd/Ctrl-E:** Edit properties of selected objects
- **Cmd/Ctrl-C:** Copy selected items
- **Cmd/Ctrl-V:** Paste copied items
- **Cmd/Ctrl-X:** Cut selected items
- **Cmd/Ctrl-D:** Duplicate selected items
- **Cmd/Ctrl-Z:** [Undo](network/buildingBasics#undoredo-capabilities) last structural change
- **Cmd/Ctrl-Y** or **Cmd/Ctrl-Shift-Z:** [Redo](network/buildingBasics#undoredo-capabilities) last undone action
- **Delete/Backspace:** Delete selected items

### Connecting Neurons

- **1:** Set selected neurons as source neurons (red halos)
- **2:** Connect source neurons to selected target neurons (all-to-all)
- **Shift-2:** Same as 2 but allows self-connections
- **3:** Open custom [connection](network/connections/) dialog

### Modifying Values

- **r:** [Randomize](utilities/randomizers) selected objects (neurons, weights, neuron collections, subnetworks). The randomizer used depends on what is selected: Subnetworks use the subnetwork's built-in randomizers (configurable in the subnetwork's properties). Manually selected weights or weight matrices or individual neurons or synapses use the weight or activation randomizer configured in [network preferences](network/ui/networkPreferences#randomizers)
- **Cmd/Ctrl-B:** Randomize biases of selected neurons
- **c:** Clear selected object activations (set to 0). Works on neurons, neuron collections, and subnetworks
- **k:** Clear all neuron activations (selects them first, then clears)
- **Shift-C:** Clear selected neurons and weights (sets weights to 0, use with caution)
- **Shift-F:** Toggle [clamping](network/neurons/#clamping) on selected neurons
- **Up/Right arrows:** Increment selected neuron activations
- **Down/Left arrows:** Decrement selected neuron activations
- **Shift + Arrows:** Nudge selected objects (move them a few pixels)

### Running and Testing

- **Spacebar:** Iterate the network once (single step)
- **5:** Toggle weight visibility (improves performance when off)

### Layout and View

- **Cmd/Ctrl-L:** Apply [layout](network/ui/layouts) to selected neuron collection
- **Cmd/Ctrl-0:** Reset zoom to 100%
- **Cmd/Ctrl-+** or **Cmd/Ctrl-=:** Zoom in
- **Cmd/Ctrl--** or **Cmd/Ctrl-_:** Zoom out

### Advanced

- **Cmd/Ctrl-R:** [Weight randomization](network/synapses/synapseAdjustment) dialog (with synapses selected)
- **Cmd/Ctrl-T:** Toggle visibility of selected [synapse groups](network/synapsegroups)
- **Cmd/Ctrl-M:** Create [supervised model](network/learning/supervisedModels) from selected layers
- **Cmd/Ctrl-,:** [Network preferences](network/ui/networkPreferences)
- **Alt-R:** Toggle vertical/horizontal layout for neuron arrays
- **Alt-D:** Print debug info to console (terminal only)
- **Shift-I:** Diagonalize selected weight matrices

## Odor World

See [Odor World](worlds/odorworld) for more details.

- **Cmd/Ctrl-A:** Select all entities
- **Cmd/Ctrl-P:** Add agent (mouse by default)
- **p:** Add entity (cheese by default)
- **Delete/Backspace:** Delete selected entities
- **Cmd/Ctrl-E:** Edit selected entity
- **t:** Show or hide trails
- **Cmd/Ctrl-,:** World preferences
- **Cmd/Ctrl-0:** Reset zoom to 100%
- **Cmd/Ctrl-+** or **Cmd/Ctrl-=:** Zoom in
- **Cmd/Ctrl--** or **Cmd/Ctrl-_:** Zoom out

## Image World

See [Image World](worlds/imageworld) for more details.

- **A:** Previous image in album
- **D:** Next image in album
- **S:** Take snapshot (add current image to album)

## Text World

See [Text World](worlds/textworld) for more details.

- **Cmd/Ctrl-F:** Find and replace
- **Cmd-Backspace:** Delete to the start of the line (Mac)

## Useful Sequences

- p, then [1-2 trick](network/buildingBasics#1-2-trick-quick-default-connections) to connect neurons
- N, 1, Shift-2, A, R for a quick recurrent network
- k to clear all activations
- n or w, then R, C, or arrows, then Spacebar to test

