---
title: Synapses
parent: Networks
layout: default
has_children: true
nav_order: 70
---

# Synapses

Synapses, or weights, carry activity from one neuron to another. They exist either as free synapses or within [synapse groups](../synapsegroups). This page covers what all synapses share. Each learning rule has its own page.

# Graphical Conventions

<img src="/assets/images/synapseConventions.svg" alt="Three synapses drawn upward from source to target: a large red disc for strength 0.8, a small blue disc for -0.3, and a tiny gray disc for 0" style="width:260px;"/>

A free synapse is drawn as a line ending in a disc. The disc's size shows how far the strength is from 0 toward its upper or lower bound. Hover over a synapse or double-click it to see the exact strength. These conventions can be changed in [network preferences](../ui/networkPreferences).

- **Excitatory** (red): A positive weight. It makes the post-synaptic neuron more likely to fire, "heating things up," as it were. Biologically, an excitatory synapse releases neurotransmitters that raise the post-synaptic voltage, as AMPA synapses do.
- **Inhibitory** (blue): A negative weight. It makes the post-synaptic neuron less likely to fire, "cooling things down." Biologically, it releases neurotransmitters that lower the post-synaptic voltage, as GABA synapses do.
- **Zero** (small gray disc): A weight of 0, a mathematical way of representing the absence of a connection.

## Common Synapse Properties

To edit synapses, double-click them or see [setting properties](../buildingBasics#setting-properties). The dialog has these common properties, followed by the learning rule's parameters and any [spike responder](../spikeresponders).

- **Strength**: The weight, shown by the size of the disc
- **Learning rule**: How the strength changes, usually based on the neurons it connects
- **Spike responder**: How the synapse responds when its presynaptic neuron, which must be spiking, spikes. See [spike responders](../spikeresponders)
- **Enabled**: When unchecked, the synapse transmits nothing, as if it did not exist
- **Clamped**: The strength is not changed by learning rules or supervised learning, though it can still be set by the keyboard and [input tables](../ui/testInputs). Compare [clamped neurons](../neurons/#clamping)
- **Increment**: Amount the arrow keys change the strength
- **Upper bound** and **Lower bound**: Roles vary by rule, but generally the largest and smallest strength. They also set the range of sizes and of randomization. For some rules they only limit how large the synapse is drawn
- **Delay**: Number of time steps before the presynaptic activation is delivered

## Keyboard Adjustment

[Select](../buildingBasics#selecting-objects) synapses, for example with <kbd>w</kbd>, to adjust them from the keyboard:

- **Arrow keys**: Up or right increases strength, down or left decreases it
- **Randomize** (<kbd>r</kbd>)
- **Clear** (<kbd>c</kbd>): Clear the post-synaptic response and delay queue. Strengths are unchanged
- **Hard clear** (<kbd>Shift+C</kbd>): Also set strengths to 0

## Right-Click Menu

Most items are described in the [network menus](../ui/networkMenu#synapse-context-menu) page. One appears only here:

- **Create Synapse coupling**: Couple the synapse to other components. Send items pass its strength to a consumer such as a time series plot, and Receive items set it from a producer. See [couplings](../../workspace/couplings).
