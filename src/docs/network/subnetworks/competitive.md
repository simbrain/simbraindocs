---
title: Competitive
layout: default
grand_parent: Networks
parent: Subnetworks
has_children: false
nav_order: 30
---

# Competitive Network

A competitive network is a layer of neurons that compete to represent clusters of inputs. For each input, the most active neuron wins, and only its weights learn, moving toward that input. Over time each neuron's fan-in weight vector migrates toward the center of a cluster of inputs, so different neurons come to respond to different clusters. It is a toy model of how the brain might perform [clustering](https://en.wikipedia.org/wiki/Cluster_analysis), a neural alternative to algorithms like [k-means](https://en.wikipedia.org/wiki/K-means_clustering). It combines [winner-take-all](../arraysMatrices/wta) dynamics with Hebbian learning, and the [self-organizing map](selfOrganizingMap) is a spatial generalization of it.

<img src="/assets/images/competitiveNetwork.png" alt="A trained competitive network: pattern 1 is on the inputs and the output unit labeled P1 wins, with each of the five patterns labeled on its own unit" style="width:380px;"/>

From the `Simulations > Competitive > Competitive network (simple)` simulation. This network has been trained on patterns P1-P5 and currently cannot distinguish P1-P3.

The network has a clamped input layer connected all to all to the competitive layer, a [neuron collection](../neuroncollections).

## Algorithm

The basic algorithm described here is the original PDP version due to Rumelhart and Zipser. An alternative, due to Alvarez and Squire, is also available (see references below).

1. Compute the weighted input to every unit.
2. Determine the winner, which is the unit with the greatest weighted input. In the case of a tie, this is done arbitrarily.
3. Update only the weights into the winning neuron:

$$
\Delta w = \epsilon \left( \frac{a_i}{\sum a_{inputs}} - w_{ij} \right)
$$

where $$ \epsilon $$ is a learning rate, $$ \sum a_{inputs} $$ is the sum of all the inputs to the unit, and $$ a_i $$ is an input neuron's activation. The winner's weights come to resemble the inputs that made it win, at a speed set by the learning rate. Dividing by the sum of the inputs keeps the weight vectors normalized, so strength added to one weight is taken from another.

## Leaky Learning

With leaky learning, the losing neurons learn too, by the same rule but with their own, usually smaller, learning rate.

## Creation

- **Number of inputs:** Number of input neurons.
- **Number of competitive neurons:** Number of neurons in the competitive layer.

## Parameters

- **Update method:** Select either Rummelhart-Zipser (the classic PDP algorithm described above) or Alvarez-Squire (see references).
- **Learning rate:** Determines how quickly synapses change during training.
- **Winner value:** The activation value for the winning neuron.
- **Lose value:** The activation value for all losing neurons.
- **Normalize inputs:** If enabled, inputs are normalized prior to being used in weight updates.
- **Use leaky learning:** If enabled, all weights learn on each time step, not just the weights attaching to the winning unit.
- **Leaky learning rate:** Learning rate for losing neurons. Shown when *Use leaky learning* is checked.
- **Decay percent:** Amount incoming synapses decay each iteration. Shown when the update method is Alvarez-Squire.

## Training

Double-click the interaction box to open the training dialog. The general process is covered in [unsupervised learning](../learning/unsupervisedLearning).

## Right Click Menu

Common right-click items are described on the [subnetwork](.) page.

- **Add current pattern to training data:** Add the current input pattern to the training dataset.
- **Train on current pattern...:** Train on the current input for a given number of iterations
- **Train once on current pattern** (<kbd>t</kbd>)
- **Train...:** Open the training dialog
- **Randomize** (<kbd>r</kbd>): Randomize the weights into the competitive layer

## References

The Rumelhart and Zipser update rule is described in [this PDP handbook chapter](https://web.stanford.edu/group/pdplab/pdphandbook/handbookch7.html). Also see the PDP volumes, volume 1, chapter 5.

The Alvarez and Squire version of the algorithm is described in [this PNAS paper](http://www.pnas.org/content/91/15/7041.full.pdf).
