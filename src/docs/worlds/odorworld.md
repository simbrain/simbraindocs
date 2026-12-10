---
title: Odor World
parent: Worlds
layout: default
has_children: true
nav_order: 55
---

# Odor World

Odor World is a two-dimensional world where neural networks control simulated creatures, a test bed for embodied agents. It has a [tile map](tilemaps) and a set of entities, such as mice and cheese. Entities have sensors and effectors that can be [coupled](../workspace/couplings) to networks. Select an entity and use the arrow keys or <kbd>w</kbd> <kbd>a</kbd> <kbd>s</kbd> <kbd>d</kbd> to move it.

<img src="/assets/images/odorWorld.gif" alt="A mouse moving around a world toward pieces of cheese" style="width:200px;"/>

# Agents and Objects

Agents, like mice and people, and objects, like cheese, are all entities and are edited the same way: double-click one, or right-click it and choose `Edit entity...`{: .ui}. Entities can be dragged, and can be given a velocity so they drift across the world, wrapping around its edges.

Each sensor and effector is described in [Sensors and Effectors](sensorseffectors). Entities can also be given [NPC behaviors](npcbehaviors), such as pursue, evade, and wander, which move them without a network.

## Entity Parameters

The Main tab of the entity dialog includes general settings for the selected entity.

- **Name**: Label used to identify the entity.
- **Type**: Entity type, which determines the sprite and basic object type used in the world.
- **Scale**: Size relative to the entity type's native size. Affects collisions as well as appearance. See [resizing entities](#resizing-entities).
- **Scale sensors**: Move sensors in or out with the entity's scale, so they keep their place on its body. When unchecked, sensor lengths are in world pixels whatever the entity's size.
- **Heading**: Direction the entity is facing.
- **X** and **Y**: Position in the world.
- **Movement mode**: Continuous moves the entity by speed and heading, with pixel collision. Grid moves it one cell per step with right-angle turns. See [Grid Movement and Mazes](gridmovement).
- **Grid speed**: Pixels per update while moving between cells in grid mode. At or above the cell size a step takes a single update. Shown only in grid mode when the entity has no NPC behavior, since a behavior uses its own max speed.
- **Enable effectors** and **Enable sensors**: Turn the entity's [effectors and sensors](sensorseffectors) on or off.
- **Show sensors / effectors**: Shows or hides the entity's sensor and effector nodes in the world view. 
- **Show trail**: Shows or hides the path the entity has traveled. Useful for studying the paths of Braitenberg vehicles.
- **Draw trail without running workspace**: Continues drawing the trail even when the workspace is not running. This field is enabled when *Show trail* is on.
- **Distance per animation frame**: For animated sprites, how far the entity moves before the animation advances a frame. Lower values animate faster.

## Resizing Entities

Hold Alt (Option on macOS) while an entity is selected to show resize handles at its corners. Drag a handle to scale the entity about its center. Every selected entity is scaled by the same ratio. The scale snaps to native size near 1, and to quarter steps when Shift is held. Double-click a handle to return to native size. To show the handles without holding Alt, check *Always show resize handles* in the global preferences.

## Smell

Every object other than an agent is a smell source. It emits a stimulus vector, a list of numbers that is its characteristic smell, set in the entity dialog along with a [decay function](../utilities/decayFunctions) and noise. Giving objects different stimulus vectors makes them affect a network differently. Cheese might send 10 to the first component of a smell sensor, and fish 10 to the second.

A [smell sensor](sensorseffectors#smell-sensor) sums the stimulus vectors of nearby objects, each scaled down by its decay function according to its distance from the sensor. Below, the left sensor receives larger values than the right because it is closer to both pieces of cheese. Where a sensor sits on the body therefore matters. I hear things to my left more in my left ear than my right, because my left ear is closer to the source of the sound.

<img src="/assets/images/odorWorldVectors.png" alt="Two pieces of cheese with stimulus vectors, both sensed more strongly by the agent's nearer left sensor" style="width:300px;"/>

Couple a sensor to a network as a whole vector, or one component at a time. For example, Smell-Left-1 sends the first component of the left sensor.

### Background on Smell

Smell sources model how objects in nature emit chemicals that disperse from the object and diminish with distance, until they are detected by an animal's olfactory system. Different objects emit different chemicals, so each object broadcasts its own stimulus pattern, much as a fine Brie disperses its odor around itself.

These chemicals bind to receptors in the [olfactory epithelium](https://en.wikipedia.org/wiki/Olfactory_epithelium), a bank of tissue in the nose. If a person's olfactory epithelium has 100 million sensory neurons, then their olfactory input is a 100-million-dimensional vector, one number for the activity of each receptor.

When we encounter several objects, we smell them all, so their stimulus vectors add. As we approach an object, an intensified version of its pattern occurs, and as we move away, a weakened version. The total input to a creature's receptors is thus a function of the objects around it and where they are relative to its receptors.

Although Odor World is built around smell, the same idea applies to other senses. Different objects produce characteristic patterns of activity on the eyes, ears, and skin. So Odor World can be seen as a general framework for modeling the differential impact of objects on an agent's sensors.

# Preferences

## Global Preferences

These apply to all odor worlds. Open them from `File > Preferences > Odor World preferences...`{: .ui} in the Simbrain desktop.

- **Tile map directory**: Default directory for loading tile maps
- **Always show resize handles**: Show [resize handles](#resizing-entities) on selected entities without holding Alt

## World Properties

Set these for one world with `File > Properties...`{: .ui} in its menu. They include map boundaries wrapping, object blocking behavior, camera centering, and the [grid cell size](gridmovement#grid-cells) used by grid movement and mazes.

# Menu Commands

## File Menu

- **Load tile map**: Replace the current tile map with one loaded from a Tiled (.tmx) file
- **Properties**: Set [world properties](#world-properties) (<kbd>Cmd/Ctrl+,</kbd>)

## Edit Menu

- **Select all**: Select all entities (<kbd>Cmd/Ctrl+A</kbd>)
- **Delete selected entities**: Delete the selected entities (<kbd>Backspace</kbd> or <kbd>Delete</kbd>)
- **Edit entity**: Edit the first selected entity (<kbd>Cmd/Ctrl+E</kbd>)
- **Add tile**: Set the tile at the last clicked position on the selected layer
- **Fill layer**: Fill every cell of the selected layer with one tile
- **Choose layer**: Submenu for choosing the layer that tile edits apply to
- **Edit layers**: Add, remove, rename, and reorder tile map layers, and set which are visible and blocking. See [editing layers](tilemaps#editing-layers).
- **Clear tile map**: Replace the tile map with an empty one of a given size in tiles
- **Clear maze**: Remove maze walls, leaving the rest of the tile map as it is
- **Clear all trails**: Erase the trail behind every entity

## Insert Menu

- **Add agent**: Add an entity with default sensors and effectors, a mouse by default (<kbd>Cmd/Ctrl+P</kbd>)
- **Add entity**: Add an entity, cheese by default (<kbd>p</kbd>)
- **Add maze...**: Lay a new [maze](gridmovement#mazes) over the world, resizing the tile map to fit

## View Menu

- **Zoom in** (<kbd>Cmd/Ctrl++</kbd>) and **Zoom out** (<kbd>Cmd/Ctrl+-</kbd>)
- **Reset zoom**: Show entities at their original size in pixels (<kbd>Cmd/Ctrl+0</kbd>)
- **Auto-zoom**: Keep the whole world in view (<kbd>Cmd/Ctrl+Shift+0</kbd>)
- **Show trails**: Show or hide the trail behind every entity (<kbd>t</kbd>)
- **Toolbar**: Show or hide the toolbar

## Context Menus

Right-clicking an empty part of the world shows `Add agent`{: .ui}, `Add entity`{: .ui}, the tile and layer items from the `Edit`{: .ui} menu, and `Properties`{: .ui}.

Right-clicking an entity shows:

- **Edit entity** and **Delete selected entities**
- **Show trail**: Show the trail behind this entity
- **Record locations**: Record the entity's location in a coupled [Data World](dataworld)
- **Show first person view**: Open a window showing what the entity sees
- **Create couplings**: Couple this entity to other components. See [couplings](../workspace/couplings).
