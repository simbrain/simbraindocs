---
title: Image World
layout: default
parent: Worlds
has_children: true
nav_order: 60
---

# Image World

Image World holds an album of images, processes them, and sends them to other components, usually neural networks. It can model visual processing, such as retinal processing, or machine vision. Images can be loaded or drawn by hand, even while the workspace runs.

To get a quick sense of how Image World works, try `Simulations > Vision > Simple drawings (10 x 10)`. `Simulations > Feature demos > Image World` has two more: the `Image pipelines`{: .sim} simulation runs several pipelines on one image and compares their outputs, and the `Images in and out`{: .sim} simulation uses one Image World as input to a network and another to display its output.

# Pipelines and Couplings

A pipeline is a chain of operations, such as resizing, grayscale conversion, thresholding, and edge detection, that turns the raw image into a given resolution and format, so it can be [coupled](../workspace/couplings) to a [neuron array](../network/arraysMatrices) or [neuron collection](../network/neuroncollections) of the right size. Pipelines are named for what they do, as in Gray 100x100 or Threshold 10x10. These are the pipelines of the `Image pipelines`{: .sim} simulation:

<img src="/assets/images/imageWorldPipelineDiagram.svg" alt="One image feeding four pipelines in parallel, each a chain of zero to three operations: Unfiltered has none, Edges resizes, converts to grayscale, and detects edges, Vertical lines resizes and applies a Gabor filter, and Threshold resizes and thresholds" style="width:600px;"/>

The *Pipelines* dropdown in the top toolbar chooses which pipeline is displayed, or Unfiltered for the raw image. All pipelines stay active whichever is displayed, so one image can be coupled to a network in several ways at once. The bottom toolbar shows the displayed pipeline's output size.

Here is one frame from that simulation, an agent's view of Odor World shown through each pipeline:

<img src="/assets/images/imageWorldPipelines.png" alt="An agent's view of a wedge of cheese and the walls, shown unfiltered and through Edges, Vertical lines, and Threshold pipelines" style="width:700px;"/>

[Image Pipelines](imagepipelines) covers the default pipelines, how to edit them, and each operation.

# Image Album

Load images with `File > Load images...`{: .ui}, several at a time, or draw them. An album can hold a sequence for an animation or a dataset for training. The bottom toolbar shows which image is displayed, as in "1/5", and has these controls:

- **Previous image** (<kbd>a</kbd>) and **Next image** (<kbd>d</kbd>)
- **Take snapshot** (<kbd>s</kbd>): Add a copy of the current image to the album
- **Delete image**: Remove the current image

# Drawing Tools

Click and drag on the image to draw. The drawing tools are in the top toolbar:

- **Fill**: Fill the canvas with the current color
- **Clear**: Fill the canvas with black
- **Color**: Choose a preset or custom color. Hold <kbd>Shift</kbd> while drawing to use the inverted color, such as black when white is selected.
- **Brush**: Set the brush *Size*, its *Shape* (Circle, Square, or Soft, with feathered edges), and *Smoothing* for anti-aliased strokes

# Menus

## File

- **Load images...**
- **Save current image...** and **Save all images...**: Save as `.png` files. Save all asks for a folder and a file name prefix

## Edit

- **Undo** (<kbd>Cmd/Ctrl+Z</kbd>) and **Redo** (<kbd>Cmd/Ctrl+Y</kbd>): Undo or redo image and album edits
- **Copy** and **Paste**: Copy the current image, or paste an image from the clipboard as a new image
- **Reset canvas...**: Remove all images and start a blank canvas of a given size
- **Create ImageProcessingPipeline coupling**: Couple the current pipeline to a neuron array or collection
