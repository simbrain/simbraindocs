---
title: Non Responder
layout: default
grand_parent: Networks
parent: Spike Responders
has_children: false
nav_order: 5
---

# Non Responder

The non responder gives standard connectionist behavior: the post-synaptic response is the weight times the source activation, as in a non-spiking network. It can be used to mix spiking and non-spiking dynamics, but spikes are then ignored, and a spiking neuron's membrane potential is simply multiplied by the weight, which is usually not realistic.
