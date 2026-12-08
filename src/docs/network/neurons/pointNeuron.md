---
title: Point Neuron
layout: default
grand_parent: Networks
parent: Neurons
has_children: false
---

# Point Neuron

The point neuron is the neuron model of [Leabra](../learning/leabra), from chapter 2 of O'Reilly et al., [Computational Cognitive Neuroscience](https://compcogneuro.org/). It treats the neuron as a single point with three kinds of channels: excitatory, inhibitory, and leak. Each pulls the membrane potential toward its own reversal potential, in proportion to how open it is, and the potential settles where the pulls balance. All values are normalized to lie between 0 and 1.

To get a feel for this, use `Simulations > Leabra > Point neuron`.

Incoming synapses with positive weights drive the excitatory conductance $$g_e$$, and those with negative weights drive the inhibitory conductance $$g_i$$. Each input is summed, clipped to the range 0 to 1, and smoothed over time. The membrane potential $$V$$ then follows

$$
\frac{dV}{dt} = g_e \bar{g}_e (E_e - V) + g_i \bar{g}_i (E_i - V) + \bar{g}_l (E_l - V)
$$

where the $$\bar{g}$$ terms are the maximum conductances and the $$E$$ terms are the reversal potentials.

The output function sets what the neuron's activation shows:

- **Rate code**: A firing rate between 0 and 1. It is zero until excitation is strong enough to hold the membrane at threshold, then rises steeply and saturates, using the function $$x/(x+1)$$, where $$x$$ is gain times the excess excitation.
- **Membrane potential**: The membrane potential itself.
- **Spiking**: The membrane potential, which resets after each spike. A spike occurs when it passes the threshold potential.

## Parameters

- **Output function**: Rate code, Membrane potential, or Spiking, as described above.
- **Excitatory reversal**: Potential that excitatory input pulls toward.
- **Inhibitory reversal**: Potential that inhibitory input pulls toward.
- **Leak reversal**: Resting potential, which the membrane settles to with no input.
- **Reset potential**: Potential the membrane resets to after a spike.
- **Threshold potential**: Membrane potential at which the neuron starts to fire.
- **Gain**: How steeply the rate code rises above threshold. Enabled when the output function is Rate code.

The Conductances tab has the maximum conductances:

- **Max excitatory conductance**: Higher values pull the membrane toward the excitatory reversal faster.
- **Max inhibitory conductance**: Higher values pull the membrane toward the inhibitory reversal faster.
- **Leak conductance**: Higher values pull the membrane toward the leak reversal faster.

Each neuron also shows its membrane potential and its excitatory and inhibitory conductances.

For all other parameters, see [common neuron properties](/docs/network/neurons/index#common-neuron-properties)
