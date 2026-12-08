---
title: Image World
layout: default
parent: Worlds
has_children: true
nav_order: 60
---

# Image World

ImageWorld is a tool designed for managing sets of images and using them as inputs to other components, primarily neural networks. The interface can be used to display, create, and edit sets of images that are sent to networks.

The component can be used to model visual processing, for example retinal processing, or machine learning vision applications. Image World includes powerful drawing tools with configurable brushes, colors, and smoothing options, making it suitable for both handcrafted image creation and imported image processing.

To get a quick sense of how Image World works, try `Simulations > Vision > Simple drawings (10 x 10)`. `Simulations > Feature demos > Image World` has two more: the `Image pipelines`{: .sim} simulation runs several pipelines on one image and compares their outputs, and the `Images in and out`{: .sim} simulation uses one Image World as input to a network and another to display its output.

# Interface Layout

Image World has two toolbars:

- **Top toolbar**: Contains pipeline management controls (add, delete, edit pipelines) and drawing/editing tools (fill, clear, color selection, brush settings)
- **Bottom toolbar**: Contains image navigation controls (previous/next image, snapshot, delete) and displays the current frame number and output dimensions

# Pipelines and Couplings

Each image in an image album has a raw form that can be viewed by selecting the Unfiltered pipeline. One or more pipelines can be added to process the raw image. These pipelines consist of a sequence of operations (resize, grayscale conversion, threshold, edge detection, etc.) that transform the image to a specific resolution and format. Pipelines are named in a way that indicates what they do, e.g. `Gray 100x100`, `Color 100x100`, or `Threshold 10x10`. Each path below is one pipeline, and each pipeline is one entry in the *Pipelines* dropdown. These are the pipelines of the `Image pipelines`{: .sim} simulation:

<img src="/assets/images/imageWorldPipelineDiagram.svg" alt="One image feeding four pipelines in parallel, each a chain of zero to three operations: Unfiltered has none, Edges resizes, converts to grayscale, and detects edges, Vertical lines resizes and applies a Gabor filter, and Threshold resizes and thresholds" style="width:600px;"/>

The purpose of these pipelines is to allow the image to be [coupled](../workspace/couplings) to a [neuron array](../network/arraysMatrices) or [neuron collection](../network/neuroncollections) with the appropriate number of neurons.

The *Pipelines* dropdown box in the top toolbar can be used to view one of the pipelines and see its impact on the raw image, or to view the unfiltered image. Regardless of which pipeline you are viewing, all remain active, and thus one image can be coupled to a network in multiple ways simultaneously. The output dimensions of the currently selected pipeline are displayed in the bottom toolbar (e.g., "100×100").

Here is one frame from that simulation, an agent's view of Odor World shown through each pipeline:

<img src="/assets/images/imageWorldPipelines.png" alt="An agent's view of a wedge of cheese and the walls, shown unfiltered and through Edges, Vertical lines, and Threshold pipelines" style="width:700px;"/>

[Image Pipelines](imagepipelines) covers the default pipelines, how to edit them, and each operation.

# Image Album and Image Management

Image World maintains an image album, a collection of images that you can navigate through. The bottom toolbar displays the current frame counter (e.g., "1/5" means you're viewing the first of five images), the output dimensions of the current pipeline (e.g., "100×100"), and provides navigation controls:

- **Delete image (-)**: Remove the current image from the album
- **Previous image**: Move to the previous image in the album (keyboard shortcut: <kbd>a</kbd>)
- **Next image**: Move to the next image in the album (keyboard shortcut: <kbd>d</kbd>)  
- **Take snapshot (camera icon)**: Add a copy of the current image to the album (keyboard shortcut: <kbd>s</kbd>)

The output dimensions display shows the size of the processed image from the currently selected pipeline. Hovering over it displays a tooltip with the full dimensions.

Images can be loaded from files or created directly in Image World. To load images, select `File > Load images...` from the menu. Multiple image files can be selected and loaded simultaneously. Once loaded, you can navigate between them using the arrow buttons or keyboard shortcuts.

The Image Album can store multiple images, allowing you to create sequences for animations or datasets for training neural networks.

# Drawing Tools

Image World includes a full-featured drawing interface that can be used while the [workspace](../workspace) is running. You can draw directly on images by clicking and dragging with the mouse. The drawing tools are located in the top toolbar and provide extensive customization:

## Canvas Operations

- **Fill**: Fill the entire canvas with the currently selected color (prompts for confirmation)
- **Clear (eraser icon)**: Clear the canvas by filling it with black pixels (prompts for confirmation)

## Color Selection

The color picker button in the top toolbar displays the current pen color as a small color swatch. Click the button to open a popup panel with color options:

**Preset Colors** (displayed as a grid of color swatches):
- White, Black, Red, Blue, Green, Yellow
- Cyan, Magenta, Orange, Pink, Gray, Dark Gray

**Custom Color**: Click the `Custom...` button at the bottom of the popup to open a full color chooser dialog where you can select any RGB color.

**Tip**: Hold <kbd>Shift</kbd> while drawing to use the inverted color (e.g., black when white is selected).

## Brush Settings

The brush settings button (pen icon) in the top toolbar opens a popup panel with the following options:

- **Size**: Slider to adjust brush size from 1 to 30 pixels. The current size is displayed next to the slider (e.g., "15px").
- **Shape**: Dropdown menu to choose from three brush shapes:
  - **Circle**: Round brush (default)
  - **Square**: Square brush for pixel-perfect control
  - **Soft**: Brush with soft, feathered edges for smooth gradients
- **Smoothing**: Checkbox to enable smoothing for anti-aliased, higher-quality brush strokes.

The popup automatically closes when it loses focus, allowing you to quickly adjust settings and continue drawing. 

# Menu Commands

## File Menu

- **Load images...**: Load one or more image files. Multiple files can be selected and will be added to the image album.
- **Save current image...**: Save the currently displayed image to a `.png` file
- **Save all images...**: Save all images in the album to `.png` files in a selected folder with a specified prefix
- **Import from xml**: Import Image World data from a `.xml` file
- **Export to xml**: Export Image World data to a `.xml` file
- **Rename**: Rename the current Image World window
- **Close**: Close the current Image World window

## Edit Menu

- **Undo**: Undo the last image or album edit (<kbd>Cmd/Ctrl+Z</kbd>)
- **Redo**: Redo the last undone edit (<kbd>Cmd/Ctrl+Y</kbd> or <kbd>Cmd/Ctrl+Shift+Z</kbd>)
- **Copy**: Copy the current displayed image to the system clipboard
- **Paste**: Paste an image from the system clipboard into the Image World as a new image
- **Reset canvas...**: Remove all images from the album and create a new blank canvas. You'll be prompted to specify the width and height for the new canvas.
- **Create ImageProcessingPipeline coupling**: Creates a coupling between the current pipeline and a neuron array or group. This allows the processed image data to be sent to a neural network.
