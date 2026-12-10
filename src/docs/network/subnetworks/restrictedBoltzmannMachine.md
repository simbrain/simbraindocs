---
title: Restricted Boltzmann Machine
layout: default
grand_parent: Networks
parent: Subnetworks
has_children: false
nav_order: 65
---

# Restricted Boltzmann Machine

A [restricted Boltzmann machine](https://en.wikipedia.org/wiki/Restricted_Boltzmann_machine) (RBM) is a generative network that learns, without supervision, to model the probability distribution of its inputs, and can generate new samples like them. It has a visible layer, for the data, and a hidden layer, which learns features, connected only to each other and not within a layer. RBMs are used for feature learning and dimensionality reduction, pre-training deep networks, pattern completion, and denoising.

<img src="/assets/images/rbmNetwork.png" alt="A restricted Boltzmann machine: a grid of visible units, a grid of hidden units, and the weight matrix between them, with the energy in the interaction box" style="width: 49%;" />

The interaction box shows the network's current energy.

To see an RBM in action, try `Simulations > Associative memory > Restricted Boltzmann machine`.

## Algorithm

The network's energy is

$$
E = -\sum_i v_i b_{v_i} - \sum_j h_j b_{h_j} - \sum_i \sum_j v_i w_{ij} h_j
$$

where $$v$$ are the visible units, $$h$$ the hidden units, $$b$$ their biases, and $$w$$ the weights. Units are stochastic and binary: each unit's sigmoid output is the probability that it is set to 1.

Training uses contrastive divergence:

1. Positive phase: from the data on the visible layer, compute hidden probabilities and sample hidden states.
2. Negative phase: from the hidden states, reconstruct the visible layer, then recompute the hidden states.
3. Update the weights and biases by the learning rate times the difference between the positive and negative phases.

## Training

Double-click the interaction box to open the training dialog. The general process is covered in [unsupervised learning](../learning/unsupervisedLearning). Unlike a Hopfield network, an RBM needs many passes through the data, how many depending on the patterns. The energy should generally fall as it trains.

A random dataset is generated when the network is created. To train on your own patterns, an [Image World](../../worlds/imageworld) is a convenient way to make them:

1. Right-click the visible layer and select `Add Image World`{: .ui}. This creates and couples an Image World and clamps the layer. If you later remove the Image World, you may need to unclamp the layer. The coupling can also be made by hand with [Add inputs](../../workspace/couplings#add-inputs-and-set-activation).
2. Load or draw patterns in the Image World.
3. Show each pattern in turn, right-click the RBM, and select `Add current pattern to training data`{: .ui}.
4. Open the training dialog and press `Show matrix plot`{: .button} to see how the patterns correlate. See [matrix plots](../../utilities/tables#matrix-plot). RBMs cope with correlated patterns better than Hopfield networks do.

To use a trained RBM for pattern completion, set some visible units and let the network fill in the rest. Because it is stochastic, the same input can give slightly different outputs. Inputs work best scaled between 0 and 1.

## Parameters

- **Number of visible inputs:** Size of the visible layer, the dimension of the data, such as 784 for 28×28 images. Set when the network is created.
- **Number of hidden units:** Size of the hidden layer. Smaller than the visible layer for compression, larger for feature extraction. Set when the network is created.
- **Learning rate:** Step size of each update. Higher is faster but less stable. Values from 0.01 to 0.1 are typical.
- **RBM weight randomizer** and **RBM bias randomizer:** [Randomizers](../../utilities/randomizers) used by Randomize

## Right Click Menu

Common right-click items are described on the [subnetwork](.) page.

- **Add current pattern to training data:** Add the visible layer's activations
- **Train on current pattern...:** Train on the visible layer's activations for a given number of iterations
- **Train once on current pattern** (<kbd>t</kbd>)
- **Train...:** Open the training dialog
- **Randomize** (<kbd>r</kbd>): Randomize weights, biases, and activations, using the RBM's own randomizers
