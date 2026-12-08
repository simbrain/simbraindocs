---
title: Fitzhugh Nagumo
layout: default
grand_parent: Networks
parent: Neurons
has_children: false
---


# FitzHugh-Nagumo

The FitzHugh-Nagumo rule is a two-variable spiking neuron model that captures the basic dynamics of an action potential. It models a neuron's voltage and a recovery variable, producing realistic spike-like behavior.

The neuron's state is described by two coupled differential equations:

$$
\frac{dv}{dt} = v - \frac{v^3}{3} - w + I \\
\frac{dw}{dt} = a(bv + 0.7 - c w)
$$

Where:

- $$v$$ is the membrane potential (activation).
- $$w$$ is a recovery variable.
- $$I$$ is total input: external input, background current, and optional noise.
- $$a, b, c$$ are model parameters controlling the shape and timing of spikes.
- A spike is recorded on the step $$v$$ rises through the threshold.

The rule models oscillatory behavior, rest states, and excitability, and is commonly used in computational neuroscience to simulate spiking behavior without the complexity of full Hodgkin-Huxley dynamics.

## Parameters

- **A (recovery rate)**: Controls how strongly the recovery variable responds to changes in voltage.
- **B (rec. voltage dependence)**: Scales how much voltage affects the recovery dynamics.
- **C (rec. self dependence)**: Determines how quickly the recovery variable returns to baseline.
- **Spike threshold**: A spike is recorded when the voltage rises through this value. The default is 1.
- **Background Current**: Constant input current applied to the neuron.

For all other parameters, see [common neuron properties](/docs/network/neurons/index#common-neuron-properties)