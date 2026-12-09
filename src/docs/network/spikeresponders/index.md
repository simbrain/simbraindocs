---
title: Spike Responders
layout: default
parent: Networks
has_children: true
nav_order: 80
---

# Spike Responders

In Simbrain, spikes are instantaneous: each is modeled as a Dirac delta function, 1 at a single moment and 0 at all others, and no spike is stronger than another. But real effects take time. A spike responder turns each instantaneous spike into a response that extends over time, which drives the target neuron. Synapses from spiking neurons use a spike responder, and its jump height is the synapse's strength.

<img src="/assets/images/spikingNonSpiking.gif" alt="A spiking neuron firing, and the neuron it connects to responding with a jump that decays" style="width:500px; border: 2px solid black;"/>

The top right neuron in the image here shows a spike responder in action. When the neuron that connects to it spikes, the spike responder produces a 1 which then decays to zero (see Jump and Decay). To see this spike response in Simbrain, use `Simulations > Neuroscience > Neurons > Spiking neuron`.

New synapses and weight matrices from a neuron whose activation is a membrane voltage (integrate and fire, AdEx, Izhikevich, Hodgkin-Huxley, Morris-Lecar, and FitzHugh-Nagumo) start with a [jump and decay](jumpdecay) responder, so they pass on spikes rather than the voltage itself. Synapses that already exist keep their responders when a neuron's update rule changes, so after switching neurons to one of these rules, give their outgoing synapses a responder.

To get a feel for how spike responders work, use the two spike responder simulations in `Simulations > Feature demos > Network`.

## Common Parameters

To edit a synapse's spike responder, double-click the synapse and open the spike responder tab. All responders except the non responder have this parameter:

- **Spike Probability**: When enabled, each spike is transmitted only with this probability, modeling probabilistic synaptic transmission

## More details

In biological settings, when a spike arrives at a post-synaptic cell (the target neuron of the spiking neuron), a "wave" of activation is created. This is modeled using a "response function" which characterizes a synaptic current, the influx of chemicals into a target cell which occurs when vesicles are released from a source neuron. In more formal terms (most) spike responders perform a convolution of some function and the Dirac delta function representing spikes.

The input to a neuron using the synaptic input type uses the post synaptic response as determined by the impinging synapses' post-synaptic response, as determined by the spike responder. This input takes many forms depending on the neuron type of the post-synaptic cell, but the general form of the input equation is as follows:

$$ x_{syn} \;=\; \sum\limits_{j = 1}^N PSR_j(\Delta_{spk}, w_{j})$$

Where $$ x_{syn}$$ represents either pure synaptic current, the conductance (or fraction of open ion channels of a given type), or net input depending on the target neuron. $$PSR_j$$ is the post synaptic response of synapse $$j$$ as determined its the spike responder. The spike responder determines the $$PSR$$ using two variables: $$\delta spk$$ or the time since the last spike of the pre-synaptic neuron, and $$w_j$$, the absolute synaptic efficacy (also known as the "strength" or "weight") of the impinging synapse.

In sum, the target neuron receives the response function scaled by the weight. The response function can be thought of as the wave form of the response to a spike, and the different responders give quite different dynamics.
