---
title: Network Update
layout: default
parent: Networks
has_children: false
nav_order: 20
---

# Network Update

Each time a network is iterated, from the [workspace](../workspace/workspaceUpdate) or its own run controls, it runs a list of update actions. By default there is one, [buffered update](#buffered-update), in which every network model (neurons, neuron collections, arrays, weight matrices, subnetworks, and so on) first gathers its inputs and then updates. Because all inputs are gathered before anything changes, the result does not depend on the order in which models were created.

Update is broken into small steps, each handled by a rule that can be swapped out. This is what lets one framework cover connectionist networks, spiking networks, and array-based networks, and mix them in one network.

## From inputs to activations

<img src="/assets/images/updateScalar.svg" alt="Source activations pass through weights to PSRs, which are summed into the target's input buffer along with coupling input; the update rule turns the buffer into a new activation" style="max-width: 90%;">

Each incoming synapse multiplies its source activation by its [strength](synapses), giving a post-synaptic response (PSR), which it can [delay](synapses) by some iterations. The PSRs are summed into the target neuron's input buffer, along with its bias, input from [couplings](../workspace/couplings), and current from [gap junctions](gapJunctions). The target's update rule turns the buffer into a new activation, and the buffer is cleared for the next iteration.

The dark boxes are rule objects, each chosen and set in the [property editor](../utilities/propertyEditor) of the neuron or synapse it belongs to. An [update rule](neurons/) computes the neuron's activation. A [learning rule](synapses) changes the weight using only the activity of the two neurons it connects; weights can also be trained from outside with a [trainer](learning/supervisedLearning). A [spike responder](spikeresponders) shapes the PSR over time when the source neuron spikes, for example making it jump and then decay.

Each rule keeps its own state variables, such as the recovery variable of an [Izhikevich](neurons/izhikevich) neuron, shown under *State variables* in the property editor. Swapping a rule is therefore a cheap intervention: changing a neuron from linear to Izhikevich leaves its connections and other properties intact.

## Arrays and weight matrices

<img src="/assets/images/updateArray.svg" alt="The same flow for arrays: each input array passes through a weight matrix to a PSR matrix whose row sums are added into the target array's input buffer" style="max-width: 90%;">

[Neuron arrays and weight matrices](arraysMatrices) follow the same structure, with arrays and matrices in place of single values. Instead of the usual matrix-vector product, a weight matrix first multiplies each of its rows elementwise by the source activations, giving a PSR matrix, and then sums the rows. Splitting the product in two lets a spike responder act on each entry of the PSR matrix before the sum. The target array adds the row sums from all its incoming matrices, so spiking and non-spiking sources can feed the same array.

The rule objects are the same ones, set in the property editors of the weight matrix and neuron array. Their state variables become arrays, so an Izhikevich neuron array behaves like a set of Izhikevich neurons.

## Buffered update

Buffered update runs in two phases:

```kotlin
for model in networkModels:
    model.accumulateInputs()
for model in networkModels:
    model.update()
```

The first loop fills every model's input buffer, as described above. The second applies the update rules. Since no activation changes until every buffer is full, each model sees the previous iteration's activations, and activity moves forward one connection per iteration.

Within each phase, free neurons go first, followed by other models in a fixed order: neuron collections, neuron arrays, tensor layers, connectors such as weight matrices, synapse groups, and subnetworks. Free synapses with learning rules update last, so their learning rules see the activations of the current iteration.

[Subnetworks](subnetworks/) update their own models in their own way. A [feed-forward network](subnetworks/feedForward), for example, passes activity from its input layer to its output layer in a single iteration.

### Why buffering matters

Without buffering, the result can depend on the order in which neurons update. In the chain below, the weights are 1 and the bottom neuron is clamped at 1. If the middle neuron updates first, it passes its new activation up in the same iteration, and all three neurons are active. If the top neuron updates first, its input is still 0, so only the middle neuron becomes active. Buffered update always gives the second result, whatever the order.

<img src="/assets/images/updateOrder.svg" alt="A three-neuron chain after one iteration: updating the middle neuron first activates all three, while updating the top neuron first leaves it at 0" style="width:340px;"/>

## Priority update

Sometimes one-connection-per-iteration is not what you want, and activity should pass through a whole chain of neurons in one iteration. Priority update does this by updating models one at a time, each gathering its inputs and updating before the next. The numbers in the [figure above](#why-buffering-matters) are in effect priorities: giving the middle neuron a lower number than the top one produces the first result, with all three neurons active.

```kotlin
for model in prioritySortedNetworkModels:
    model.accumulateInputs()
    model.update()
```

To use it, open `File > Edit update sequence...`{: .ui}, remove Buffered update, and add Priority update. Then set each model's *Update priority*, either in the property editor or in the table opened by `View > Show priority table...`{: .ui}. Lower numbers update first. In a three-layer network, for example, give the input neurons priority 0, the hidden neurons 1, and the output neurons 2. In practice this is rarely needed, since subnetworks like feed-forward networks already update this way.

## Update sequence

`File > Edit update sequence...`{: .ui} shows the actions run at each iteration, in order. `Add action`{: .button} offers Buffered update, Priority update, and an action to update any single neuron collection, neuron array, weight matrix, synapse group, or subnetwork. Remove actions with `Remove action(s)`{: .button}, and reorder them by dragging or with the arrow buttons.

[Simulations](../simulations) can add their own actions. `Simulations > Cognitive maps > Agent trails`, for example, adds an action after Buffered update that trains a prediction network.

## Time

Each iteration advances the network's time by its time step, set in the network's properties, opened from the bottom of its `File`{: .ui} menu. The *Time type* setting only changes how time is shown: in iterations when discrete, in milliseconds when continuous. A network that contains a neuron with a continuous-time rule, one that integrates a differential equation, switches to continuous when it runs. For these rules a smaller time step gives more accurate integration. The default time step for new networks is set in [network preferences](ui/networkPreferences).
