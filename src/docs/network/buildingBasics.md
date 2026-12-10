---
title: Building Networks
layout: default
parent: Networks
has_children: false
nav_order: 10
---

# Building Networks

This page covers creating, selecting, connecting, and editing objects on the network canvas. For an overview, see the [building networks](https://www.youtube.com/watch?v=dvJvY1zVQUE) video. Most editing works as in a standard drawing program, and most actions have [keyboard shortcuts](ui/networkMenu) designed for fast editing.

# Creating Objects

Most objects are created from the `Insert`{: .ui} menu, in the menu bar or the right-click menu. Press <kbd>p</kbd> to add a neuron at the last position clicked. Pressing it repeatedly adds a line of neurons. New neurons are linear; double-click one to change its type. To create many neurons at once, with a chosen type and [layout](ui/layouts), use `Insert > Add neurons...`{: .ui}.

To group existing neurons into a [neuron collection](neuroncollections), select them and press <kbd>Cmd/Ctrl+G</kbd>.

# Navigating

Hold Shift and use the arrow keys to nudge selected objects. The nudge amount is set in [network preferences](ui/networkPreferences).

Zoom with the mouse wheel, a trackpad pinch, or `View > Zoom`{: .ui}. Auto-zoom, on by default, keeps fitting the network to the window as it changes, so turn it off before zooming in and panning around. Reset zoom sets a fixed 100% scale. When [Show numeric overlays](ui/networkPreferences#gui) is enabled, zooming in far enough shows numeric values on neuron arrays, weight matrices, and tensors.

To pan, hold Cmd/Ctrl and drag, or use the pan tool (<kbd>h</kbd>).

# Selecting Objects

Many operations apply to the current selection. In selection mode (<kbd>s</kbd>, the default), click an object or drag a lasso around several. Hold Shift to add or remove objects. Weights are easier to select by dragging the lasso across their lines than by clicking them. Groups are selected by their [interaction boxes](#interaction-boxes).

Press <kbd>n</kbd> to select all neurons, <kbd>w</kbd> for all weights, and <kbd>a</kbd> for everything.

# Interaction Boxes

Neuron collections, subnetworks, and many other objects have an interaction box. Drag it to move the object, right-click it for a menu, and double-click it to edit the object.

<img src="/assets/images/interactionBoxes.png" alt="A neuron collection with its labeled interaction box above it" style="width:260px;"/>

The color of the box shows what deleting it does. A green box, as on neuron collections and supervised models, is a wrapper: deleting it leaves the neurons it wraps. Wrappers can therefore overlap. A yellow box, as on subnetworks, owns its contents: deleting it deletes everything inside.

<img src="/assets/images/neuronCollections.png" alt="Two overlapping neuron collections sharing some neurons" style="width:300px;"/>

<a name="source-target"></a><a id="connect-items"></a>
# Connecting Objects

Connections go from source objects to target objects. Sources are marked with a red border and targets are the current selection, shown in green. The same steps connect free neurons, neuron collections, and neuron arrays, and are also used to create [supervised models](learning/supervisedModels).

<img src="/assets/images/sourceTarget.png" alt="Source neurons outlined in red above target neurons selected in green" style="width:400px;"/>

## Quick-Connect (1-2 and 1-3 tricks)

Select the sources and press <kbd>1</kbd>. Then select the targets and press <kbd>2</kbd> or <kbd>3</kbd>. Press <kbd>Esc</kbd> to clear the sources when done.

<kbd>2</kbd> connects free neurons all to all with excitatory weights and no self-connections. Use <kbd>Shift+2</kbd> to allow self-connections. Between neuron collections or arrays it creates a [weight matrix](arraysMatrices).

<kbd>3</kbd> connects free neurons using the [connection strategy](connections/) set in [network preferences](ui/networkPreferences), for sparse, distance-based, or mixed excitatory and inhibitory connections. Between neuron collections it creates a [synapse group](synapsegroups).

The same neurons can be both sources and targets. To make a recurrent network from a set of neurons, press <kbd>n</kbd>, <kbd>1</kbd>, <kbd>Shift+2</kbd>, <kbd>a</kbd>, <kbd>r</kbd>.

The same actions are in the `Connect`{: .ui} menu, where `Connect > Connect neurons`{: .ui} lets you pick a [connection strategy](connections) in a dialog. Connections respect neuron [polarity](neurons/#polarity). To set weights from distributions after connecting, use the [synapse adjustment dialog](synapses/synapseAdjustment).

# Setting Properties

To edit properties, double-click an object, right-click and choose its edit item (such as `Edit 3 neurons...`{: .ui}), or press <kbd>Cmd/Ctrl+E</kbd>. Several objects of the same type can be edited at once. A field shown as `...` has different values across the selection and is left unchanged unless you edit it.

Some values have shortcuts. The arrow keys raise and lower the activation of selected neurons and the strength of selected weights. <kbd>c</kbd> clears selected neurons and <kbd>Shift+C</kbd> clears selected weights. <kbd>r</kbd> randomizes the selection, and <kbd>Shift+F</kbd> clamps it.

The [wand tool](wand/) is another way to change values, by painting activity, adjusting values, connecting, and pruning directly on the canvas.

# Copy and Paste

Copy, cut, paste, and duplicate (<kbd>Cmd/Ctrl+D</kbd>) work as in other programs. Pasting repeatedly builds a paste trail: paste once, move the pasted items to set the spacing, and later pastes follow the same offset. To set the offset directly, hold Option while dragging a pasted object. A red line shows the offset.

# <span id="undoredo-capabilities">Undo/Redo Capabilities</span>

Undo and redo cover structural changes: adding, deleting, moving, connecting, pasting, and laying out objects. Changes to activations and to properties set in dialogs cannot be undone. A subnetwork is treated as a single unit. `Edit > Undo history`{: .ui} lists all undoable actions and jumps directly to any of them.
