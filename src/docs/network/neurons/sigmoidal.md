---
title: Sigmoidal
layout: default
grand_parent: Networks
parent: Neurons
has_children: false

# Sigmoidal Neuron

The sigmoidal rule is the classic S-shaped function used in backprop and familiar throughout the biological sciences. It is nearly linear around its midpoint and approaches its upper and lower bounds nonlinearly away from it, so it is sometimes called a squashing function. In neuroscience it represents the saturation of firing rate: a neuron can only fire so fast or so slowly. Because it is differentiable, it can be used in gradient descent methods like backprop.

There are two variants, labeled Sigmoidal (discrete) and Sigmoidal (continuous). The discrete rule is memoryless: it applies the sigmoid to the current input, and that's it. The continuous rule integrates its input over time in an internal variable, so its activation combines what it received at earlier time steps with what it receives now.

## Discrete vs. Continuous

In the discrete case, the activation is the sigmoid $$f$$ applied to the current weighted input, $$f(W)$$.

In the continuous case, a net activation $$x_i$$ integrates the input over time,

$$
c \frac{dx_i}{dt} = -a x_i(t) + \sum_j w_{ij} r_j(t)
$$

where $$r_j$$ are the incoming activations, $$a$$ is the leak constant, and $$c$$ is the time constant. Integrating with Euler's method gives

$$
x_i(t + \Delta t) = x_i(t)\left(1 - \frac{a \Delta t}{c} \right) + \frac{\Delta t}{c} \sum_j w_{ij} r_j(t)
$$

and $$x_i$$, plus the output bias, is passed through the sigmoid to give the activation. With a leak constant of 1 and a time constant equal to the network time step, the continuous rule behaves like the discrete one.

## Sigmoidal Forms

The specific form of the sigmoidal function is set by the *Implementation* parameter. All forms are scaled by an upper bound $$u$$, lower bound $$l$$, slope $$m$$, and bias $$b$$.

### Logistic

$$
a = \frac{u - l}{2} \cdot \frac{1}{1 + e^{-\frac{4m(W + b)}{u - l}}} + l
$$

### Tanh

$$
a = \frac{u - l}{2} \cdot \tanh\left(\frac{2m(W + b)}{u - l}\right) + \frac{u + l}{2}
$$

### Arctangent

$$
a = \frac{u - l}{\pi} \cdot \arctan\left(\frac{\pi m(W + b)}{u - l}\right) + \frac{u + l}{2}
$$


## Parameters

- **Implementation**: The form of the sigmoid: Logistic, Tanh, or Arctangent
- **Slope** ($$m$$): Steepness of the sigmoid

The bias $$b$$ is the neuron's own bias, a [common neuron property](index#common-neuron-properties). The continuous variant adds:

- **Time constant** ($$c$$): How quickly the net activation integrates its input. Larger values respond more slowly.
- **Leak constant** ($$a$$): How strongly the net activation decays back to baseline without input
- **Output bias**: Added to the net activation just before the sigmoid. Unlike the neuron's bias, it is not integrated, so it shifts the output immediately.

Each continuous neuron also shows its net activation.

For all other parameters, see [common neuron properties](/docs/network/neurons/index#common-neuron-properties)
