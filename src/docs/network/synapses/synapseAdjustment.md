---
title: Synapse Adjustment Dialog
layout: default
parent: Synapses
grand_parent: Networks
nav_order: 70
---

# Synapse Adjustment Dialog

The synapse adjustment dialog adjusts many weights at once. Open it by selecting weights and pressing <kbd>Cmd/Ctrl+R</kbd>, or from a [synapse group](../synapsegroups). The top shows [statistics](#statistics-panel) for the weights. Each tab below adjusts them in one way when you press `Apply`{: .button}, and the statistics update right away.

If applied to weights whose source neuron is excitatory or inhibitory and thus shows up with a red or blue border (see [polarity](../neurons/#polarity)), changes made in the panel can be "flipped" to respect that neuron's polarity constraint. Thus, for example, if you set the weights on a fully connected set of inhibitory neurons to a distribution with mean 1, the result will be a distribution of weights with mean -1. 

<img src="/assets/images/synapseAdjustmentPanel.png" alt="Synapse adjustment dialog with a histogram of weight strengths above tabs for randomizing, perturbing, pruning, scaling, and setting the E/I ratio" style="width:400px;"/>

## Statistics Panel

Basic statistics and a [histogram](../../plots/histogram) of the weights. The dropdown chooses which weights are shown and adjusted:

- **Both**: All weights
- **Overlay**: All weights, with inhibitory weights shown by absolute value
- **Excitatory**: Only positive weights
- **Inhibitory**: Only negative weights

## Randomizer

Set strengths to values drawn from a [randomizer](../../utilities/randomizers).

## Perturber

Add values drawn from a [randomizer](../../utilities/randomizers) to the strengths.

## Pruner

Remove weights whose absolute value is below a threshold. With a threshold of 0.25, weights of 0.1 and −0.1 are both removed.

## Scaler

Scale all strengths up or down by a percentage.

## E/I Ratio Adjuster

Flip the signs of weights to reach a ratio of excitatory to inhibitory weights. Weights from polar neurons keep their sign, so the ratio is reached by changing weights from neurons without polarity. See [Excitatory/Inhibitory Ratio](../connections/#excitatoryinhibitory-ratio).

## Working with Connection Strategies

Some [connection strategies](../connections/) set weights to fixed values such as 1 or −1, while others draw them from distributions, using [weight initializers](../connections/#weight-initializers). Use this dialog to adjust them afterward. To keep the excitatory/inhibitory ratio, adjust excitatory and inhibitory weights separately, using the dropdown.
