---
title: Integrate and Fire Rule
layout: default
grand_parent: Networks
parent: Neurons
has_children: false
---

# Integrate-and-Fire

The linear, leaky integrate-and-fire model is perhaps the most widely used [biologically realistic model neuron](https://en.wikipedia.org/wiki/Biological_neuron_model), owing to its simplicity, its efficiency, and its closed-form solution. "Integrate-and-fire" refers to any model of how neurons *integrate their inputs and fire in response*, on the assumption that this is the most important thing neurons do, which makes such models a good abstraction for large networks. Here we follow the convention of using the term for the linear, leaky version. Other integrate-and-fire models include [Izhikevich's](izhikevich) and the [adaptive exponential](adaptiveExIntegAndFire) model.

In this model, input currents, not tied to any specific ion channel, push the membrane potential away from rest, and the potential decays exponentially back toward rest. When it passes a threshold the neuron fires, and the potential is held at a reset value for a refractory period, whatever its input.

This is a [spiking neuron](../spikingneurons). Its activation is its membrane potential, and it flashes yellow when it spikes.

Activation is computed by integrating the following differential equation using Euler's method:

$$
\frac{dV_m}{dt} = \frac{-(V_m - V_{rest}) + R_m (I_{syn} + I_{bg})}{\tau}
$$

Where:

- $$V_m$$: membrane potential (activation),
- $$V_{rest}$$: resting potential,
- $$R_m$$: membrane resistance,
- $$I_{syn}$$: total synaptic input,
- $$I_{bg}$$: background current,
- $$\tau$$: time constant.

## Parameters

- **Threshold (mV)**: Membrane voltage at which the neuron fires a spike.
- **Reset potential (mV)**: Voltage to which the neuron resets immediately after spiking.
- **Resting potential (mV)**: Voltage that the neuron decays toward in the absence of input.
- **Resistance (MΩ)**: Scales how strongly current inputs affect the voltage.
- **Background current (nA)**: Constant injected current that shifts baseline activity.
- **Time constant (ms)**: Determines how quickly the voltage returns toward rest.
- **Refractory period (ms)**: Minimum time after a spike before the neuron can spike again.

For all other parameters, see [common neuron properties](/docs/network/neurons/index#common-neuron-properties)