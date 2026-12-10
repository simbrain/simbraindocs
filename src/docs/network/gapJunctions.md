---
title: Gap Junctions
layout: default
parent: Networks
has_children: false
nav_order: 75
---

# Gap Junctions

A [gap junction](https://en.wikipedia.org/wiki/Gap_junction) is an electrical connection between two neurons. Unlike a [synapse](synapses/), it has no source or target. Current flows in whichever direction the voltage difference drives it, so each neuron pulls the other's membrane potential toward its own.

<img src="/assets/images/gapJunction.svg" alt="Two neurons joined by a line with no arrowheads, broken by a pair of bars marking the conductance g" style="width:320px;"/>

To get a feel for this, use the simulations in `Simulations > Neuroscience > Gap junctions`.

At each update, a junction with conductance $$g$$ adds a current to each neuron's input:

$$
I_1 = g\,(V_2 - V_1), \qquad I_2 = g\,(V_1 - V_2)
$$

where $$V_1$$ and $$V_2$$ are the two neurons' membrane potentials. The currents are equal and opposite.

The junction does not detect spikes. It passes current all the time, in proportion to the voltage difference, so small fluctuations pass as well as spikes. A spike is just a large, brief difference. The receiving neuron's membrane smooths it, so it arrives as a small bump called a spikelet, unless it pushes the neuron past its own threshold.

In Simbrain a gap junction is always open, with a fixed conductance. Real gap junctions are channels that can close. Calcium, pH, and phosphorylation regulate them over seconds or longer, and some types close when the voltage difference across them is large and sustained. Some junctions also rectify, passing current more easily in one direction. Over the short times most simulations cover, a fixed, symmetric conductance is the usual model.

## Creating Gap Junctions

Select exactly two neurons and use `Connect > Connect selected neurons with gap junction`{: .ui}. The command is disabled unless both neurons use an update rule that exposes a membrane potential, such as [Sigmoidal (continuous)](neurons/sigmoidal), and the two neurons are not already joined by a gap junction. Hover over the menu item to see why it is disabled.

## Display

A gap junction is drawn as a line between its neurons with no arrowheads, broken at its midpoint by a pair of bars. The bars grow as the conductance approaches the junction's upper bound. When a synapse also connects the same two neurons, the junction bows into a slight curve so both stay visible. The line is dashed when the junction is inert because one of its neurons no longer exposes a membrane potential. When zoomed in, the conductance is shown below the bars.

Double-click a junction or right-click it and select `Edit...`{: .ui} to change its properties. The up and down arrow keys change the conductance of selected junctions.

## Parameters

- **Conductance**: The conductance $$g$$ shared by both directions of the junction.
- **Enabled**: When unchecked, the junction passes no current.
- **Upper bound**: Reference maximum used to scale the bars. The conductance is not limited to it.
- **Increment**: Amount the conductance changes when nudged with the arrow keys.
