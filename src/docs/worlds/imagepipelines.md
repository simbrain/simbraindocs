---
title: Image Pipelines
layout: default
parent: Image World
grand_parent: Worlds
has_children: false
nav_order: 10
---

# Image Pipelines

A pipeline is a sequence of operations that turns each image in an [Image World](imageworld) album into the form sent to other components through couplings. See [pipelines and couplings](imageworld#pipelines-and-couplings) for an overview.

## Default Pipelines

A new Image World has these pipelines:

- **Unfiltered**: The raw image. It cannot be edited or deleted
- **Gray 100x100**: Resized and converted to grayscale
- **Color 100x100**: Resized, in color
- **Threshold 10x10** and **Threshold 250x250**: Resized and thresholded to black and white

## Managing Pipelines

These controls are in the top toolbar:

- **Pipelines dropdown**: Choose which pipeline to display
- **Add pipeline (+)**: Create a pipeline with a chosen name
- **Delete pipeline (-)**: Remove the displayed pipeline
- **Edit pipeline (wrench icon)**: Open the pipeline dialog

The pipeline dialog can stay open while you work, and changes show in Image World right away. It lists the available operations on the left and the pipeline's operations, in order, on the right. Double-click an operation, or select it and press `Add >>`{: .button}, to add it to the end of the pipeline. Order matters: resizing before thresholding gives a different result than after. For the selected operation:

- **Edit**: Change its parameters. Double-clicking it does the same
- **Enable/disable**: Turn it off without removing it. Disabled operations are shown in gray
- **▲** and **▼**: Move it earlier or later
- **Remove**: Delete it

`Clear all`{: .button} removes every operation. The pipeline's name is edited at the top of the dialog.

## Available Operations

Every operation has an **Enabled** setting and a **Name**.

### Resize

Scales the image to a new size, with bilinear interpolation. Placing it first makes later operations faster.

- **Width** and **Height**: Target size in pixels

### Grayscale

Converts the image to grayscale, preserving perceived brightness. Often used before edge detection or thresholding.

### Threshold

Converts the image to black and white. Pixels brighter than the threshold become white and the rest black.

- **Threshold**: Between 0 and 1. Lower values make more pixels white.

### Edge Detection

Finds edges, where brightness changes quickly, usually at object boundaries. The image is converted to grayscale first.

- **Method**: Sobel is a good general choice. Prewitt is similar but slightly more sensitive to noise. Roberts is the fastest and most sensitive to noise. Canny currently behaves like Sobel.
- **Threshold**: Higher values keep only stronger edges
- **Enhance edges**: Double the edge strength, for clearer display
- **Gaussian blur sigma**: Blur the image first to reduce noise, or 0 for none. Around 1 helps with noisy images, while higher values can lose fine detail.

### Gabor Filter

Detects edges and textures at one orientation and scale, by combining a Gaussian envelope with a sinusoidal wave. Gabor filters are a common model of orientation-selective cells in visual cortex. To detect several orientations, use one pipeline per orientation.

- **Frequency**: Spatial frequency of the wave. Higher values detect finer detail.
- **Orientation (degrees)**: Orientation of the edges detected, such as 0° for vertical and 90° for horizontal
- **Sigma X** and **Sigma Y**: Width and height of the Gaussian envelope
- **Phase**: Shifts the wave
- **Kernel size**: Size of the filter in pixels, an odd number. Larger kernels see more context but are slower.
