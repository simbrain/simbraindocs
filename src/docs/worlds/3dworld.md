---
title: 3D World
layout: default
parent: Worlds
nav_order: 56
---

# 3D World

The 3D view sensor gives an agent in [Odor World](odorworld) a first-person view of its world. It is not a separate world component but a sensor, which renders walls, sky, and sprites, and so packs a 3D environment into a single sensor. Below, the sensor's brightness output is coupled to an [Image World](imageworld).

![First-person view of walls and an object, rendered by the 3D view sensor](/assets/images/threedsensor.png)

This allows 3D simulations without a heavyweight 3D library, which suits Simbrain's goals. Experiments stay fast on ordinary desktop machines while still supporting embodied visual tasks, and the output can be a small pixel array coupled directly to a network.

Conceptually, the sensor asks: if a camera were at this location, facing this heading, with this field of view, what would it see? It answers using [ray casting](https://en.wikipedia.org/wiki/Ray_casting) in the 2D world, estimating the visible walls, floor, and sprites and reconstructing a first-person image from that point of view.

To get a feel for how this works, try `Simulations > Feature demos > Image World > Image pipelines`, or the 3D simulations in `Simulations > Vision`.

## Sensor Parameters

- **Field of view:** Horizontal field of view in degrees
- **View distance:** Maximum render distance in pixels
- **Width** and **Height:** Output image size in pixels
- **Horizon position:** Vertical position of the horizon in the image
- **Camera height:** Camera height above ground
- **Wall height:** Height of [maze](gridmovement#mazes) and boundary walls relative to camera height
- **Textured walls:** Draw a brick pattern with a seam at every grid cell boundary, so distance along a wall is visible
- **Billboard sprites:** Sprites always face the camera
- **Sky color:** Color of the sky or ceiling
- **Wall color:** Base color of walls. Walls facing north or south are shaded darker

It also has the usual [sensor](sensorseffectors) *Label*, *Sensor angle*, and *Sensor length*.

## Coupling Outputs

- **Brightness**, **Red**, **Green**, **Blue**: The image's grayscale values or one color channel, as an array of width × height values. Brightness is visible by default.

Couple to a neuron array or collection of the same size, such as a 100-neuron square array for a 10×10 image.
