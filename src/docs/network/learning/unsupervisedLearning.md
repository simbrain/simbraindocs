---
title: Unsupervised Learning
layout: default
parent: Learning
grand_parent: Networks
has_children: false
nav_order: 25
---

# Unsupervised Learning

In [unsupervised learning](https://en.wikipedia.org/wiki/Unsupervised_learning), a network learns from inputs alone, with no target outputs, and finds structure such as clusters, maps, or stored patterns. Local learning rules on individual [synapses](../synapses/) are also a form of unsupervised learning.

Simbrain is a visual environment, so the natural way to train unsupervised networks is in a simulation, where you can watch them learn. In the competitive and self-organizing map simulations, you present patterns and train, and watch different output neurons come to respond to different kinds of input. In the Hopfield and Boltzmann machine simulations, you train on a few patterns, then corrupt one and watch the network restore it.

To get a feel for this, use `Simulations > Competitive` or `Simulations > Associative memory`.

These [subnetwork](../subnetworks) types learn without supervision:

- [Competitive networks](../subnetworks/competitive): Neurons compete to respond to input patterns, with the winner updating its weights to better match the input
- [Self-organizing maps (SOM)](../subnetworks/selfOrganizingMap): Neurons organize into a topographic map that preserves neighborhood relationships in the input data
- [Hopfield networks](../subnetworks/hopfield): Networks that learn to store and retrieve patterns, functioning as associative memory
- [Restricted Boltzmann machines](../subnetworks/restrictedBoltzmannMachine): Energy-based models that learn probability distributions over input data using contrastive divergence

Competitive networks and SOMs learn whenever the network runs. Hopfield networks and Boltzmann machines learn only when trained. Any of them can be trained on its current input from its context menu, with `Train once on current pattern`{: .ui} (<kbd>t</kbd>) or `Train on current pattern...`{: .ui} for a set number of iterations.

You can also train on a table of input patterns, one per row, using `Train...`{: .ui} in the context menu. `Add current pattern to training data`{: .ui} adds the current input to the table.
