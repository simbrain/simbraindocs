---
title: Winner Take All
layout: default
grand_parent: Networks
parent: Neuron Arrays and Weight Matrices
has_children: false
nav_order: 200
---

# Winner Take All Rule

On each update, the neuron with the highest net input wins and is set to the win value, and all others are set to the lose value. Ties are broken at random. It models categorical choice and inhibitory competition, where only one output should be active at a time. It is available only for [neuron arrays](.).

<img src="/assets/images/wta.svg" alt="The neuron with the highest net input, 0.8, is set to 1 and the others to 0" style="width:420px;"/>

## Parameters

- **Win value** and **Lose value**: Activations of the winner and the others
- **Use random** and **Random probability**: Pick a random winner, regardless of input, with this probability
