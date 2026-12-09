---
title: Timed Accumulator
layout: default
grand_parent: Networks
parent: Neurons
has_children: false
published: false
---

# Timed Accumulator Neuron Model

The Timed Accumulator Neuron is a stochastic spiking neuron model commonly used in cortical branching simulations. The model employs a timed accumulator that normalizes its inputs using the softmax function. This function assigns each synaptic weight a probability value, and the neuron spikes with a probability proportional to the softmax'd value of that weight. 

The neuron can also spike spontaneously with a certain probability and has a refractory period where it cannot spike again for a set amount of time.

## Softmax Function

The softmax function used to normalize inputs is defined as:

$$
\text{softmax}(x_i) = \kappa \cdot \frac{\exp(x_i)}{\sum \exp(X \cdot b)}
$$

Where:
- $$ x_i $$ are the synaptic weights,
- $$ b $$ controls the steepness of the softmax function,
- $$ \kappa $$ acts as a global gain parameter.

## How It Works

On each time step, a neuron in its refractory period does nothing. Otherwise it may spike spontaneously, with probability *Spike prob.*, setting its activation to 1. If it does not, each incoming synapse may make it spike, with probability

$$
P(\text{spike}) = \frac{\kappa \cdot \text{PSR}}{\text{expSum}}
$$

where PSR is the synapse's post-synaptic response and expSum is the sum of the exponentiated weights. After a spike the neuron enters its refractory period.

## Parameters

- **Ref. period**: Time after a spike before the neuron can spike again
- **Spike prob.**: Probability of spiking spontaneously, regardless of input
- **Shape parameter** ($$b$$): Steepness of the softmax, which sets how sharply the neuron distinguishes stronger from weaker weights
- **Gain** ($$\kappa$$): Scales the overall probability of spiking

For all other parameters, see [common neuron properties](/docs/network/neurons/index#common-neuron-properties)
