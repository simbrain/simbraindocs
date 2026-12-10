---
title: Workspace Update
layout: default
parent: Workspace
has_children: false
nav_order: 70
---

# Workspace Update

Each time the workspace is iterated, using the [toolbar](toolbars) controls or `workspace.iterate(n)` in [simulations](../simulations) and the [terminal](../utilities/terminal), it runs a list of update actions. By default there is one, Update all components and couplings, which first updates every [coupling](couplings), moving values from producers to consumers, and then updates every [component](components).

This works like [buffered update](../network/updateLogic#buffered-update) in a network. Since all values are moved before any component updates, the result of an iteration does not depend on the order of components and couplings. The cost is a one-iteration delay: a coupling reads its producer at the start of an iteration, so a change in one component reaches the components coupled to it on the next iteration. A plot coupled to a network, for example, shows the network's state from one iteration back.

## Update sequence

To avoid the delay, or to update things in a particular order, open `File > Edit update sequence...`{: .ui}, which shows the actions run at each iteration, in order. `Add`{: .button} offers these actions:

- **Update all components and couplings**: The default action described above
- **Update** *component*: Updates one component. There is one for each component in the workspace
- **Update coupling** (*producer*>*consumer*): Updates one coupling. There is one for each coupling in the workspace

Remove actions with `Remove`{: .button}, and reorder them by dragging or with the arrow buttons. To make a change reach a plot in the same iteration, for example, replace the default action with actions that update the network, then the coupling to the plot, then the plot.

<img src="/assets/images/workspaceUpdate.svg" alt="The default action updates all couplings and then all components, so a plot shows the previous iteration. Updating the network, its coupling, and then the plot shows the current one" style="max-width: 90%;"/>

An action can appear more than once, to update a component twice per iteration. Once the default action is removed, components and couplings added later are not updated until their actions are added.

[Simulations](../simulations) can also add custom actions. The Performance tab in the [bottom dock](propertyTabs) shows how long each action takes.
