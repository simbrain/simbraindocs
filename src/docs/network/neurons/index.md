---
title: Neurons
layout: default
parent: Networks
has_children: true
nav_order: 50
---

# Neurons

Neurons, or nodes, are drawn as circles, with their activation inside. What activation represents depends on the neuron's update rule: sometimes a firing rate, sometimes a more abstract quantity.

## Neuron Update Rules

A neuron's update rule determines what kind of neuron it is, such as linear or sigmoidal. Each rule has its own page. This page covers what all neurons share. Some rules are [spiking](../spikingneurons), and [simulations](../../simulations) can define custom behaviors.

Some rules are activity generators, which ignore their inputs and only produce outputs. They are drawn as squares, and connections to them have no effect.

Most rules apply to both free neurons and [neuron arrays](../arraysMatrices). [Softmax](../arraysMatrices/softmax) and [Winner Take All](../arraysMatrices/wta) are for neuron arrays only, because they need all the activations in a layer at once.

## Graphical Conventions

<img src="/assets/images/neuronConventions.svg" alt="Neuron fill shows activation: red for 0.8, blue for -0.5, light gray for 0. A thick border marks a clamped neuron, a red border an excitatory neuron, and a square an activity generator" style="width:320px;"/>

A neuron's fill shows its activation: red above 0, blue below 0, and light gray at 0, with deeper color for larger values. The number inside is the rounded activation. Hover over a neuron or double-click it to see the exact value, and set the number of decimal places in [network preferences](../ui/networkPreferences#gui).

The border shows a neuron's state: thick when it is [clamped](#clamping), and red or blue when it has excitatory or inhibitory [polarity](#polarity). Activity generators are drawn as squares.

In more neurally realistic simulations, the colors can be read in terms of membrane voltage:

- **Zero**: An inactive neuron, not firing or firing at a very low rate. In terms of voltage, it is at its resting potential, its baseline charge, typically around −70 mV.
- **Positive** (red): Firing above its normal rate. In terms of voltage, it is above its resting potential, say −50 mV, and is said to be excited or depolarized.
- **Negative** (blue): Hard to interpret in terms of firing rate. In terms of voltage, it is below its resting potential, say −90 mV, and is said to be inhibited or hyperpolarized.

## Net Input

The input to a neuron is usually its weighted input, the sum of its incoming activations times their weights:

$$ net_{i} \;=\; \sum\limits_{j = 1}^N w_{ij}a_j$$ $$ a_i \;=\; f(net_{i})$$

Here $$f$$ is the neuron's update rule. More generally the input is a sum of post-synaptic responses, which lets spiking and non-spiking sources share one framework, plus bias and any input from [couplings](../../workspace/couplings). See [network update](../updateLogic) for details.

To make a neuron whose activation equals its weighted input, use a [linear neuron](linear) with slope 1 and bias 0. Linear neurons are useful for displaying unfiltered values.

## Polarity

Polarity is a property of a neuron that constrains the sign of all its outgoing weights. Weight sign, by contrast, belongs to each synapse.

- **Excitatory**: Red border. Outgoing weights are always positive. A weight set to a negative value takes its absolute value, so −5 becomes 5.
- **Inhibitory**: Blue border. Outgoing weights are always negative, so 5 becomes −5.
- **None**: Black border. Outgoing weights can have either sign.

<img src="/assets/images/polarity.svg" alt="An excitatory neuron with a red border sends only positive (red) weights, an inhibitory neuron with a blue border only negative (blue) weights, and a neuron without polarity weights of either sign" style="width:340px;"/>

The excitatory/inhibitory ratio of a [connection strategy](../connections) sets weight signs only for neurons without polarity. Polar neurons always keep their constraint.

## Time Step

Neurons with continuous-time rules integrate a differential equation using the network's time step. See [time](../updateLogic#time) on the network update page.

## Keyboard Adjustment

Selected neurons can be adjusted from the keyboard, even while the network runs, which is useful for exploring a network.

- **Up and down arrows**: Add or subtract the neuron's [increment](#common-neuron-properties) from its activation, ignoring bounds and the update rule
- **Alt/Option with the arrows**: Adjust activation in a way that respects the update rule's parameters and bounds. Not every rule supports this
- **Randomize** (<kbd>r</kbd>): Randomize the selected neurons. How depends on the update rule
- **Clear** (<kbd>c</kbd>): Set activations to 0 and clear incoming synapses and their delays

## Common Neuron Properties

To edit neurons, double-click them or see [setting properties](../buildingBasics#setting-properties). The dialog has these common properties, followed by the update rule's own parameters, described on its page.

- **Activation**: The neuron's current activity, interpreted according to its rule, such as a firing rate or a voltage
- **Label**: A name for the neuron
- **Clamped**: See [clamping](#clamping)
- **Clipping**: Keep activation between the lower and upper bounds
- **Upper bound** and **Lower bound**: Roles vary by rule, but generally the most and least activity a neuron can have. They also set the range of colors and of randomization
- **Priority**: Order of update in priority-based update. Lower numbers update first. See `View > Show priority table...`{: .ui}
- **Increment**: Amount the arrow keys change activation. Has no effect while the network runs
- **Polarity**: See [polarity](#polarity)
- **Add noise**: Add noise from a [randomizer](/docs/utilities/randomizers) to the activation after each update, to simulate stochastic activity

## Clamping

A clamped neuron is not updated, so it holds its current activation instead of consulting its update rule. It can still be changed from outside: by the arrow keys, by couplings, and by [input tables](../ui/testInputs), as in training dialogs. This matters because unclamped neurons often return to 0 on update, overwriting values set by hand. The clamp button on a [neuron collection](../neuroncollections) clamps all its neurons.

## Right-Click Menu

Most items are described in the [network menus](../ui/networkMenu#neuron-context-menu) page. One appears only here:

- **Create Neuron coupling**: Couple the neuron to other components. Send items pass a value such as activation to a consumer, and Receive items set a value from a producer. See [couplings](../../workspace/couplings).
