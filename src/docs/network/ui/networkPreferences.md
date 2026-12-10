---
title: Network Preferences
layout: default
parent: UI and Tools
grand_parent: Networks
has_children: false
nav_order: 20
---

# Network Preferences

Network preferences apply to all networks. Open them from `File > Preferences > Network preferences...`{: .ui} in the Simbrain desktop, or with <kbd>Cmd/Ctrl+,</kbd> in a network window.

## Colors

- **Network background color**: Background color of the network canvas
- **Node hot color**: Color for neurons with high positive activation or excitatory [polarity](../neurons/#polarity)  
- **Node cool color**: Color for neurons with low/negative activation or inhibitory polarity
- **Connection line color**: Color for connections between neurons
- **Spiking color**: Color used to highlight neurons and connections when spiking
- **Excitatory color**: Color for excitatory synapses (positive weights)
- **Inhibitory color**: Color for inhibitory synapses (negative weights)
- **Zero color**: Color for synapses with zero or near-zero weights
- **Weight matrix arrow color**: Color for arrows indicating [weight matrix](../arraysMatrices) connections
- **Weight matrix boundary color**: Color for weight matrix boundaries and outlines
- **Synapse group arrow color**: Color for arrows indicating [synapse group](../synapsegroups) connections
- **Receptive field trace color**: Color for forward receptive field trace boxes and connector highlights in [CNNs](../convolutionalNeuralNetworks#receptive-field-tracing)
- **Backward trace color**: Color for backward receptive field trace boxes and connector highlights

## GUI

- **Nudge amount**: Distance in pixels to move selected objects when using Shift + arrow keys
- **Neuron activation decimal places**: Number of decimal places to display in neuron activation text
- **Tooltip decimal places**: Number of decimal places to display in neuron tooltips
- **Min synapse size** and **Max synapse size**: Smallest and largest synapse disc, in pixels
- **Visibility threshold**: Hide individual synapses when [synapse groups](../synapsegroups) exceed this number of synapses
- **Weight matrix target-source format**: If yes, each row of a [weight matrix](../arraysMatrices) corresponds to an output and each column corresponds to an input. If no (source-target format), each row corresponds to an input and each column corresponds to an output
- **Matrix image max width/height**: Maximum size of the weight matrix image in pixels in either dimension (width or height)
- **Show numeric overlays**: Show numeric values on neuron arrays, weight matrices, tensors, and connectors when zoomed in. The overlay appears only when the cells are large enough on screen, so you may need to zoom in further and disable auto-zoom while inspecting values.
- **Show shape captions**: Show shapes as captions under tensors (channels × height × width), filter banks (filters × channels × height × width), and weight matrices (rows × columns as displayed)
- **Show synapse strength labels**: Show numeric strength values on individual synapses when zoomed in
- **Synapse strength decimal places**: Number of decimal places to display in synapse strength labels
- **Synapse label min screen size**: Minimum on-screen synapse-circle diameter before a strength label is shown
- **Receptive field trace mode**: Controls how [receptive field trace](../convolutionalNeuralNetworks#receptive-field-tracing) boxes behave on hover. Auto Navigate changes the visible channel or filter to the traced one. Highlight Matched shows traces only when the matching channel is already visible. Highlight All shows trace boxes without switching the current view

## Model

- **Default network time step**: Default time step for network simulation in milliseconds. Neurons that numerically integrate differential equations use this as their integration time step. When the network is in continuous mode, each iteration advances by this value
- **Default learning rate**: Default learning rate for [learning algorithms](../learning/)

## Connections

- **Default connection strategy**: Connection strategy used when pressing 3 in the [1-3 trick](../buildingBasics.html#quick-connect-1-2-and-1-3-tricks). Options include All to All, Sparse, One to One, and other [connection strategies](../connections/)

## Randomizers

The [randomizers](../../utilities/randomizers) used when randomizing network elements:

- **Weight randomizer**: Used to randomize free weights and [weight matrices](../arraysMatrices), as with <kbd>r</kbd> and `Randomize symmetric`{: .ui}. It can produce positive and negative values, so it can change the sign of weights. For weight matrices, the [weight matrix histogram dialog](../arraysMatrices#weight-matrix-histogram-dialog) offers more initialization strategies.

- **Excitatory randomizer** and **Inhibitory randomizer**: Used for weights from excitatory and inhibitory neurons, keeping their sign
- **Activation randomizer**: Used for neuron activations
- **Bias randomizer**: Used for neuron biases
