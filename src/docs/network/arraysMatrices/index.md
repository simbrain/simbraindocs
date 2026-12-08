---
title: Neuron Arrays and Weight Matrices
layout: default
parent: Networks
has_children: true
nav_order: 120
---

# Neuron Arrays and Weight Matrices

Simbrain originated as a way to focus intuition on loose or "free"-standing neurons and their connections, which model neuroscience or else show how the connection to neuroscence works in an intuitive way. However most neural networks software use vectors and matrices to represent neural networks, which make computations far more efficient.

In Simbrain 4 array-based approaches have been incorporated (using [Smile matrix](https://haifengl.github.io/linear-algebra.html) objects), and are integrated in such a way that they can be used alongside all the existing machinery, using similar GUI visualizations. Arrays and matrices provide efficient operations for large-scale neural network simulations and support modern machine learning workflows.

<img src="/assets/images/neuronArrayWeightMatrix.png" alt="Neuron array and weight matrix" style="width:400px;"/>

## Neuron Arrays

Neuron arrays are collections of neurons backed by Smile matrices, stored as column vectors. They provide efficient computation for large numbers of neurons while maintaining compatibility with Simbrain's visualization and update systems.

Most [neuron update rules](../neurons/) work with neuron arrays. Two rules are available for neuron arrays only: [Softmax](softmax) (normalizes activations into a probability distribution) and [Winner Take All](wta) (sets the highest-input neuron to a win value and all others to a lose value). These require simultaneous access to all activations in the layer, which is only possible in the array context.

### Display Modes

Neuron arrays can be displayed in multiple ways:
- **Line mode**: Shows neurons as a horizontal or vertical line
- **Grid mode**: Arranges neurons in a rectangular grid
- **Circle mode**: Displays individual neurons as circles
- **Image mode**: Shows activations as a color-coded pixel image

Toggle between these modes using the right-click menu or the GUI tab in the neuron array dialog.

When displaying a non-square neuron array in grid mode, unused pixels in the rectangular grid are rendered as gray.

### Inspecting Values by Zooming

When [Show numeric overlays](../ui/networkPreferences#gui) is enabled, neuron arrays can display their activation values directly on the network canvas once you zoom in far enough. This is especially useful in grid and image-style views, where each cell can be inspected without opening a separate editor.

<div style="display:flex; align-items:flex-start; gap:24px; flex-wrap:wrap;">
  <img src="/assets/images/neuronarray_zoomout.png" alt="Neuron array before zooming in, with color blocks but no numeric overlays" style="width:220px;"/>
  <img src="/assets/images/neuronarray_zoomin.png" alt="Neuron array after zooming in, with numeric activation overlays visible on each cell" style="width:420px;"/>
</div>

The number of decimal places used in these overlays is controlled by the decimal-place settings in [network preferences](../ui/networkPreferences#gui). If values are not appearing, first check that numeric overlays are enabled, then zoom in further and turn off auto-zoom if it is continuously resizing the view.

### Editing Individual Cells

When an array, weight matrix, activation sequence, [tensor layer, or convolution filter](../convolutionalNeuralNetworks) is displayed as cells, click a cell to select it. <kbd>Shift</kbd>+click to add or remove cells from the selection. Clicking the node outside its cells selects the whole node and drops the cell selection. Opening the selected object's edit dialog then edits the selected values together instead of the whole object.

Selected cells can also be randomized with `Randomize selection`. The [wand](../wand/) can adjust selected array activations, matrix weights, or activation-sequence values directly on the canvas. These actions support undo and redo.

Hover over a cell to see its index and value. The readout is hidden while the workspace runs or while cells are selected. Hovering also traces the cell through connected arrays and matrices. The resulting highlights make it easier to see the source and target values associated with a particular activation or weight.

### Array Operations

Neuron arrays support several operations:
- **Layer normalization**: Normalize activations across the array
- **Bias handling**: Each neuron can have an individual bias value
- **Increment/decrement**: Adjust all activations by a fixed amount
- **Clear**: Reset all activations to zero
- **Randomize**: Set activations to random values

## Activation Sequences

Activation sequences represent sequences of activation vectors, stored as matrices where each row is an activation vector at a particular position in the sequence. Unlike neuron arrays which represent a single vector of activations, activation sequences maintain a temporal or positional dimension.

To add one, use `Insert > Add activation sequence...`. They also appear in simulations such as `Simulations > Language > Tiny language model`. They support standard visualization and editing capabilities.

The key difference from neuron arrays is that activation sequences store multiple activation vectors arranged in sequence (a matrix), enabling parallel processing of sequences at different positions, while neuron arrays represent a single vector of activations suitable for standard feedforward and recurrent layers.

## Weight Matrices

Weight matrices represent connections between neuron arrays or neuron collections. They provide efficient matrix-based computation for large-scale networks and support various learning rules and operations.

### Matrix Structure

Weight matrices have dimensions of target size × source size. Each entry represents the connection strength from a source neuron to a target neuron. The matrix supports both excitatory and inhibitory connections, with automatic masking to separate these connection types.

When [Show numeric overlays](../ui/networkPreferences#gui) is enabled, weight matrices can also show the individual weight values directly on each matrix cell when zoomed in. This makes it easier to inspect learned structure, compare nearby weights, and verify initialization or training changes visually.

### Matrix Operations

Weight matrices support numerous operations:
- **Diagonalize**: Create an identity-like matrix
- **Randomize**: Fill with random values using the [default weight randomizer](#randomization-and-initialization)
- **Randomize symmetric**: Create symmetric random matrices using the [default weight randomizer](#randomization-and-initialization)
- **Histogram and custom randomization**: Open a dialog to visualize weight distribution and apply [weight initialization strategies](#weight-matrix-histogram-dialog)
- **Zero diagonal**: Remove self-connections
- **Clear**: Set all weights to zero

### Mathematical Properties

For square matrices, additional operations are available:
- **Show eigenvalues**: Shows all eigenvalues for this matrix.
- **Spectral radius**: Set the maximum eigenvalue to control network dynamics. The [spectral radius](https://en.wikipedia.org/wiki/Spectral_radius) operation scales all weights proportionally so that the maximum eigenvalue equals the specified value. This is done by multiplying the entire weight matrix by the ratio of the desired spectral radius to the current maximum eigenvalue.

## Creating Arrays and Matrices

An array can be inserted into a network window through two methods:

1. `Insert > Add neuron array...`
2. Pressing the keyboard shortcut <kbd>y</kbd>

Weight matrices can be added by connecting any two neuron arrays or neuron collections. The simplest way to connect two objects is using the [1-2 trick](../buildingBasics.html#quick-connect-1-2-and-1-3-tricks).

## Matrix Integration

Simbrain uses efficient matrix operations for array-based computation. This makes large networks faster to compute, uses memory more efficiently, and supports more modern neural-network-style workflows.

### Integration with Other Components
Arrays can connect with other network components. Neuron collections can connect to arrays via weight matrices, arrays can connect to synapse groups, and mixed neuron-and-array networks are supported.

## PSR Matrix

The Post-Synaptic Response (PSR) matrix is a key innovation in Simbrain that extends traditional matrix-vector multiplication to support spiking neural networks.

### Traditional vs PSR Computation

In typical neural networks:
- Output = Weight Matrix × Input Vector

In Simbrain, this is split into two steps:
1. **PSR Matrix Creation**: Each row of the weight matrix is element-wise multiplied by the input vector
2. **Summation**: Row sums of the PSR matrix produce the final output

This factorization allows spike responders to modify individual synaptic responses before summation, enabling more biologically realistic computation.

### Spike Response Integration

The PSR matrix can be processed by [spike responders](../spikeresponders.html) before summation, which allows non-linear synaptic responses, temporal dynamics at individual synapses, and more biologically plausible computation models.

## Neuron Array Right Click Menu

- **Cut**, **Copy**, **Paste**, **Duplicate**, **Delete**: Standard clipboard and delete operations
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
- **Add Image World**: Couples an image world to this neuron array and clamps the array so it can clearly display image input. Clamping can lead to unexpected behavior. **Note:** If you later remove the image world, you may need to unclamp the array. You can also create the coupling manually using [Add inputs](../../workspace/couplings#add-inputs-and-set-activation).
- **Record activations**: Start recording activations to a data world
- **Record biases**: Start recording biases to a data world
- **Align** and **Space**: Align or space selected objects horizontally or vertically
- **Create NeuronArray coupling**: Couple this array to other components. See [couplings](../../workspace/couplings).

## Weight Matrix Right Click Menu

- **Cut**, **Copy**, **Paste**, **Duplicate**, **Delete**: Standard clipboard and delete operations
- **Edit weight matrices**: Open the properties dialog, labeled with how many matrices are selected
- **Diagonalize**: Create an identity-like diagonal matrix
- **Randomize selection**: Randomize weights using the [default weight randomizer](../ui/networkPreferences#randomizers) (<kbd>r</kbd>)
- **Randomize symmetric**: Randomize the matrix symmetrically using the [default weight randomizer](../ui/networkPreferences#randomizers), ensuring the matrix remains symmetric
- **Histogram and custom randomization...**: Open the [weight matrix histogram dialog](#weight-matrix-histogram-dialog) to visualize weight distribution and apply initialization strategies
- **Plot weight matrix**: Plot weight matrix across available graph types
- **Show eigenvalues...**: Show eigenvalues for this matrix (only enabled for square matrices)
- **Set spectral radius...**: Rescale matrix so that max eigenvalue is the specified value. The [spectral radius](https://en.wikipedia.org/wiki/Spectral_radius) operation scales all weights proportionally by multiplying the matrix by the ratio of the desired spectral radius to the current maximum eigenvalue. Values less than 0.9 cause decay; 0.9 churns; greater than 1 explodes
- **Zero diagonal**: Effectively removes self-connections (in the recurrent case)
- **Create WeightMatrix coupling**: Couple this matrix to other components

## Weight Matrix Histogram Dialog

<img src="/assets/images/weightMatrixHistogram.png" alt="Weight Matrix Histogram Dialog" style="width:500px;"/>

The weight matrix histogram dialog provides visualization and initialization tools for weight matrices. Access it by right-clicking a weight matrix and selecting `Histogram and custom randomization...`.

### Statistics Panel

The top section displays key statistics about the weight matrix:

- **Shape**: Dimensions of the matrix (rows × columns)
- **Mean**: Average weight value across all connections
- **Excitatory**: Count of positive weights
- **Median**: Middle value when all weights are sorted
- **Inhibitory**: Count of negative weights
- **Std. dev**: Standard deviation of weight values

### Histogram Display

The histogram shows the distribution of weight values from negative to positive. Positive weights appear in red, while negative weights appear in blue, making it easy to visualize the balance between excitatory and inhibitory connections.

### Weight Initialization Strategies

The bottom section allows you to apply different weight initialization strategies commonly used in machine learning. Select a strategy from the dropdown and click Apply to reinitialize the matrix:

- **Random initialization**: Apply any [probability distribution](../utilities/randomizers) to the weights. This is the most flexible option, allowing you to use Uniform, Normal, Poisson, or any other available distribution

- **[Xavier](https://proceedings.mlr.press/v9/glorot10a.html)**: Initializes weights using Xavier/Glorot initialization, which helps maintain activation variance across layers. Works well for sigmoid and tanh activations. Choose between Uniform or Normal distribution variants

- **[He](https://arxiv.org/abs/1502.01852)**: Optimized for ReLU activation functions. Scales weights based on the number of input connections. Choose between Uniform or Normal distribution variants

- **LeCun**: Classic initialization method that scales weights based on the number of inputs. Designed for SELU activation functions. Choose between Uniform or Normal distribution variants

After applying a strategy, the histogram and statistics update immediately to reflect the new weight distribution. This allows you to experiment with different initialization approaches and see their effects in real-time.

For more information on when to use each strategy, see [Training Parameters](../learning/trainingParameters#weight-initialization-strategy).

## Randomization and Initialization

Weight matrices can be randomized in several ways:

### Quick Randomization

The `Randomize selection` and `Randomize symmetric` menu items use the [default weight randomizer](../ui/networkPreferences#randomizers) configured in network preferences. This randomizer applies to all weights regardless of polarity and can change the sign of weights.

To use these options:
1. Right-click the weight matrix
2. Select `Randomize selection` (or press R) for standard randomization
3. Select `Randomize symmetric` for symmetric matrices (useful for recurrent networks)

Both options use the same randomizer configured in the weight randomizer in [network preferences](../ui/networkPreferences#randomizers).

### Advanced Initialization

For more control over weight initialization, use the [weight matrix histogram dialog](#weight-matrix-histogram-dialog). This dialog provides:
- Visual feedback through the histogram
- Access to specialized initialization strategies (Xavier, He, LeCun)
- Ability to configure custom probability distributions
- Real-time statistics updates

The histogram dialog is particularly useful when setting up networks for machine learning tasks, where proper weight initialization can significantly impact training performance.

## Differences with Synapse Groups

Weight matrices and [synapse groups](../synapsegroups) both represent connections, but they are targeted at different use cases. Weight matrices emphasize speed and array-based computation, so they are the better choice for large, dense layers and for operations that treat the connection as a single matrix, such as spectral analysis or whole-matrix learning updates.

Synapse groups are more appropriate when you want to work with individual connections. They are managed bundles of synapses between neuron collections, and support properties like per-synapse variation, delays, sparser patterns of connectivity, and a wider range of connection-level learning behaviors. They are often useful in computational neuroscience simulations.


## Weight Matrix Dialog Options

### Properties Tab

- **Label**: Optional string description for identification
- **Update priority**: Determines update order in network (lower numbers update first)
- **Increment amount**: Amount to increment all weights when using keyboard shortcuts
- **Clamped**: If checked, local learning rules won't be applied (weights can still be manually updated)
- **Learning rule**: Specifies how weights change during training
- **Spike responder**: Processes PSR matrix entries, only used if source connector's rule is spiking (see [Spike Responders](../spikeresponders.html))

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

Update rule parameters vary by rule type. For more information on specific update rules, see [neuron update rules](../neurons.html#update-rules).
