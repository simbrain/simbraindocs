---
title: Wand Tool
layout: default
parent: Networks
has_children: true
nav_order: 35
---

# Wand Tool

The wand lets you paint activity directly onto neurons and synapses. Think of it as a virtual electrode for injecting current into a network, or a brush for sculpting patterns of activity. It is a fast way to set up network states, create training patterns, and influence a running simulation.

Press <kbd>d</kbd> or click the wand button in the toolbar to enter wand mode. The cursor becomes a circle in the current action's color and size. Click and drag, and everything within the circle is affected by the action.

<img src="/assets/images/wandStroke.svg" alt="A wand stroke sweeps a circle across a grid of neurons, and the neurons it passes over are activated" style="width:340px;"/>

# Primary and Secondary Actions

The palette holds two chosen actions. Dragging applies the primary action, and dragging with Shift held applies the secondary action. By default the primary action sets neurons to their upper bound and the secondary sets them to zero, so you can paint activation into a bank of neurons and erase it with Shift held. The action is fixed when a stroke starts, so pressing or releasing Shift mid-stroke does not change it. The toolbar button shows both actions, and the cursor shows the one in use.

<img src="/assets/images/wandShiftErase.svg" alt="A primary stroke activates the neurons it passes over, and a secondary stroke with Shift held crosses it and sets the activated neuron it passes over back to zero" style="width:470px;"/>

To swap the primary and secondary actions, press the X key while in wand mode, or use the swap button in the palette.

# Repeated Painting

Each neuron or synapse is affected only once per stroke. To apply the action again, release the mouse and drag again. Think of a brush that won't double-coat a spot until you lift it.

# Wand Actions

The wand uses a palette of actions, each with its own settings. Each type of action has its own page.

## Cycling Through Actions

In wand mode, press <kbd>d</kbd> to cycle the primary action forward through the palette, and <kbd>Shift+D</kbd> to cycle backward.

## Common Properties

All wand actions share these properties:

- **Letter**: Character shown on the toolbar button
- **Color**: Color of the cursor
- **Radius**: Radius of the wand in screen pixels, which sets the cursor size. Larger radii paint broad patterns, smaller ones fine detail

# Managing the Wand Palette

## Opening the Palette

Click the arrow next to the wand button in the toolbar to open the palette.

## Selecting Actions

The palette has two tabs at the top, *Primary* and *Secondary (Shift)*. Select a tab, then click an action in the list to make it the primary or secondary action. The button between the tabs swaps them. A secondary action is optional; with none chosen, Shift does nothing.

When the highlighted action has a natural opposite, such as set to zero for activate, its row offers a `Use for Shift`{: .button} button that makes the opposite the secondary action, adding it to the palette if needed. The secondary action never changes on its own.

## Adding Actions

Click `+` and choose the action type, its parameters, and its letter and color.

## Editing Actions

Double-click an action, or choose `Edit...`{: .ui} from its row's menu. Everything can be changed, including the action type.

## Deleting Actions

Choose `Delete`{: .ui} from the action's row menu. The last action cannot be deleted.

## Importing and Exporting Palettes

`Import...`{: .button} and `Export...`{: .button} load and save palettes as XML files, to share or back them up. `Revert to default`{: .button} restores the default actions.
