---
title: Softmax
layout: default
grand_parent: Networks
parent: Neuron Arrays and Weight Matrices
has_children: false
---

# Softmax Rule

The softmax rule converts a vector of values (logits) into a probability distribution. It is primarily used in classification tasks where outputs represent class probabilities.

<img src="/assets/images/softmax.svg" alt="The same logits turned into probabilities at three temperatures: at 0.5 the largest dominates, at 3 the distribution is nearly flat" style="max-width: 100%;"/>

It is available only for [neuron arrays](.), since it needs all the inputs in a layer at once.

## Algorithm

For a layer with inputs $$x_1, x_2, \ldots, x_n$$ and biases $$b_1, b_2, \ldots, b_n$$, the softmax activation for neuron $$i$$ is:

$$
a_i = \frac{e^{(x_i + b_i - \max(x)) / T}}{\sum_{j=1}^{n} e^{(x_j + b_j - \max(x)) / T}}
$$

where:

- $$T$$ is the temperature parameter
- $$\max(x)$$ is subtracted to prevent numerical overflow

The activations lie between 0 and 1 and sum to 1, so they can be read as probabilities.

## Temperature Parameter

Temperature sets how sharp the distribution is. At 1 it is standard softmax. Higher temperatures are "hotter", flattening the distribution so all options become more equally likely. Lower temperatures are "cooler", letting the largest value dominate, and as the temperature approaches 0, softmax approaches argmax, which picks only the largest.

## Parameters

- **Temperature:** $$T$$, described above
