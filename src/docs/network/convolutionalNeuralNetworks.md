---
title: Convolutional Neural Networks
layout: default
parent: Networks
has_children: false
nav_order: 125
---

# Convolutional Neural Networks

Convolutional neural networks use [tensors](https://en.wikipedia.org/wiki/Array_%28data_type%29#Multidimensional_arrays) and spatial connectors to process image-like data. In Simbrain, a CNN is built from [TensorLayer](#tensor-layers) nodes connected by [convolution](https://en.wikipedia.org/wiki/Convolution) and [pooling](https://en.wikipedia.org/wiki/Pooling_layer) connectors, plus [flatten](#flattening) connectors. A [ConvolutionalNeuralNetwork](subnetworks/convolutionalNeuralNetwork) subnetwork can wrap the whole pipeline so one network update performs a full forward pass, from image input to class output.

Simbrain's visual tools make CNNs easier to inspect than they are in many code-only settings. Tensor layers show their spatial shape and channel contents directly, connector dialogs show how stride and padding change those shapes, and the network view makes it possible to watch activity propagate through progressively more abstract feature maps until the final classification layer responds.

You can inspect tensors slice by slice, scroll through filters in a convolution layer, and hover over a pixel to highlight the upstream or downstream patches that influence it. When a CNN is coupled to Image World, you can also step through source images, edit them, and see the effects propagate through the network in real time.

<img src="/assets/images/cnn/cnn_example.png" alt="A Simbrain convolutional neural network classifying an Image World input" style="width:650px;"/>

## Shape Notation

Shapes are labeled channels first, as in PyTorch:

- **Tensor layers** use `C x H x W`, meaning channels, height, and width. Example: `3x28x28`.
- **Filter banks** use `O x I x H x W`, meaning output channels (filters), input channels, filter height, and filter width. Example: `8x3x3x3`.
- **Pooling connectors** use `H x W` for the pooling window size. Example: `2x2`.

## Creating a CNN

There are two ways to build a CNN. The [Convolutional Neural Network subnetwork](subnetworks/convolutionalNeuralNetwork) creation dialog steps through the whole architecture in one place: input shape, convolution and pooling stages, dense layers, and output size.

You can also build a CNN outward from an initial tensor layer. Add a tensor layer, right-click it, and use `Add conv layer...`, `Add pool layer...`, or `Add flatten layer` to add the next compatible stage. After flattening to a NeuronArray, continue with outgoing neuron arrays and weight matrices. Dense layers can be appended the same way: right-click a neuron array and use `Add outgoing neuron array...`. Once the pipeline reaches the desired output NeuronArray, select the input tensor as the source, select the output NeuronArray as the target, and use `Create convolutional neural network` to wrap the pipeline in a subnetwork.

The tensor-layer list shows each stage and its resulting shape. Convolution and pooling stages let you set properties such as filter or pool size, stride, padding, activation, and pooling type; see [Convolution Filters](#convolution-filters) and [Pooling](#pooling) below for the detailed parameter descriptions.

## Tensor Layers

A TensorLayer holds a stack of channels, each a height by width grid. Tensor layers are displayed as image-like nodes, with one channel shown in the main view and optional thumbnails for the remaining channels.

Tensor data can be hard to picture because it is organized as a stack of two-dimensional slices rather than as a single grid. Simbrain makes this easier to inspect by showing one channel at a time in the main view, with thumbnails and navigation controls to move through the other slices. Instead of treating a tensor as an abstract 3D block, you can examine it channel by channel as a set of image-like views.

This visualization also makes it easier to interpret [receptive field tracing](#receptive-field-tracing). As you move the cursor over a tensor activation, the trace highlights show how that location connects to downstream or upstream spatial regions, so the tensor's role in the CNN becomes visible rather than purely symbolic.

<img src="/assets/images/cnn/tensor.png" alt="Tensor layer showing one selected channel and a thumbnail strip" style="width:350px;"/>

The TensorLayer activation functions are part of the tensor/CNN system. They do not reuse ordinary neuron update rules, even when the names are similar. For example, TensorLayer ReLU is separate from the ReLU clipping option described for [Linear](neurons/linear) neurons.

When zoomed in, tensor layers can display numeric activation values as overlays on each cell. This behavior is controlled by the [Show numeric overlays](ui/networkPreferences#gui) preference.

Tensor layers can also be coupled to external components. A single channel can be coupled as a two-dimensional array, and a three-channel tensor can be used as an RGB image source or target.

When [shape captions](ui/networkPreferences#gui) are on, the tensor's shape is shown below it in `C x H x W` notation.

### Parameters

- **Activation function**: Element-wise function applied after input accumulation.
- **Clamped**: If selected, incoming inputs are ignored during update.
- **Thumbnail strip**: Shows all channels as thumbnails below the main channel image.
- **Activations**: Current tensor values.
- **Biases**: Per-element bias values.
- **Increment amount**: Amount to change activations by when using the up and down arrow keys.
- **Graphical lower bound**: Activation drawn at full cool color. Lower activations look the same.
- **Graphical upper bound**: Activation drawn at full hot color. Higher activations look the same. Raise it to tell apart large values, for example with linear or relu activations.

Individual tensor cells and filter weights can be selected and edited like neuron array cells. See [editing individual cells](arraysMatrices/#editing-individual-cells).

### Right Click Menu

- **Cut**, **Copy**, **Paste**, **Delete**: Standard clipboard and delete operations
- **Edit tensor...**: Open the tensor layer's properties dialog
- **Add conv layer...**, **Add pool layer...**, **Add flatten layer**: Add the next stage of a CNN pipeline after this layer
- **Create convolutional neural network**: Wrap the pipeline from a source tensor layer to a target neuron array in a subnetwork
- **Show thumbnail view** / **Show single channel view**: Switch between the thumbnail strip and a single channel
- **Show RGB composite** / **Hide RGB composite**: For three-channel tensors, show the channels combined as a color image
- **Randomize selection**: Randomize the tensor's values (R)
- **Clamp** / **Unclamp**: Toggle clamping
- **Add Image World**: Couple an Image World to one channel, or to all three channels as RGB
- **Create TensorLayer coupling**: Couple this tensor layer to other components. See [couplings](../workspace/couplings).

## Convolution Filters

A ConvolutionConnector connects one tensor layer to another using a bank of learned [filters](https://en.wikipedia.org/wiki/Kernel_(image_processing)). Each filter has one grid of weights for each input channel. The connector can show either one grid of weights at a time or all of them in a grid.

Convolution is easiest to understand as a small window sliding across the source tensor. The filter size sets the window size, and the stride sets how far that window moves each time it steps left to right and top to bottom. When stride is smaller than the window, neighboring patches overlap; when it equals the window, they just touch; when it is larger, there are gaps between sampled regions. In Simbrain, [receptive field tracing](#receptive-field-tracing) lets you move the cursor across activations and see exactly which source patch contributes to each downstream value.

[Padding](https://en.wikipedia.org/wiki/Convolutional_neural_network#Padding) is mainly used so features near the edges are not underrepresented and so the filter can still respond to patterns at border locations. Odd-sized filters are the standard because they have a natural center cell, which makes symmetric padding straightforward. For odd filters with `stride = 1`, `Same` padding adds about `(k - 1) / 2` cells on each side, so a `3x3` filter adds `1`, a `5x5` filter adds `2`, and a `7x7` filter adds `3`. Even-sized filters do not have a single center, so true "same" behavior usually requires different padding on opposite sides. Simbrain currently uses a symmetric approximation, so even filters still work but can produce unexpected output sizes. 

Forward tracing is especially useful here because the highlighted source region makes the effects of stride and padding visible immediately.

The terminology is standard but not especially intuitive. `Same` is called "same" because when `stride = 1`, it is often used to preserve the same spatial size from input to output. More generally, it means that border padding is added so edge locations are still included. `Valid` means no padding is added, so only filter positions that stay fully inside the original input are used.

<div style="display:flex; align-items:flex-start; gap:24px; flex-wrap:wrap;">
  <img src="/assets/images/cnn/kernelview_single.png" alt="Single channel view" style="width:250px;"/>
  <img src="/assets/images/cnn/kernelview_all.png" alt="Filter bank view" style="width:300px;"/>
</div>

The row labels in the grid correspond to filters, and the column labels correspond to input channels. In Single Channel View, arrow controls move through filters and channels.

Convolution-connector interaction boxes use the full filter bank shape: `filters x inputChannels x filterH x filterW`.

When zoomed in, filters can display their numeric weight values as overlays, just like tensor activations. This is controlled by the same [Show numeric overlays](ui/networkPreferences#gui) preference.

<img src="/assets/images/cnn/mnist_kernelzoomin.png" alt="Zoomed-in filter with numeric weight overlays visible" style="width:320px;"/>

### Parameters

- **Filter size**: Spatial size of each filter.
- **Num filters**: Number of output filters.
- **Stride**: Step size used when applying the filter.
- **Padding**: Valid (unpadded) or Same (padded).
- **Increment amount**: Amount added or subtracted when changing filter weights using keyboard controls.
- **Filter bank grid**: Shows all filters in a grid instead of one selected filter and channel.
- **Filters**: Editable filter bank tensor.

## Pooling

A PoolingConnector downsamples a tensor layer without learned weights. Pooling preserves the number of channels and changes the spatial dimensions according to the pool size and stride.

Pooling also works by moving a window across the tensor, but instead of applying learned weights it summarizes each visited region. Pool size sets the window size, and stride sets how far that window jumps as it moves across the source tensor. A common pattern is `poolSize = stride`, which creates non-overlapping downsampling regions. [Receptive field tracing](#receptive-field-tracing) helps here too: by moving the cursor across activations, you can see which source region each pooled value came from and how the stride spaces those regions.

In Simbrain, pooling is unpadded, so the pooling window must fit inside the source tensor. This is similar to `Valid` convolution: if the input dimensions do not divide evenly by the stride and pool size, leftover border rows or columns are dropped. Tracing makes these edge effects easier to understand because the highlight shows exactly where the pooling window can and cannot go.

Pooling-connector interaction boxes use only the pooling-window size, such as `2x2`.

The pooling type can be changed dynamically on an existing pooling connector without rebuilding the network.

### Parameters

- **Pool size**: Spatial size of the pooling window.
- **Stride**: Step size used when moving the pooling window.
- **Pooling type**: Max selects the largest activation in the window. Average averages the window.

## Flattening

A FlattenConnector bridges the tensor pipeline to the array-based network system. It copies a tensor's activations into a NeuronArray, after which ordinary dense layers and WeightMatrix connectors can be used.

Flattening is the point where a CNN pipeline changes from spatial tensor processing to conventional array-based processing.

The flattened vector goes row by row through the image, with all channels of each pixel adjacent. So the first entries are channel 0, 1, 2, ... of the top-left pixel. This differs from PyTorch, which flattens one whole channel at a time. The difference only matters when interpreting the weights of the first dense layer.

## Receptive Field Tracing

Hovering over tensor activations shows how spatial operations map across layers. This is useful for understanding padding, stride, convolution windows, and pooling windows.

<img src="/assets/images/cnn/forwardTracing.png" alt="Forward receptive field tracing through a convolution connector" style="width:650px;"/>

Forward tracing shows the current filter or pooling-window footprint and the activation it maps to in the next tensor layer. Backward tracing starts from a single activation and shows the source-region footprint that produced it, expanding the receptive field through earlier layers.

When [Thumbnail strip](#tensor-layers) is enabled, clicking a thumbnail selects the tensor channel shown in the main panel. In [Filter bank view](#convolution-filters), receptive-field tracing outlines the grid cells corresponding to that selected channel. For a source tensor, it highlights a column because that input channel is processed by one grid of weights from every filter. For a target tensor, it highlights a row because that output channel is produced by one filter, which has one grid of weights for every input channel. These outlines are available only in Filter bank view, and their colors and navigation behavior are controlled by [network preferences](ui/networkPreferences).

<img src="/assets/images/cnn/backwardTracing.png" alt="Backward receptive field tracing through a convolutional neural network" style="width:650px;"/>

The trace display uses these network preferences:

- **Receptive field trace color**: Color used for forward trace boxes and connector highlights.
- **Backward trace color**: Color used for backward trace boxes and connector highlights.
- **Receptive field trace mode**: Auto Navigate changes the visible channel or filter to the traced one. Highlight Matched shows traces only when the matching channel is already visible. Highlight All shows trace boxes without switching the current view.

## Training

Right-click the CNN interaction box and select `Train...` to open the CNN training dialog. It uses the same run controls as the [supervised learning](learning/supervisedLearning) dialog: run, stop, step, init parameters, trainer properties, training statistics with optional testing metrics, and an error plot.

CNN training uses a separate trainer implementation from Simbrain's main supervised-learning tools. It follows the same general training concepts described in [Supervised Learning](learning/supervisedLearning) and [Training Parameters](learning/trainingParameters), but updates filters, tensor biases, and dense weights in the CNN pipeline directly.

- **Learning rate**: Learning rate used by Adam updates.
- **Beta1**: Exponential decay rate for first-moment estimates in Adam.
- **Beta2**: Exponential decay rate for second-moment estimates in Adam.
- **Batch size**: Mini-batch size used for each training iteration.
- **Loss function**: Loss used to train the output layer. Options are SSE and Cross Entropy.
- **Weight Initialization Strategy**: Dense-layer weight initialization strategy.
- **Stopping Condition**: Optional automatic stopping conditions used while running.
- **Test Configuration**: Controls periodic evaluation on testing data.
- **Compute accuracy**: Computes classification accuracy when targets are one-hot encoded.

When a CNN training dialog creates a default dataset, tensor inputs are initialized with simple synthetic image patterns such as lines, boxes, plus signs, and blobs. Each sample is stored as a flat row sized to the input tensor, but values are placed using the tensor's height, width, and channel indexing so they map directly to TensorLayer activations; targets are one-hot output vectors. For multi-channel tensors, the pattern is drawn strongly in one primary channel and can be ghosted at lower intensity into the other channels.
