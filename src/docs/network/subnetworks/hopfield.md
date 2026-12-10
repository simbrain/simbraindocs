---
title: Hopfield
layout: default
grand_parent: Networks
parent: Subnetworks
has_children: false
nav_order: 60
---

# Hopfield Network

A discrete [Hopfield network](http://www.scholarpedia.org/article/Hopfield_network) is a set of binary neurons recurrently connected to each other. It stores memories, such as patterns representing letters, and retrieves them from partial patterns, a task called pattern completion. It illustrates the concept of an attractor: each memory is an attractor and a partial cue is an initial condition. The network can also be understood as minimizing an energy function, whose value decreases as it settles into a stored pattern.

<div style="display:flex; gap:24px; align-items:center;">
<img src="/assets/images/hopfield.svg" alt="Six neurons, each connected to every other by symmetric weights and none to itself" style="width:28%;"/>
<img src="/assets/images/hopfieldNetwork.png" alt="A Hopfield network's grid of neurons and its recurrent weight matrix, with the network's energy shown in its interaction box" style="width:62%;" />
</div>

The interaction box shows the network's current energy.

To get a feel for how Hopfield networks work, try `Simulations > Associative memory > Hopfield patterns`.

The network is a grid of [threshold](../neurons/threshold) neurons with a weight matrix connecting every neuron to every other, but not to itself.

## Parameters

- **Number of neurons:** Set when the network is created
- **Update function:** How neurons are updated:
  - **Synchronous:** All neurons update at once. Does not depend on update order but can oscillate.
  - **Sequential:** Neurons update one at a time in a fixed order. More stable than synchronous.
  - **Stochastic:** One randomly chosen neuron updates per iteration. This is the traditional Hopfield approach and relates to Boltzmann machines.
- **Learning rate:** How strongly each pattern is learned. See [training](#training).

## Training

Hopfield networks learn with a Hebbian rule, which adds the outer product of each pattern with itself to the weights. Patterns of 0s and 1s are converted to −1s and 1s first. Training is usually a single pass through the patterns, unlike SOM and competitive networks, which iterate with decaying parameters. The step button in the training dialog trains once. More passes are possible but non-standard.

The classical learning rate is $$1/N$$, where $$N$$ is the number of patterns. The weight matrix is then the average of the patterns' outer products, which prevents saturation and helps the network reach its capacity of about 0.15 patterns per neuron. While training and recalling, watch the energy in the interaction box fall as the network settles.

The general process is covered in [unsupervised learning](../learning/unsupervisedLearning). A common way to build a training set:

1. Set the network to a pattern, for example by setting activations by hand
2. Right-click the network and select `Add current pattern to training data`{: .ui}
3. Repeat for each pattern to store
4. Double-click the interaction box to open the training dialog
5. Press `Show matrix plot`{: .button} to see how the patterns correlate

In the [matrix plot](../../utilities/tables#matrix-plot), each pattern should correlate strongly with itself, on the diagonal, and weakly with the others. The more correlation off the diagonal, the more the stored patterns interfere and the less reliably they are retrieved.

## Right Click Menu

Common right-click items are described on the [subnetwork](.) page.

- **Add current pattern to training data**
- **Train on current pattern...:** Train on the current pattern for a given number of iterations
- **Train once on current pattern** (<kbd>t</kbd>)
- **Train...:** Open the training dialog
- **Randomize** (<kbd>r</kbd>): Randomize the weights symmetrically, using the network's own randomizer, set in its properties, rather than the one in network preferences

## Continuous Hopfield Networks

To make a continuous Hopfield network, connect [additive neurons](../neurons/additive) in a standard network with [Hebbian synapses](../synapses/hebbian). [Clamp](../neurons/#clamping) the neurons to a pattern, iterate to train the synapses, then clamp the weights.
