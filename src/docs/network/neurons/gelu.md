---
title: GELU
layout: default
grand_parent: Networks
parent: Neurons
has_children: false
---

# GELU (Gaussian Error Linear Unit)

The GELU (Gaussian Error Linear Unit) is a smooth, non-linear activation function commonly used in modern deep learning architectures like transformers. It provides a differentiable alternative to ReLU that weights inputs by their magnitude rather than using a hard threshold.

The GELU function is defined as:

$$
a = \frac{x}{2} \left(1 + \tanh\left(\sqrt{\frac{2}{\pi}} \left(x + 0.044715 x^3\right)\right)\right)
$$

Where:

- $$x$$ is the input to the neuron,
- $$a$$ is the resulting activation.

It is close to 0 for large negative inputs and close to the identity for large positive inputs, with a smooth transition in between shaped by the Gaussian cumulative distribution function. This gives better gradient flow than ReLU while staying cheap to compute.

GELU has no configurable parameters beyond the [common neuron properties](/docs/network/neurons/index#common-neuron-properties).
