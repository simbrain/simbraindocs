---
title: Connection Strategies
layout: default
parent: Networks
has_children: true
nav_order: 90
---

# Connection Strategies

A connection strategy creates a pattern of connections from source neurons to target neurons, such as all to all, sparse, or distance-based. It works in two stages: the strategy decides which neurons to connect, and a [weight initializer](#weight-initializers) sets the new weights' strengths. So topology and weights can be controlled separately. Every strategy also sets an [excitatory/inhibitory ratio](#excitatoryinhibitory-ratio).

<img src="/assets/images/connectionStages.svg" alt="A strategy first picks which source and target neurons to connect, then a weight initializer sets each new synapse's strength, shown by disc size" style="width:380px;"/>

Strategies are used in three places:

- The [1-3 trick](../buildingBasics#quick-connect-1-2-and-1-3-tricks), which uses the strategy set in [network preferences](../ui/networkPreferences)
- `Connect > Connect neurons`{: .ui} in the right-click menu, which offers each strategy
- [Synapse groups](../synapsegroups), which each have a strategy

New synapses stay selected, so you can edit them right away with <kbd>Cmd/Ctrl+E</kbd>, randomize them with <kbd>r</kbd>, or open the [synapse adjustment dialog](../synapses/synapseAdjustment) with <kbd>Cmd/Ctrl+R</kbd>.

## Weight Initializers

### Constant

- **Excitatory strength** and **Inhibitory strength**: Strengths of all excitatory and all inhibitory synapses

### Random

- **Randomize excitatory** and **Randomize inhibitory**: Draw strengths from a randomizer. Otherwise use a fixed strength
- **Excitatory randomizer** and **Inhibitory randomizer**: The [randomizers](../../utilities/randomizers) used

To keep their signs, excitatory weights are set to the absolute value of each sample $$x$$, $$\lvert x \rvert$$, and inhibitory weights to $$-\lvert x \rvert$$. So the weights are not distributed as configured. A normal distribution around 0, for example, becomes a half-normal distribution. Use distributions with positive values, such as log-normal, or adjust the parameters to allow for this.

### Distance-Based

Stronger weights between closer neurons, for spatially organized networks. Each weight is $$\text{base strength} \times \text{decay}(\text{distance})$$.

- **Decay function**: The [decay function](../../utilities/decayFunctions) applied to distance
- **Base strength**: Strength at the decay function's peak

## Excitatory/Inhibitory Ratio

Every strategy respects the [polarity](../neurons/#polarity) of source neurons. Synapses from excitatory neurons are always positive and from inhibitory neurons always negative. Only synapses from neurons without polarity, which is most neurons, follow the excitatory/inhibitory ratio, which sets the percentage of them that are positive.

When some source neurons have polarity, the ratio is reached using only the others. With 5 excitatory, 5 inhibitory, and 10 non-polar source neurons and a ratio of 60% excitatory, the polar neurons give 5 positive and 5 negative connections, and the non-polar ones are split 7 positive and 3 negative, for 12 out of 20, or 60%.

## Existing Connections

Applied to free neurons, a strategy adds connections without removing existing ones, even duplicates. Delete connections first to replace them. Applied to a synapse group, it first deletes all the group's synapses.

[Sparse](sparse) is the exception. It adjusts existing connections, adding or removing them to reach its density, in free neurons and synapse groups alike.
