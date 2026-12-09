---
title: Subnetworks
layout: default
parent: Networks
has_children: true
nav_order: 130
---

# Subnetworks

A subnetwork groups [neuron collections](../neuroncollections), [synapse groups](../synapsegroups), [neuron arrays](../arraysMatrices), and [weight matrices](../arraysMatrices) into one model, often with its own update and training algorithm, such as backprop, a self-organizing map, or a restricted Boltzmann machine. It is drawn with an outline around its parts and an interaction box with its name. Deleting the interaction box deletes everything inside. Each type has its own page.

The input neurons of many subnetworks are clamped, which makes it easy to set and test their values by hand. To drive them from other neurons, unclamp them.

# Common Menu Items

Right-clicking a subnetwork's interaction box shows these items, along with any described on its own page:

- **Clear** (<kbd>c</kbd>): Set all activations to 0
- **Randomize** (<kbd>r</kbd>): Randomize the subnetwork. Some, such as Hopfield and restricted Boltzmann machine, use their own randomizers. Others use the randomizers in [network preferences](../ui/networkPreferences#randomizers)
- **Edit**: Edit the subnetwork's properties
- **Cut**, **Copy**, **Rename**, **Remove network**
