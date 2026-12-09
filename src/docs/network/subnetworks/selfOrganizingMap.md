---
title: Self-Organizing Map
layout: default
grand_parent: Networks
parent: Subnetworks
has_children: false
nav_order: 70
---

# Self-Organizing Map Network

A [self-organizing map](https://en.wikipedia.org/wiki/Self-organizing_map) (SOM) is a type of [competitive network](competitive) that learns to represent the structure of input data in a spatially organized way. For example, an SOM exposed to a dataset of different smells will learn to distinguish those smells over time. Importantly, the positions of neurons in the SOM are significant: nearby neurons come to represent similar inputs. In a smell network, one group of neighboring neurons might come to represent different cheese smells, while another group might represent different flower smells.

As a biological model, an SOM shows how maps of an input space could develop in the brain through unsupervised learning, like the [topographic maps](https://en.wikipedia.org/wiki/Topographic_map_(neuroanatomy)) in sensory cortex. In machine learning, SOMs were once popular for dimensionality reduction and visualization because they preserve the topology of the data. Methods like [autoencoders](https://en.wikipedia.org/wiki/Autoencoder) and [t-SNE](https://en.wikipedia.org/wiki/T-distributed_stochastic_neighbor_embedding) have largely replaced them, but SOMs remain valued for their interpretability.

<img src="/assets/images/somNetwork.png" alt="A trained SOM next to its Odor World: cheeses and flowers map to separate regions of the SOM, and the mouse near the gouda activates a node in the cheese region" style="width:600px;"/>

From the `Simulations > Competitive > SOM network (smell)` simulation. This SOM has been trained to distinguish different smells. Notice that the cheese sensors are near each other and the flower sensors are also grouped together.

The network has a clamped input layer connected all to all to the SOM layer, a [neuron collection](../neuroncollections) laid out in a hexagonal grid. The layout matters, because learning spreads to a winner's neighbors. Initial weights should be small, or sampled evenly from the plane of the data's first two [principal components](https://en.wikipedia.org/wiki/Principal_component_analysis).

## Algorithm

Intuitively, the algorithm works by taking an input, finding the output neuron whose weights most closely match the input (the "winner") and then updating the winning neuron's weights so that they match the inputs more closely. The weights are not only updated on the winning node, but also on other neurons in a neighborhood around the winning node. Over time the learning rate and neighborhood size decrease to 0. Thus the neurons in an SOM correspond to a kind of "map" of the input space, whereby nearby neurons correspond to similar patterns in the input data.

The following algorithm is run on each iteration:

1. Determine the SOM neuron which is closest to the input vector by computing the following for each SOM neuron:

$$
d(i,j) = \sum_i (w_{ij} - x_j)^2
$$

where $$ i $$ and $$ j $$ are the dimensions of the weight matrix $$ w $$, and $$ x $$ is the input vector.

2. Update the winning neuron and the neurons in its update neighborhood:

$$
w_i(t+1) = w_i(t) + \alpha(t)(x - w_i(t))
$$

where $$ \alpha $$ is the current learning rate.

3. Diminish learning rate and neighborhood size.

## Parameters

- **Number of SOM neurons** and **Number of inputs:** Set when the network is created

- **Initial learning rate:** The starting learning rate from which all future learning rates are derived. This decreases over time during training.
- **Initial neighborhood size:** The starting radius around the winning neuron within which learning takes place. This decreases over time during training.
- **Learning decay rate:** The rate at which the learning rate decreases after each iteration.
- **Neighborhood decay rate:** The amount that the neighborhood size decreases after each iteration.

Kohonen trains a map in two phases. In the ordering phase the neighborhood covers more than half the map and shrinks to about one neuron, which arranges similar inputs near each other. In the convergence phase the neighborhood stays small while learning continues at a low rate, which spreads the inputs across the neurons. A new SOM's defaults give both phases: its neighborhood starts at a size based on the map's width and reaches zero well before the learning rate becomes small. When changing these parameters, have the neighborhood reach zero while the learning rate is still around a quarter of its starting value.

## Training

Double-click the interaction box to open the training dialog. The general process is covered in [unsupervised learning](../learning/unsupervisedLearning). The interaction box shows the current learning rate and neighborhood size as they shrink.

## Right Click Menu

Common right-click items are described on the [subnetwork](.) page.

- **Add current pattern to training data:** Add the current input pattern to the training dataset.
- **Train on current pattern...:** Train on the current input for a given number of iterations
- **Train once on current pattern** (<kbd>t</kbd>)
- **Train...:** Open the training dialog
- **Randomize** (<kbd>r</kbd>): Randomize the weights into the SOM layer
- **Reset SOM network:** Reset the learning rate and neighborhood size to their initial values.
- **Recall SOM memory:** Set the input layer activations to match the weights of the most active SOM neuron.

## References

- Kohonen, Teuvo (1990), [The Self Organizing Map](https://doi.org/10.1109/5.58325), *Proceedings of the IEEE*, 78:9.
