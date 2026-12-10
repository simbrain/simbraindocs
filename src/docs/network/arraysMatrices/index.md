---
title: Neuron Arrays and Weight Matrices
layout: default
parent: Networks
has_children: true
nav_order: 120
---

# Neuron Arrays and Weight Matrices

Simbrain began as a way to build intuition with loose, "free" neurons and their connections, which model neuroscience or show how it connects to neural networks in an intuitive way. But most neural network software represents networks with vectors and matrices, which makes computation far more efficient. Simbrain 4 adds array-based models, built on [Smile](https://haifengl.github.io/linear-algebra.html) matrices, that work alongside all the existing machinery and are drawn in similar ways. Neuron arrays and free neurons can be mixed in one network, connected by weight matrices or [synapse groups](../synapsegroups).

<img src="/assets/images/neuronArrayWeightMatrix.png" alt="A neuron array connected to another by a weight matrix, each drawn as a block of colored cells" style="width:400px;"/>

Add a neuron array with `Insert > Add neuron array...`{: .ui} or <kbd>y</kbd>. Connect arrays or neuron collections with a weight matrix, most simply with the [1-2 trick](../buildingBasics#quick-connect-1-2-and-1-3-tricks).

## Neuron Arrays

A neuron array is a vector of neurons, which computes efficiently while working with Simbrain's displays and update.

Most [neuron update rules](../neurons/) work with neuron arrays. [Softmax](softmax) and [Winner Take All](wta) work only with arrays, because they need all the activations in a layer at once.

An array can be drawn as a line or a grid, and as a pixel image or as individual circles, using the right-click menu or the [GUI tab](#gui-tab). In grid mode, unused cells of a non-square array are gray.

### Inspecting Values by Zooming

With [Show numeric overlays](../ui/networkPreferences#gui) on, zooming in far enough shows each activation on its cell, so values can be inspected without opening an editor.

<div style="display:flex; align-items:flex-start; gap:24px; flex-wrap:wrap;">
  <img src="/assets/images/neuronarray_zoomout.png" alt="Neuron array before zooming in, with color blocks but no numeric overlays" style="width:220px;"/>
  <img src="/assets/images/neuronarray_zoomin.png" alt="Neuron array after zooming in, with numeric activation overlays visible on each cell" style="width:420px;"/>
</div>

Decimal places are set in [network preferences](../ui/networkPreferences#gui). If values don't appear, check that overlays are enabled, zoom in further, and turn off auto-zoom.

### Editing Individual Cells

When an array, weight matrix, activation sequence, [tensor layer, or convolution filter](../convolutionalNeuralNetworks) is displayed as cells, click a cell to select it. <kbd>Shift</kbd>+click to add or remove cells from the selection. Clicking the node outside its cells selects the whole node and drops the cell selection. Opening the selected object's edit dialog then edits the selected values together instead of the whole object.

Selected cells can also be randomized with `Actions > Randomize selection`{: .ui}. The [wand](../wand/) can adjust selected array activations, matrix weights, or activation-sequence values directly on the canvas. These actions support undo and redo.

Hover over a cell to see its index and value. The readout is hidden while the workspace runs or while cells are selected. Hovering also traces the cell through connected arrays and matrices. The resulting highlights make it easier to see the source and target values associated with a particular activation or weight.

## Activation Sequences

An activation sequence is a matrix of activations, one row per position in a sequence, where a neuron array holds a single vector. This lets a sequence be processed at all its positions in parallel, as in a language model. Add one with `Insert > Add activation sequence...`{: .ui}, or see `Simulations > Language > Tiny language model`.

## Weight Matrices

A weight matrix connects neuron arrays or neuron collections, with one entry for each source and target neuron. Its shape is target size × source size. With [Show numeric overlays](../ui/networkPreferences#gui) on, zooming in shows each weight on its cell, which helps when inspecting learned structure or checking an initialization.

## PSR Matrix

A weight matrix does not compute the usual matrix-vector product in one step. It first multiplies each row elementwise by the source activations, giving a post-synaptic response (PSR) matrix, and then sums the rows. This lets [spike responders](../spikeresponders) act on each synaptic response before the sum. See [arrays and weight matrices](../updateLogic#arrays-and-weight-matrices) on the network update page.

## Neuron Array Right Click Menu

- **Cut**, **Copy**, **Paste**, **Duplicate**, **Delete**
- **Edit neuron arrays**: Open the properties dialog, labeled with how many arrays are selected
- **Connect selected objects...**: Creates weight matrix or synapse group between selected source and target entities
- **Toggle line / grid**: Toggle line / grid style (<kbd>g</kbd>)
- **Toggle horizontal / vertical layout**: Toggle horizontal / vertical layout (<kbd>l</kbd> or <kbd>Alt+R</kbd>)
- **Toggle circle mode**: Toggle activation rendering mode between circle and image (<kbd>o</kbd>)
- **Toggle bias visibility**: Toggle whether biases are visible (<kbd>b</kbd>)
- **Create supervised model**: Create supervised model using the current activation as target for immediate training
- **Create convolutional neural network**: Create a [convolutional neural network](../convolutionalNeuralNetworks) from a source tensor layer to this array
- **Add outgoing neuron array...**: Add a new neuron array connected to this one by a weight matrix
- **Input data...**: Opens a dialog that can be used to send inputs to this layer
- **Add current pattern to input data**: Add the current activation of this layer to the input data table
- **Randomize selection**: Randomize selected elements (<kbd>r</kbd>)
- **Randomize biases**: Randomize biases of this neuron array
- **Edit components...**: Edit the entries of the activation array in a table
- **Plot activations** (or **Plot activations/spikes** for spiking neurons): Plot neuron activations across available graph types
- **Plot biases**: Plot neuron biases across available graph types
- **Add Image World**: Couples an image world to this neuron array and clamps the array so it displays the image. If you later remove the image world, you may need to unclamp the array. You can also create the coupling manually using [Add inputs](../../workspace/couplings#add-inputs-and-set-activation).
- **Record activations**: Start recording activations to a data world
- **Record biases**: Start recording biases to a data world
- **Align** and **Space**: Align or space selected objects horizontally or vertically
- **Create NeuronArray coupling**: Couple this array to other components. See [couplings](../../workspace/couplings).

## Weight Matrix Right Click Menu

- **Cut**, **Copy**, **Paste**, **Duplicate**, **Delete**
- **Edit weight matrices**: Open the properties dialog, labeled with how many matrices are selected
- **Diagonalize**: Make an identity-like diagonal matrix
- **Randomize selection** (<kbd>r</kbd>) and **Randomize symmetric**: Randomize the weights, or randomize them keeping the matrix symmetric, as for recurrent networks. Both use the weight randomizer in [network preferences](../ui/networkPreferences#randomizers), which can change the sign of weights
- **Histogram and custom randomization...**: Open the [histogram dialog](#weight-matrix-histogram-dialog)
- **Plot weight matrix**
- **Show eigenvalues...**: For square matrices
- **Set spectral radius...**: For square matrices. Scale all the weights so that the largest eigenvalue, the [spectral radius](https://en.wikipedia.org/wiki/Spectral_radius), has a given value. In a recurrent network, values below 0.9 make activity decay, around 0.9 it churns, and above 1 it explodes
- **Zero diagonal**: Remove self-connections, in the recurrent case
- **Create WeightMatrix coupling**: Couple the matrix to other components

## Weight Matrix Histogram Dialog

The histogram dialog shows the distribution of a weight matrix's values and applies initialization strategies. Open it by right-clicking a weight matrix and selecting `Histogram and custom randomization...`{: .ui}.

The top shows the matrix's shape, mean, median, standard deviation, and its numbers of excitatory and inhibitory weights. The histogram shows positive weights in red and negative weights in blue.

Below, choose a strategy and click Apply. The histogram and statistics update right away, so you can compare strategies.

- **Random initialization**: Draw weights from any [randomizer](../../utilities/randomizers)
- **[Xavier](https://proceedings.mlr.press/v9/glorot10a.html)**: Also called Glorot. Keeps activation variance steady across layers. Works well with sigmoid and tanh
- **[He](https://arxiv.org/abs/1502.01852)**: Scales by the number of inputs. Designed for ReLU
- **LeCun**: Scales by the number of inputs. Designed for SELU

Xavier, He, and LeCun each have uniform and normal variants. See also [training parameters](../learning/trainingParameters#weight-initialization-strategy).

## Differences with Synapse Groups

Weight matrices and [synapse groups](../synapsegroups) both represent connections, for different uses. Weight matrices emphasize speed and array-based computation, so they are the better choice for large, dense layers and for operations that treat the connection as a single matrix, such as spectral analysis or whole-matrix learning updates.

Synapse groups are better for working with individual connections. They are bundles of synapses between neuron collections, and support per-synapse variation, delays, sparse connectivity, and a wider range of learning rules, which makes them useful in computational neuroscience.


## Weight Matrix Dialog Options

### Properties Tab

- **Label**: Optional string description for identification
- **Update priority**: Determines update order in network (lower numbers update first)
- **Increment amount**: Amount to increment all weights when using keyboard shortcuts
- **Clamped**: If checked, local learning rules won't be applied (weights can still be manually updated)
- **Learning rule**: Specifies how weights change during training
- **Spike responder**: Processes PSR matrix entries, only used if source connector's rule is spiking (see [spike responders](../spikeresponders))

### Weight Matrix Tab

The weight matrix viewer allows you to view and edit weight values in a tabular format, where cells represent connections between source neurons (rows) and target neurons (columns). Values can be edited directly, randomized, or loaded/saved from .csv files.

### Data Tab

- **Learning rule data**: State variables for the learning rule (if any)
- **Spike responder data**: State variables for the spike responder (if any)
- **PSR matrix**: View post-synaptic response values

## Neuron Array Dialog Options

### Main Tab

- **Activations**: Current activation values for all neurons
- **Label array**: Individual labels for each neuron in the array
- **Bias array**: Individual bias values for each neuron
- **Use layer norm**: If checked, applies layer normalization after each update
- **Label**: Optional string description for identification
- **Update priority**: Determines update order in network (lower numbers update first)
- **Clamped**: Prevents activation updates (see [clamping](../neurons#clamping))
- **Increment**: Amount to increment all activations using keyboard shortcuts

### GUI Tab

- **Show activations**: Show activations as a pixel image
- **Grid mode**: Show neurons in rectangular grid vs. single line
- **Grid columns**: Number of cells per grid line in grid mode. 0 picks a square grid. With a vertical layout the grid is transposed, so this counts rows.
- **Circle mode**: Display individual neuron circles instead of color-coded image
- **Circle spacing X**: Horizontal center-to-center distance between neuron circles in circle mode
- **Circle spacing Y**: Vertical center-to-center distance between neuron circles in circle mode
- **Vertical layout**: Orient array vertically instead of horizontally
- **Biases visible**: Show bias values as small indicators

### Update Rule Tab

- **Update rule**: Neuron update function (Linear, Sigmoidal, etc.)
- **State variables**: Rule-specific state variables (depends on selected update rule)

Update rule parameters vary by rule type. For more information on specific update rules, see [neuron update rules](../neurons/#neuron-update-rules).
