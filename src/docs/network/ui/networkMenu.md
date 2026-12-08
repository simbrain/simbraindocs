---
title: Network Menus and Toolbars
layout: default
parent: UI and Tools
grand_parent: Networks
has_children: false
nav_order: 10
---

# Network Menus and Toolbars

This page describes the menu items, keyboard shortcuts, and toolbar actions available in the network component. Many actions are conditionally enabled based on the current selection and network state.

## File Menu

- **Import from xml**: Import a network file
- **Export to xml**: Export the network to a file
- **Rename**: Rename this network component
- **Edit update sequence**: Open the dialog for editing the network [update sequence](../updateLogic)
- **[Network name] properties**: Edit properties that apply only to this network
- **Close**: Close this network window

## Edit Menu

- **Undo**: Undo the last [structural change](../buildingBasics#undoredo-capabilities) (<kbd>Cmd/Ctrl+Z</kbd>)
- **Redo**: Redo the last undone action (<kbd>Cmd/Ctrl+Y</kbd> or <kbd>Cmd/Ctrl+Shift+Z</kbd>)
- **Undo history**: Show all undo and redo operations, allowing you to jump to any previous state
- **Cut**: Cut selected network elements (<kbd>Cmd/Ctrl+X</kbd>)
- **Copy**: Copy selected network elements (<kbd>Cmd/Ctrl+C</kbd>)
- **Paste**: Paste network elements from the clipboard (<kbd>Cmd/Ctrl+V</kbd>)
- **Duplicate**: Duplicate selected elements (<kbd>Cmd/Ctrl+D</kbd>)
- **Delete**: Delete selected elements (<kbd>Backspace</kbd> or <kbd>Delete</kbd>)
- **Edit selected models**: Edit properties of the current selection (<kbd>Cmd/Ctrl+E</kbd>). The menu is named for what is selected. Its submenu has **All**, which edits everything selected at once, followed by one item per type of selected object, such as 5 neurons or 2 weight matrices.
- **Select**: Submenu with selection options
  - Select all (<kbd>a</kbd> or <kbd>Cmd/Ctrl+A</kbd>)
  - Select all weights (<kbd>w</kbd>)
  - Select all excitatory synapses (<kbd>Cmd/Ctrl+Shift+E</kbd>): Select synapses with positive strength
  - Select all inhibitory synapses (<kbd>Cmd/Ctrl+Shift+I</kbd>): Select synapses with negative strength
  - Select all neurons (<kbd>n</kbd>)
  - Select incoming weights
  - Select outgoing weights

## Insert Menu

- **Add neuron**: Add a single neuron to the network (<kbd>p</kbd>)
- **Add neurons**: Add multiple neurons with configurable layout and update rule
- **Add neuron collection**: Add a [neuron collection](../neuroncollections)
- **Add neuron array**: Add a [neuron array](../arraysMatrices) (<kbd>y</kbd>)
- **Add tensor layer**: Add a tensor layer (<kbd>Shift+T</kbd>)
- **Add classifier**: Add a [classifier](../subnetworks/classifier)
- **Add activation sequence**: Add an activation sequence
- **Add language model**: Add a pretrained [language model](../languageModels) (<kbd>Shift+L</kbd>)
- **Add tiny language model**: Add a small trainable [language model](../languageModels) (<kbd>Shift+M</kbd>)
- **Add subnetwork**: Submenu of [subnetwork](../subnetworks) types
  - Backprop
  - [BPTT (backprop through time)](../subnetworks/bptt)
  - Competitive network
  - Convolutional neural network
  - Feed forward network
  - Hopfield
  - Restricted Boltzmann machine
  - SOM network
  - SRN (simple recurrent network)
- **Add text**: Add a text annotation (<kbd>t</kbd>)

The last section builds models from the current selection. These items stay disabled until the needed objects are selected.

- **Create neuron collection from selection**: Group the selected neurons into a new [neuron collection](../neuroncollections) (<kbd>Cmd/Ctrl+G</kbd>)
- **Create supervised model**: Create a [supervised model](../learning/supervisedModels) from a source layer to a selected target layer (<kbd>Cmd/Ctrl+M</kbd>)
- **Create convolutional neural network**: Create a [convolutional neural network](../convolutionalNeuralNetworks) from a source tensor layer to a selected neuron array

## Connect Menu

Connections go from source neurons to target neurons. Mark the source neurons first, then select the targets and choose how to connect them. See [building basics](../buildingBasics#quick-connect-1-2-and-1-3-tricks).

- **Set source neurons**: Mark the selected neurons as sources (1)
- **Clear source neurons**: Remove all source neurons
- **Connect neurons**: Submenu that connects source to target neurons using a [connection strategy](../connections): All to all, Distance based, One to one, Fixed degree, or Sparse. Shortcuts are 2 to connect with the default strategy, Shift-2 to also allow self-connections, and 3 to choose a strategy in a dialog.
- **Connect selected objects with weight matrix**: Connect source and target neuron arrays with a [weight matrix](../arraysMatrices)
- **Connect selected neuron groups with synapse group**: Connect source and target neuron collections with a [synapse group](../synapsegroups)
- **Connect selected neurons with gap junction**: Create a bidirectional electrical coupling, a [gap junction](../gapJunctions), between two selected neurons

## Arrange Menu

- **Layout neurons**: Apply a [layout](layouts) to the selected neurons
- **Align**: Align selected nodes horizontally or vertically
- **Space**: Space selected nodes evenly, horizontally or vertically

## Actions Menu

- **Randomize selection**: Randomize selected elements (<kbd>r</kbd>)
- **Weight randomization dialog**: Open the [synapse adjustment](../synapses/synapseAdjustment) dialog for the selected weights (<kbd>Cmd/Ctrl+R</kbd>)
- **Add 100 nodes**: Quickly add 100 neurons
- **Add layered free neurons**: Add layers of free neurons, given the number of neurons in each layer
- **Apply grid layout to selected nodes**: Lay out selected neurons in a grid
- **Create sparse connection**: Connect source to target neurons sparsely, given a sparsity
- **Decay selected weights based on axon length**: Weaken selected weights according to the distance between their neurons, using a [decay function](../../utilities/decayFunctions)
- **Prune selected weights**: Remove selected weights whose absolute strength is below a threshold
- **Randomize polarity of selected neurons**: Randomly make selected neurons excitatory or inhibitory
- **Export Simbrain web format**: Export the network to a JSON file
- **Show network debug info**: Open a dialog with debug information about all network models in the current network. This is useful for inspection and for AI-assisted simulation iteration; see the longer workflow discussion in [Simulations and Scripting](../../simulations/).

## View Menu

- **Zoom**: Submenu for zoom controls
  - Zoom in (<kbd>Cmd/Ctrl++</kbd>)
  - Zoom out (<kbd>Cmd/Ctrl+-</kbd>)
  - Reset zoom (<kbd>Cmd/Ctrl+0</kbd>): Set zoom scale to 100% without fitting content
  - Auto-zoom: Continuously fit the network to the window as objects are added, moved, or removed
- **Toolbars**: Submenu to toggle the main toolbar and edit toolbar
- **Toggle weight visibility**: Show or hide free weights, those not in synapse groups (5)
- **<span id="only-show-synapses-when-spiking">Only show synapses when spiking</span>**: When enabled, synapses are hidden by default and only appear when their source neuron fires. Synapses briefly appear with a highlight color when spiking, making it easy to see which connections are actively transmitting signals. This is useful for visualizing large spiking networks where showing all connections would clutter the display. This feature is enabled by default in the spiking network simulation (`Simulations > Neuroscience > Networks > Spiking network`).
- **Show shape captions**: Show shapes under tensors, filter banks, and weight matrices
- **Display/edit matrix for free weights**: Show a weight matrix for the free weights connecting source neurons to selected target neurons
- **Show priority table**: Display a table of all network models and their update priorities

## Help Menu

Opens the network documentation at https://docs.simbrain.net/docs/network/.

## Context Menus

Right-clicking in the network panel opens a menu that depends on what was clicked.

### Empty Canvas Context Menu

- The items from the [Insert menu](#insert-menu)
- Cut, Copy, Paste, Duplicate
- The [Connect](#connect-menu) and [Arrange](#arrange-menu) submenus
- **[Network name] properties**: Edit properties that apply only to this network

### Neuron Context Menu

- Cut, Copy, Paste, Duplicate, Delete
- **Edit neurons**: Edit properties of the selected neurons, labeled with how many are selected (<kbd>Cmd/Ctrl+E</kbd>)
- The [Connect](#connect-menu) and [Arrange](#arrange-menu) submenus
- **Create neuron collection from selection**: Group the selected neurons into a new neuron collection
- **Select**: Select incoming or outgoing weights
- **Time series plot**: Create a time series plot coupled to the selected neurons' activations
- **Create input table**: Create an [input table](testInputs) for the selected neurons
- **Display/edit matrix for free weights**: Show the weight matrix for free weights from source neurons to the selected neurons
- **Create Neuron coupling**: Couple this neuron to other components (shown when one neuron is selected). See [couplings](../../workspace/couplings).
- **[Network name] properties**: Edit properties that apply only to this network

### Synapse Context Menu

- Cut, Copy, Paste, Duplicate, Delete
- **Edit synapses**: Edit properties of the selected synapses, labeled with how many are selected (<kbd>Cmd/Ctrl+E</kbd>)
- **Time series plot**: Create a time series plot coupled to the selected synapses' strengths
- **Create Synapse coupling**: Couple this synapse to other components (shown when one synapse is selected)

## Toolbars

Toolbars can be toggled on and off using the `View > Toolbars` menu.

### Main Toolbar

The main toolbar controls the edit mode and zoom level:

- **Select**: Select nodes and weights by clicking or lassoing (<kbd>s</kbd>). This is the default mode.
- **Pan**: Pan the view by clicking and dragging (<kbd>h</kbd>)
- **Wand palette**: Choose a [wand](../wand/) action. Press D to enter wand mode; press D again to cycle through wand actions.
- **Zoom in** and **Zoom out**
- **Auto-zoom**: Toggle continuous fit-to-window behavior. This is different from Reset zoom, which sets a fixed 100% scale. Also available from `View > Zoom > Auto-zoom`.

### Edit Toolbar

The edit toolbar provides quick access to common editing operations:

- **Undo**: Undo the last [structural change](../buildingBasics#undoredo-capabilities) (<kbd>Cmd/Ctrl+Z</kbd>)
- **Redo**: Redo the last undone action (<kbd>Cmd/Ctrl+Y</kbd> or <kbd>Cmd/Ctrl+Shift+Z</kbd>)
- **Add neuron**: Create a neuron at the last clicked position (<kbd>p</kbd>)
- **Delete**: Delete currently selected items (<kbd>Backspace</kbd> or <kbd>Delete</kbd>)
- **Clear**: Set all selected object activations to 0 (<kbd>c</kbd>). Works on neurons, neuron collections, and subnetworks. For weights, use <kbd>Shift+C</kbd>
- **Randomize**: Randomize selected objects (<kbd>r</kbd>). Works on neurons, weights, neuron collections, and subnetworks. Some subnetworks (like Hopfield and restricted Boltzmann machine) use their own built-in randomizers; others use the default randomizers from [network preferences](networkPreferences#randomizers)

## Additional Keyboard Shortcuts

Beyond the shortcuts listed above, the following keyboard shortcuts are available:

- Arrow keys: Increment or decrement selected neuron activations
- <kbd>Shift</kbd>+arrow keys: Nudge selected objects in the arrow direction
- <kbd>Esc</kbd>: Clear all selections and clear source neurons
- <kbd>Shift+F</kbd>: Toggle clamping on selected neurons
- <kbd>Alt+R</kbd>: Toggle vertical/horizontal layout for selected neuron arrays

For a complete reference of all network shortcuts and shortcuts for other components, see the [Keyboard Shortcuts](../../shortcuts) page.
