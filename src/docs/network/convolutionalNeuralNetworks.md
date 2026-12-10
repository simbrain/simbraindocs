---
title: Convolutional Neural Networks
layout: default
parent: Networks
has_children: false
nav_order: 125
---

# Convolutional Neural Networks

Convolutional neural networks use [tensors](https://en.wikipedia.org/wiki/Array_%28data_type%29#Multidimensional_arrays) and spatial connectors to process image-like data. In Simbrain, a CNN is built from [tensor layers](#tensor-layers) connected by [convolution](https://en.wikipedia.org/wiki/Convolution) and [pooling](https://en.wikipedia.org/wiki/Pooling_layer) connectors, plus [flatten](#flattening) connectors. A [ConvolutionalNeuralNetwork](subnetworks/convolutionalNeuralNetwork) subnetwork can wrap the whole pipeline so one network update performs a full forward pass, from image input to class output.

CNNs are easier to inspect in Simbrain than in code. You can watch activity move through progressively more abstract feature maps until the classification layer responds, look through tensors channel by channel and filters one at a time, and hover over a pixel to highlight the patches upstream or downstream of it. Coupled to an Image World, a CNN responds to each image as you step through or edit the images.

<img src="/assets/images/cnn/cnn_example.png" alt="A Simbrain convolutional neural network classifying an Image World input" style="width:650px;"/>

## Shape Notation

Shapes are labeled channels first, as in PyTorch:

- **Tensor layers** use C×H×W, meaning channels, height, and width. Example: 3×28×28.
- **Filter banks** use O×I×H×W, meaning output channels (filters), input channels, filter height, and filter width. Example: 8×3×3×3.
- **Pooling connectors** use H×W for the pooling window size. Example: 2×2.

## Creating a CNN

There are two ways to build a CNN. The [Convolutional Neural Network subnetwork](subnetworks/convolutionalNeuralNetwork) creation dialog steps through the whole architecture in one place: input shape, convolution and pooling stages, dense layers, and output size.

You can also build a CNN outward from an initial tensor layer. Add a tensor layer, right-click it, and use `Add conv layer...`{: .ui}, `Add pool layer...`{: .ui}, or `Add flatten layer`{: .ui} to add the next stage. After flattening to a neuron array, add dense layers with `Add outgoing neuron array...`{: .ui}. Then make the input tensor the source and the output array the target, and use `Create convolutional neural network`{: .ui} to wrap the pipeline in a subnetwork.

The dialog lists each stage with its resulting shape. The stages' parameters are described under [convolution filters](#convolution-filters) and [pooling](#pooling).

## Tensor Layers

A tensor layer holds a stack of channels, each a height by width grid. A stack of slices is hard to picture as an abstract 3D block, so Simbrain shows one channel at a time as an image, with optional thumbnails of the others and controls to move through them.

<img src="/assets/images/cnn/tensor.png" alt="Tensor layer showing one selected channel and a thumbnail strip" style="width:350px;"/>

Tensor layer activation functions are separate from neuron update rules, even when the names match. Tensor ReLU, for example, is not the ReLU clipping option of [linear](neurons/linear) neurons.

With [Show numeric overlays](ui/networkPreferences#gui) on, zooming in shows each activation on its cell, and with shape captions on, the shape is shown below the layer. A single channel can be coupled to other components as a two-dimensional array, and a three-channel tensor as an RGB image.

### Parameters

- **Activation function**: Applied to each element after inputs are summed
- **Clamped**: Ignore inputs
- **Thumbnail strip**: Show all channels as thumbnails below the main image
- **Activations** and **Biases**: The tensor's values and per-element biases
- **Increment amount**: Change in activation with the up and down arrow keys
- **Graphical lower bound**: Activation drawn at full cool color. Lower activations look the same.
- **Graphical upper bound**: Activation drawn at full hot color. Higher activations look the same. Raise it to tell apart large values, for example with linear or relu activations.

Individual tensor cells and filter weights can be selected and edited like neuron array cells. See [editing individual cells](arraysMatrices/#editing-individual-cells).

### Right Click Menu

- **Cut**, **Copy**, **Paste**, **Delete**
- **Edit tensor...**
- **Add conv layer...**, **Add pool layer...**, **Add flatten layer**: Add the next stage of a CNN pipeline after this layer
- **Create convolutional neural network**: Wrap the pipeline from a source tensor layer to a target neuron array in a subnetwork
- **Show thumbnail view** / **Show single channel view**: Switch between the thumbnail strip and a single channel
- **Show RGB composite** / **Hide RGB composite**: For three-channel tensors, show the channels combined as a color image
- **Randomize selection**: Randomize the tensor's values (<kbd>r</kbd>)
- **Clamp** / **Unclamp**
- **Add Image World**: Couple an Image World to one channel, or to all three channels as RGB
- **Create TensorLayer coupling**: See [couplings](../workspace/couplings)

## Convolution Filters

A convolution connector connects two tensor layers with a bank of learned [filters](https://en.wikipedia.org/wiki/Kernel_(image_processing)). Each filter has one grid of weights for each input channel.

Convolution is easiest to understand as a small window sliding across the source tensor. The filter size sets the window size, and the stride sets how far that window moves each time it steps left to right and top to bottom. When stride is smaller than the window, neighboring patches overlap; when it equals the window, they just touch; when it is larger, there are gaps between sampled regions. [Receptive field tracing](#receptive-field-tracing) shows the source patch behind each value as you move the cursor, which makes the effects of stride and padding visible right away.

[Padding](https://en.wikipedia.org/wiki/Convolutional_neural_network#Padding) is mainly used so features near the edges are not underrepresented and so the filter can still respond to patterns at border locations. Odd-sized filters are the standard because they have a natural center cell, which makes symmetric padding straightforward. For odd filters with stride 1, Same padding adds about $$(k-1)/2$$ cells on each side, so a 3×3 filter adds 1, a 5×5 filter adds 2, and a 7×7 filter adds 3. Even-sized filters do not have a single center, so true "same" behavior usually requires different padding on opposite sides. Simbrain uses a symmetric approximation, so even filters work but can give unexpected output sizes.

The terminology is standard but not especially intuitive. Same is called "same" because when the stride is 1, it is often used to preserve the same spatial size from input to output. More generally, it means that border padding is added so edge locations are still included. Valid means no padding is added, so only filter positions that stay fully inside the original input are used.

<div style="display:flex; align-items:flex-start; gap:24px; flex-wrap:wrap;">
  <img src="/assets/images/cnn/kernelview_single.png" alt="Convolution connector showing one grid of weights, for one filter and one input channel" style="width:250px;"/>
  <img src="/assets/images/cnn/kernelview_all.png" alt="Convolution connector showing all its weight grids, one row per filter and one column per input channel" style="width:300px;"/>
</div>

The connector shows one grid of weights at a time, with arrows to move through filters and channels, or all of them in a grid with a row per filter and a column per input channel. Its interaction box gives the filter bank's shape. With [Show numeric overlays](ui/networkPreferences#gui) on, zooming in shows each weight.

<img src="/assets/images/cnn/mnist_kernelzoomin.png" alt="Zoomed-in filter with numeric weight overlays visible" style="width:320px;"/>

### Parameters

- **Filter size** and **Num filters**
- **Stride**: How far the filter moves at each step
- **Padding**: Valid or Same, described above
- **Increment amount**: Change in weights with the arrow keys
- **Filter bank grid**: Show all the weight grids at once
- **Filters**: The weights, for editing

## Pooling

A pooling connector downsamples a tensor layer, keeping its number of channels. Like convolution, it moves a window across the tensor, but it summarizes each region instead of applying learned weights. Setting the pool size equal to the stride gives non-overlapping regions. Pooling is unpadded, like Valid convolution, so border rows or columns that don't fit a whole window are dropped. Tracing shows where the window can and cannot go.

The interaction box gives the window size, such as 2×2. The pooling type can be changed without rebuilding the network.

### Parameters

- **Pool size**
- **Stride**: How far the window moves at each step
- **Pooling type**: Max takes the largest activation in the window, Average the mean

## Flattening

A flatten connector copies a tensor's activations into a neuron array. This is where the CNN changes from spatial processing to ordinary dense layers and weight matrices.

The flattened vector goes row by row through the image, with all channels of each pixel adjacent. So the first entries are channel 0, 1, 2, ... of the top-left pixel. This differs from PyTorch, which flattens one whole channel at a time. The difference only matters when interpreting the weights of the first dense layer.

## Receptive Field Tracing

Hovering over tensor activations shows how they map across layers, which helps in understanding padding, stride, and convolution and pooling windows.

<img src="/assets/images/cnn/forwardTracing.png" alt="Forward receptive field tracing through a convolution connector" style="width:650px;"/>

Forward tracing shows the current filter or pooling-window footprint and the activation it maps to in the next tensor layer. Backward tracing starts from a single activation and shows the source-region footprint that produced it, expanding the receptive field through earlier layers.

When *Thumbnail strip* is on, clicking a thumbnail chooses the channel shown. With *Filter bank grid* on, tracing outlines the weight grids for that channel. For a source tensor, it highlights a column because that input channel is processed by one grid of weights from every filter. For a target tensor, it highlights a row because that output channel is produced by one filter, which has one grid of weights for every input channel. 

<img src="/assets/images/cnn/backwardTracing.png" alt="Backward receptive field tracing through a convolutional neural network" style="width:650px;"/>

Trace colors and the *Receptive field trace mode*, which sets whether tracing switches the channel shown, are in [network preferences](ui/networkPreferences).

## Training

Right-click the CNN and select `Train...`{: .ui}. The dialog works like the [supervised learning](learning/supervisedLearning) dialog, and most parameters are described under [training parameters](learning/trainingParameters). Training updates the filters, tensor biases, and dense weights using Adam.

- **Learning rate**
- **Beta1** and **Beta2**: Decay rates for Adam's first- and second-moment estimates
- **Batch size**
- **Loss function**: SSE or Cross Entropy
- **Weight Initialization Strategy**: For the dense layers
- **Stopping Condition** and **Test Configuration**
- **Compute accuracy**: For one-hot targets

A new CNN's default training data is simple synthetic images, such as lines, boxes, plus signs, and blobs, with one-hot targets. Each image is stored as a flat row that maps directly onto the input tensor. In multi-channel tensors, the pattern is strong in one channel and faint in the others.
