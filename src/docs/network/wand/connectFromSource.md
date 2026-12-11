---
title: Connect From Selection
layout: default
parent: Wand Tool
grand_parent: Networks
has_children: false
---

# Connect From Selection Action

Paints connections: creates synapses from the [source neurons](../buildingBasics#source-target) to each neuron the wand touches. Mark the sources by selecting them and pressing <kbd>1</kbd>, then paint over the targets. Painting over many targets from one source makes a fan-out pattern, and painting one target from many sources makes a convergent one.

<img src="/assets/images/wandConnectFromSelection.svg" alt="A source neuron, outlined in red, sends new synapses to the four neurons a wand stroke passed over" style="width:300px;"/>

# Parameters

- **Connection strategy**: The [connection strategy](../connections/) used to connect the sources to each touched neuron, and to set the new weights

For [common properties](.#common-properties) like Letter, Color, and Radius, see the main wand tool page.
