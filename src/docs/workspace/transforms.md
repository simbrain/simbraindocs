---
title: Transforms
layout: default
grand_parent: Workspace
parent: Couplings
has_children: false
nav_order: 10
---

# Transforms

A coupling can apply a chain of transforms to each value on its way from producer to consumer. Transforms can rescale or clip values, filter out values so nothing is delivered on that update, or convert between types, for example turning an array into a single number. A coupling whose producer and consumer types differ can be created only with a chain that converts one to the other.

To get a feel for this, use the simulations in `Simulations > Feature demos > Couplings`.

<img src="/assets/images/transformChain.svg" alt="A producer's array passes through Element, which picks out one number, then Scale, then to the consumer" style="max-width: 80%;">

To edit a chain, open the [coupling manager](couplings#coupling-manager) and double-click a coupling, or select it and press `Edit transforms...`{: .button}. To create a coupling with transforms, select one producer and one consumer and press `Add with transforms...`{: .button}. In the editor, available transforms are listed on the left and the chain on the right. Add a transform to the chain, then select it to edit its parameters, move it up or down, or remove it. The editor checks that each transform accepts what the previous one produces, marks the first one that does not, and keeps OK disabled until the whole chain fits.

The available transforms are:

- **Scale**: Multiply the value by a **Factor**
- **Offset**: Add an *Amount* to the value
- **Coerce in**: Keep the value between a *Min* and *Max*
- **Threshold**: Deliver only values at or above a **Threshold**
- **Deadband**: Deliver only values whose magnitude is at least **Epsilon**
- **On change**: Deliver only when the value differs from the last one delivered, turning a level into a change signal
- **Mean**, **Sum**, **Max**: Reduce an array to one number
- **Element**: Pass on the array component at **Index**
- **Broadcast**: Repeat a number into an array of length *Size*, for example to drive every neuron in a collection with one value
- **Normalize**: Scale an array so its largest magnitude is 1
- **To matrix**: Wrap an array as a single-column matrix
- **To array**: Flatten a matrix to an array

## Uses

The `Scalar transforms`{: .sim} and `Array transforms`{: .sim} simulations show each transform on its own coupling, side by side. The other coupling simulations show transforms in context.

- Shaping a value: Scale, Offset, and Coerce in set a gain, a baseline, and limits, often between a sensor and a motor. In the `Vehicle wired by couplings`{: .sim} simulation, a mouse in [Odor World](../worlds/odorworld) has no network at all. Its smell sensors drive its motors through couplings: Element picks the cheese smell out of each sensor's array, Scale sets how hard it turns, and Offset and Coerce in give it a baseline speed and a top speed.
- Plotting a whole group: Mean or Max turns a layer's activations into one number for a time series, so no readout neuron is needed. The `Plotting a population`{: .sim} simulation plots the mean membrane potential of 200 spiking neurons beside their spike raster.
- Driving a whole group: Broadcast sends one value to every neuron in a group, such as a stimulus, a gain, or an attention signal. The `Plotting a population`{: .sim} simulation drives its neurons from a single stimulus neuron this way.
- Acting only on strong signals: Threshold passes an output on only when it is large enough, so a downstream action happens only when a network responds strongly. Deadband drops small values, such as noise around 0. The `Scalar transforms`{: .sim} simulation shows both as you move its input slider.
- Reacting to changes: On change passes a value only when it differs from the last one, for consumers that act each time they receive a value. For example, a [Sound World](../worlds/soundworld) beep would otherwise sound on every update.
