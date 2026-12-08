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

Several default pipelines are provided when you create a new Image World:
- **Unfiltered**: The raw image without any processing
- **Gray 100x100**: Resizes to 100x100 and converts to grayscale
- **Color 100x100**: Resizes to 100x100 in color
- **Threshold 10x10**: Resizes to 10x10 and applies binary threshold
- **Threshold 250x250**: Resizes to 250x250 and applies binary threshold

## Managing Pipelines

The top toolbar provides controls for managing pipelines:

- **Pipelines dropdown**: Select which pipeline to view and use for couplings
- **Add pipeline (+)**: Create a new custom pipeline with a chosen name
- **Delete pipeline (-)**: Remove the currently selected pipeline (cannot delete the default Unfiltered pipeline)
- **Edit pipeline (wrench icon)**: Open a dialog to configure the operations in the current pipeline

The default Unfiltered pipeline cannot be edited or deleted. When a pipeline is selected, the edit and delete buttons will be disabled if it's the default pipeline.

## Available Operations

When editing a pipeline, you can add the following operation types. Operations are applied in sequence, so the order matters. Each operation can be enabled or disabled individually without removing it from the pipeline.

### Common Properties

All pipeline operations share these properties:

- **Enabled**: Whether this operation is active
- **Name**: Display name for this operation

### Resize

Changes the image dimensions to specified width and height values. Uses high-quality bilinear interpolation for smooth scaling.

- **Width**: Target width in pixels (must be positive)
- **Height**: Target height in pixels (must be positive)

For [common properties](#common-properties) like Enabled and Name, see above.

If input dimensions already match the target, no scaling is performed. Resize operations are typically placed early in the pipeline to reduce computational cost of subsequent operations.

### Grayscale

Converts color images to monochromatic (grayscale) using standard color space conversion. This operation has no configurable parameters beyond the [common properties](#common-properties) (Enabled and Name).

Uses the standard luminance formula to preserve perceived brightness when converting to grayscale. Often used before edge detection or threshold operations.

### Threshold

Converts images to binary (pure black and white) by comparing each pixel's brightness against a threshold value. Pixels with brightness above the threshold become white; those below become black.

- **Threshold**: Threshold value from 0.0 to 1.0
  - 0.0 = all pixels become white (minimum threshold)
  - 1.0 = all pixels become black (maximum threshold)  
  - 0.5 = typical middle value for balanced thresholding

The operation first converts the image to grayscale using the standard luminance formula (0.299 × Red + 0.587 × Green + 0.114 × Blue), then applies the threshold. Useful for creating high-contrast binary representations.

For [common properties](#common-properties) like Enabled and Name, see above.

### Edge Detection

Detects edges in images using various algorithms. Edges are identified where rapid changes in brightness occur, typically corresponding to object boundaries.

- **Method**: Edge detection algorithm
  - **Sobel**: Uses 3×3 kernels with more weight on center pixels for noise reduction. Good general-purpose choice.
  - **Prewitt**: Similar to Sobel but with equal weighting. Slightly more sensitive to noise.
  - **Roberts**: Uses 2×2 kernels for fast computation. Most sensitive to noise but computationally efficient.
  - **Canny**: Multi-stage algorithm (currently simplified implementation matching Sobel behavior)
- **Threshold**: Threshold for edge detection from 0.0 to 1.0. Higher values detect only stronger edges.
- **Enhance edges**: Whether to enhance detected edges for better visibility. When enabled, edge strength is doubled for clearer visualization.
- **Gaussian blur sigma**: Apply Gaussian blur before edge detection to reduce noise (0 = no blur). Higher values (e.g., 1.0-2.0) reduce noise but may blur fine details.

The image is automatically converted to grayscale before edge detection. Applying a small amount of Gaussian blur (sigma ~1.0) can improve results on noisy images.

For [common properties](#common-properties) like Enabled and Name, see above.

### Gabor Filter

Applies Gabor filtering for detecting edges and textures at specific orientations and frequencies. Gabor filters combine a Gaussian envelope with a sinusoidal wave pattern and are commonly used in computer vision for feature detection.

- **Frequency**: Spatial frequency of the sinusoidal component (range: 0.01 to 1.0). Higher values detect finer details.
- **Orientation (degrees)**: Orientation of the filter in degrees (range: 0-359). Determines which edge orientations are detected (e.g., 0° for vertical, 90° for horizontal).
- **Sigma X**: Standard deviation in X direction (minimum: 0.1). Controls the width of the Gaussian envelope.
- **Sigma Y**: Standard deviation in Y direction (minimum: 0.1). Controls the height of the Gaussian envelope.
- **Phase**: Phase offset of the sinusoidal component. Shifts the wave pattern.
- **Kernel size**: Size of the filter kernel in pixels (must be odd, minimum: 3). Larger kernels capture more spatial context but are slower to compute.

Gabor filters are particularly useful for texture analysis and oriented edge detection. Different orientation values can detect edges at different angles. For detecting all orientations, multiple Gabor operations with different orientation values can be combined in separate pipelines.

For [common properties](#common-properties) like Enabled and Name, see above.

## Pipeline Configuration Dialog

Clicking the **Edit pipeline** button (wrench icon) opens the Pipeline Configuration Dialog, which provides a comprehensive interface for managing the operations in your pipeline. The dialog is non-modal, meaning you can keep it open while working with the Image World and see changes update in real-time.

**Dialog Layout:**

The dialog is divided into three main sections:

1. **Pipeline Settings (top)**: Edit the pipeline name. Note that the default "Unfiltered" pipeline cannot be renamed.

2. **Main Panel (split view)**:
   - **Available Operations (left)**: A list of operation types you can add to your pipeline
   - **Pipeline Operations (right)**: The current operations in your pipeline, shown in numbered sequence (e.g., "1. Resize (Enabled)", "2. Grayscale (Enabled)")

3. **Bottom Controls**: Buttons for clearing all operations or closing the dialog

**Adding Operations:**

To add an operation to your pipeline:
1. Select an operation type from the "Available Operations" list on the left
2. Either double-click it or click the **Add >>** button
3. If the operation has configurable parameters (e.g., Resize dimensions, Threshold value), a configuration dialog will appear. Set the parameters and click OK.
4. The operation will be added to the end of your pipeline

**Managing Active Operations:**

The "Pipeline Operations" panel on the right shows all operations currently in your pipeline. Each operation displays:
- A number indicating its position in the sequence
- The operation name and parameters (e.g., "Resize")
- Its status: "(Enabled)" in black text or "(Disabled)" in gray text

You can manage these operations using the control buttons:
- **Edit**: Open a configuration dialog to modify the operation's parameters (or double-click the operation)
- **Enable/disable**: Toggle whether the operation is active without removing it from the pipeline
- **▲ (Move up)**: Move the operation earlier in the sequence
- **▼ (Move down)**: Move the operation later in the sequence  
- **Remove**: Delete the operation from the pipeline

**Important Notes:**
- Operations are applied in the order shown (top to bottom)
- Changing the order can significantly affect the final result (e.g., resizing before thresholding vs. after)
- Disabled operations remain in the pipeline but don't affect the image
- The **Clear all** button removes all operations from the pipeline (with confirmation)
- Changes are applied immediately and you can see the result in the Image World window
