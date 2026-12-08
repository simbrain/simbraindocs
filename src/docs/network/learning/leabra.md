---
title: Leabra
layout: default
parent: Learning
grand_parent: Networks
has_children: false
nav_order: 35
---

# Leabra

Leabra is a framework for modeling cognition with biologically based networks, developed by Randall O'Reilly and colleagues and presented in [Computational Cognitive Neuroscience](https://compcogneuro.org/). Simbrain implements a simplified version of it in a series of simulations, each adding one idea to the ones before.

To get a feel for this, use the simulations in `Simulations > Leabra`, in order.

Leabra rests on three ideas, each introduced by one of the first three simulations.

In the point neuron model, each neuron is a single point whose membrane potential is pulled by excitatory, inhibitory, and leak channels, and whose output is a firing rate. See [point neuron](../neurons/pointNeuron) and the `Point neuron`{: .sim} simulation.

In layer inhibition, inhibitory interneurons keep only a few neurons in each layer active. Leabra models them with feedforward-feedback (FFFB) inhibition, computed from each layer's average input and average activity. FFFB replaced the k-winners-take-all (kWTA) inhibition of earlier versions of Leabra. See the `Layer inhibition`{: .sim} simulation.

In error-driven learning, on each trial, the network first settles with only the input clamped, giving its own guess (the minus phase), then settles again with the correct output also clamped (the plus phase). Each weight changes according to the difference between the two phases, using the XCAL learning function. See the `Error-driven learning`{: .sim} simulation.

The later simulations build on these to model working memory and its gating by the basal ganglia, after the PBWM model of O'Reilly and Frank (2006). They are beta simulations, shown when *Show beta simulations* is enabled in [workspace preferences](../../workspace/preferences).

The `Point neuron`{: .sim} simulation uses the [point neuron](../neurons/pointNeuron) update rule, which is available for any neuron. The other simulations use a Leabra rule for [neuron arrays](../arraysMatrices) that combines point neurons with FFFB inhibition and works together with a Leabra trainer. These are available only in the Leabra simulations.
