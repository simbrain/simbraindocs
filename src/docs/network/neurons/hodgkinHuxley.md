---
title: Hodgkin-Huxley
layout: default
grand_parent: Networks
parent: Neurons
has_children: false
---

# Hodgkin-Huxley

The [Hodgkin-Huxley](https://en.wikipedia.org/wiki/Hodgkin%E2%80%93Huxley_model) model explains the action potential with voltage-gated sodium and potassium channels. Hodgkin and Huxley built it in 1952 from measurements of the squid giant axon, and it is the basis of most detailed neuron models. Simpler spiking models such as [FitzHugh-Nagumo](fitzhughNagumo) and [Morris-Lecar](morrisLecar) are reductions of it.

To get a feel for this, use `Simulations > Neuroscience > Neurons > Hodgkin-Huxley neuron`.

Activation is the membrane potential in mV, resting at −65. Time is in ms and current in µA/cm². The rule uses exponential Euler integration, so it stays stable at any network time step, but it is accurate only at small steps, about 0.01 to 0.025. A neuron set to this rule starts at whatever activation it had, so set its activation to −65 to start it at rest.

The voltage $$V$$ follows

$$
C\frac{dV}{dt} = I - g_{Na}\, m^3 h\,(V - E_{Na}) - g_K\, n^4 (V - E_K) - g_L (V - E_L)
$$

where $$I$$ is the neuron's input plus background current. Each gate $$x$$ (m, h, or n) is a fraction of channels open, between 0 and 1, and follows

$$
\frac{dx}{dt} = \alpha_x(V)(1 - x) - \beta_x(V)\,x
$$

with Hodgkin and Huxley's voltage-dependent rates $$\alpha_x$$ and $$\beta_x$$. Sodium activation m opens quickly as voltage rises, sodium inactivation h closes more slowly, and potassium activation n opens more slowly still. The maximal conductances are $$g_{Na} = 120$$, $$g_K = 36$$, and $$g_L = 0.3$$ mS/cm².

A spike is recorded when the voltage rises through 0 mV.

## Connecting Hodgkin-Huxley neurons

Synapses from a Hodgkin-Huxley neuron start with a [jump and decay](/docs/network/spikeresponders/jumpdecay) [spike responder](/docs/network/spikeresponders/), and each weight sets the peak of its synaptic current, in µA/cm². Keep a responder on them. Without one, a synapse passes on the source's voltage, about −65 mV at rest, times its weight at every step, which swamps the small currents the model works with. Voltage is clipped to ±1000 mV so this cannot produce NaN values, but the network will not behave sensibly.

## Parameters

- **Sodium channels (%)**: Percent of sodium channels available. 0 blocks them all, as the toxin TTX does.
- **Potassium channels (%)**: Percent of potassium channels available. 0 blocks them all, as TEA does.
- **Sodium reversal potential (mV)**: Voltage at which no net sodium current flows.
- **Potassium reversal potential (mV)**: Voltage at which no net potassium current flows.
- **Capacitance (µF/cm²)**: Membrane capacitance. Higher capacitance makes the voltage change more slowly.
- **Background current (µA/cm²)**: Constant current injected into the neuron, added to its input.

Each neuron also shows its gates m, h, and n and its latest sodium and potassium currents.

For all other parameters, see [common neuron properties](/docs/network/neurons/index#common-neuron-properties)
