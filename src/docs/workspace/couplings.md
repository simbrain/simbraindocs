---
title: Couplings
layout: default
parent: Workspace
has_children: true
nav_order: 20
---

# Couplings

A coupling is a one-way informational link between two objects in a Simbrain simulation. Couplings allow information to flow between components in the Simbrain [workspace](index.html) (e.g. from a network to a bar chart). A coupling consists of a producer and a consumer. Producers and consumers are [attributes](#attributes).

To get a feel for couplings, use the simulations in `Simulations > Feature demos > Couplings`.

## Creating Couplings

The quickest way to make a coupling is from a context menu. Right-click a neuron, neuron array, or neuron collection and use its plot submenu, such as `Plot activations`{: .ui}, to create a plot that is already coupled to it. Many context menus also have a Create coupling submenu that lists the attributes the object can be coupled to.

For more control, use the [coupling manager](#coupling-manager), which can couple any compatible attributes, create many couplings at once, and add [transforms](transforms). Couplings can also be made programmatically in [simulations](../simulations).

# How Couplings Work

A coupling passes values from a producer attribute to a consumer attribute, applying any [transforms](transforms) on the way. The two must be of the same type unless transforms convert between them.

<img src="/assets/images/couplingDiagram.svg" alt="A producer sends values through optional transforms to a consumer" style="max-width: 70%;">

## Attributes

An attribute is any property of a component that can send or receive values. Examples include neuron activations, synapse weight strengths, bar chart bar values, agent sensor readings in virtual worlds, and time series data points. Each attribute has one of the [coupling types](#coupling-types).

### Add Inputs and Set Activation

When coupling to a neuron or neuron array, choose the consumer based on whether the target is clamped.

- **Add activation** (on a neuron) or **Add inputs** (on a neuron array or collection): Adds the incoming value to the target's input, where it is combined with inputs from other couplings and network connections. Use this for unclamped targets, which update normally using their update rules.
- **Activation** (on a neuron) or **Activations** (on a neuron array or collection): Directly sets the target's activation. An unclamped target overwrites that activation when it next updates, so use this for clamped targets whose activation a coupling is expected to provide. On a neuron it is hidden by default; see [attribute visibility](#attribute-visibility).

## Attribute Visibility

Components can have hundreds of potential attributes (consider every property of every neuron and synapse in a network), so only a subset is shown in the coupling manager and context menus by default.

To change which attributes are shown, press `Set visibility`{: .button} under the producer or consumer list in the coupling manager.

# Coupling Types

Simbrain has four types of attributes, each shown in its own color in the coupling manager:

- Number (a single value), shown in black
- Array (a list of numbers), shown in green
- Matrix (a table of numbers, as used by neuron arrays), shown in orange
- Text (a string), shown in blue

A producer and consumer of different types can be coupled only through [transforms](transforms) that convert one type to the other. Scripts and code can couple other data types.

A number coupling might send the activation of a "turn right" neuron to the turn right effector of a mouse in [Odor World](../worlds/odorworld), so the mouse turns more as the neuron becomes more active. An array coupling might send the activations of a neuron collection to a histogram, or to a [Data World](../worlds/dataworld), where each iteration sets the current row, logging the activations.

# Coupling Manager

The coupling manager shows every coupling in the workspace and can create, edit, and delete them. To open it, use `View > Open coupling manager...`{: .ui} or the coupling manager button on the [toolbar](toolbars.html).

The manager has three columns. Producers are on the left and consumers on the right. The dropdown at the top of each column selects a workspace component, and the list below it shows that component's visible attributes. The middle column lists all couplings in the workspace, color coded by [type](#coupling-types), with any transforms shown between producer and consumer. The same list is available in the coupling tab of the [property tabs](propertyTabs.html). To select several items in a column, hold Shift or Cmd/Ctrl while clicking.

The manager has these controls:

- **Add coupling(s)**: Couple the selected producers to the selected consumers, using the method chosen in the dropdown beside it. One to one couples the first selected producer to the first selected consumer, the second to the second, and so on, stopping when either list runs out. One to many couples every selected producer to every selected consumer. The attributes must have the same type.
- **Add with transforms...**: Create one coupling between one selected producer and one selected consumer, opening the [transform](transforms) editor first. Use this when the two types differ.
- **Edit transforms...**: Edit the transforms of the selected coupling. Double-clicking a coupling in the list does the same.
- **Delete couplings**: Delete the selected couplings.
- **Set visibility**: Choose which attributes of the selected component appear in the producer or consumer list. See [attribute visibility](#attribute-visibility).
