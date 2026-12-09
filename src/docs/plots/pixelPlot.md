---
title: Pixel Plot
layout: default
parent: Plots
has_children: false
nav_order: 100
---

# Pixel Plot

Shows an array of values between 0 and 1 as a square grid of pixels, such as the activations of a neuron array. An array of 24 or 25 values is shown as a 5×5 grid, with one pixel unused in the first case.

<img src="../../assets/images/pixelPlotRandom.png" alt="A 10 by 10 pixel plot showing a ring" style="width:260px;"/>

[Couple](../workspace/couplings) to the brightness consumer for a grayscale image, or to the red, green, and blue consumers to mix [colors](https://en.wikipedia.org/wiki/RGB_color_spaces). Brightness writes all three channels, so combining it with the color channels can give unexpected results.

# Preferences

- **Invert brightness**: Show 0 as white and 1 as black, which often reads more naturally for activations. Applies only to the brightness channel.
