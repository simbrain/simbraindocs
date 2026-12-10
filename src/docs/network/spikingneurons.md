---
title: Spiking Neurons
layout: default
parent: Networks
has_children: false
nav_order: 60
---

# Spiking Neurons

Some neuron [update rules](neurons) produce "spikes", instantaneous firing events. These are used for more biologically realistic simulations. Activation, the number shown in the neuron, is usually a membrane potential, and when it passes a threshold the neuron fires and signals the neurons it connects to.

Since a spike has no numerical value, it has to be turned into a number when it reaches a synapse. [Spike responders](spikeresponders) do this.

<img src="/assets/images/spikingNonSpiking.gif" alt="A spiking neuron firing, and the neuron it connects to responding with a jump that decays" style="width:500px; border: 2px solid black;"/>

To see spike responders in action, try `Simulations > Feature demos > Network > Spike responders`. For a larger spiking network, try `Simulations > Neuroscience > Networks > Spiking network`.

## Visualizing Spikes

When a neuron spikes, it and its outgoing synapses turn the spiking color, yellow by default, so you can watch signals spread through the network. Drawing many synapses slows a simulation, so in large networks you can press <kbd>5</kbd> or use `View > Toggle weight visibility`{: .ui} to hide them, or use [Only show synapses when spiking](ui/networkMenu#only-show-synapses-when-spiking) to show each one only briefly as it carries a spike.

## Spike Times

Each spiking neuron records whether it spiked on the current time step and the time of its last spike, which learning rules like [STDP](synapses/stdp) use. In [scripts](../simulations/):

```kotlin
if (neuron.isSpike) {
    println("Neuron spiked at time ${neuron.lastSpikeTime}")
}
```

# Historical Comments

Historically, there has been a progression from one-dimensional (1D) to two-dimensional (2D) neuron models.

[Hodgkin-Huxley](neurons/hodgkinHuxley) is the original model, which is quite complex, involving four or five state variables.

[Integrate-and-Fire](neurons/integrateAndFire) is a simpler model, often 1D, though some versions extend to 2D.

[FitzHugh-Nagumo](neurons/fitzhughNagumo) was designed as a simplification of the Hodgkin-Huxley model. This 2D dynamical system captures much of the variability and behavior seen in Hodgkin-Huxley. It effectively models voltage traces and spike timings, demonstrating that simpler models can approximate the more complex original.

Following these models, there were attempts to not only model voltage traces but also capture spike dynamics and timings using 2D simplifications. These models can reproduce bursting behavior. The second variable in these models usually represents some form of adaptation.

## Spike Timing Emphasis

Models with a spike timing emphasis aim to reproduce accurate spike timings and realistic voltage traces. They are designed to diverge to infinity, a feature of their construction. Examples include [Izhikevich](neurons/izhikevich), [Integrate-and-Fire](neurons/integrateAndFire), [Adaptive Exponential Integrate-and-Fire (AdEx)](neurons/adaptiveExIntegAndFire), and [Morris-Lecar](neurons/morrisLecar).

[AdEx](neurons/adaptiveExIntegAndFire) is considered a gold standard for spike timing. It excels at predicting when spikes will occur in response to input and can produce realistic voltage traces. However, these are unstable dynamical systems, often requiring "reset" mechanisms to handle divergence. Among these models, AdEx is the best at predicting the exact timing of spikes after an input, whereas Izhikevich and quadratic Integrate-and-Fire models may not diverge to infinity quickly enough, resulting in delayed spikes. IntFire models, on the other hand, may produce spikes too soon.

## Membrane Trace Emphasis

Models focusing on membrane potential traces include [FitzHugh-Nagumo](neurons/fitzhughNagumo), [Hodgkin-Huxley](neurons/hodgkinHuxley), and [Morris-Lecar](neurons/morrisLecar). These models are good at producing accurate voltage traces and do not diverge to infinity. Instead, they treat spikes as certain values and reset afterward.

These models include recovery variables that simulate the depletion and replenishment of certain chemicals in the neuron. After reaching a threshold, sodium ions rush into the cell, and the gradient diffusion follows an exponential curve, initially rapid but then saturating as equilibrium is approached. This process is not limited by the depletion of ions but by the rate at which they can be replenished. The response to this saturation often involves the opening of calcium channels, allowing calcium ions to exit the cell. The energy expended is primarily in resetting the neuron rather than firing the spike itself, often involving active pumps.

[Morris-Lecar](neurons/morrisLecar) is closely related to FitzHugh-Nagumo and focuses on modeling calcium dynamics. It can generate accurate voltage traces without directly modeling sodium dynamics. FitzHugh-Nagumo models ion saturation effects, particularly sodium, and captures the general behavior of ion influx and efflux.

## Background Currents

Without some background current, a neuron needs a lot of input to reach threshold, which is unrealistic, and too much input can push it into unstable, seizure-like activity.

Neurons naturally maintain a sub-threshold excited state due to the averaged activity from other neurons. This background activity keeps them close to the boundary between quiescence and excitability, facilitating synaptic transmission.

## Avoiding Instability

- The time step should be small, but 0.1 is usually sufficient.
- Be careful with time constants: they must be positive and non-zero.
- The time constant should be significantly larger than the time step. Lower time constants increase instability; values below 1 can be particularly problematic. Ideally, the time constant should be at least 10.
- A time constant of around 3 is acceptable for spike responders, as neurotransmitters are quickly cleared from the synaptic cleft, ensuring transmission. The rise and decay of these signals require careful consideration.

# List of Spiking Neurons

- [Adaptive Exponential Integrate and Fire](neurons/adaptiveExIntegAndFire)
- [FitzHugh-Nagumo](neurons/fitzhughNagumo)
- [Hodgkin-Huxley](neurons/hodgkinHuxley)
- [Integrate-and-Fire](neurons/integrateAndFire)
- [Izhikevich](neurons/izhikevich)
- [Morris-Lecar](neurons/morrisLecar)
- [Spiking Threshold](neurons/spikingThreshold)
- [Stochastic Spike Generator](neurons/stochastic)
