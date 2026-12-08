---
title: Odor World
parent: Worlds
layout: default
has_children: true
nav_order: 55
---

# Odor World

The Odor World component is used to simulate a creature in a two-dimensional world. It provides a way to study the embodiment of a neural network in a physical environment, a kind of platform or test-bed for modeling embodied agents controlled by neural networks.

The Simbrain odor world consists of a [tile map](tilemaps), and one or more entities (agents and objects). The entities can be equipped with sensors and effectors and thus coupled to neural networks and other workspace components. To move an entity select and use the arrow keys or <kbd>w</kbd> <kbd>a</kbd> <kbd>s</kbd> <kbd>d</kbd> on your keyboard to move the selected entity around the map.

<img src="/assets/images/odorWorld.gif" style="width:200px;"/>

# Agents and Objects

Objects that appears in the Odor World window are odor world entities with properties that can be set in the entity dialog (which appears when you double click on the object, or right click on it and select `Edit entity...`). That dialog gives a sense of what is possible with Odor World objects. Objects can be dragged around. They have velocity properties which can also be set so that they can be made to translate (move along straight line paths) at every iteration. Since the world wraps around by default, these objects will continually move through the world. 

Odor world entities can be coupled to other Simbrain components, in particular neural networks. Some are more like agents (like mice, people, etc.), some are more like objects, but they can all be edited in the same way.

To get started understanding how agent sensors and effectors work see the [couplings](../workspace/couplings) page. Each sensor and effector type is described in [Sensors and Effectors](sensorseffectors).

Entities can also be assigned [NPC behaviors](npcbehaviors) such as pursue, evade, and wander. These behaviors drive movement directly each workspace tick, which is useful for scripted agents, background characters, and comparison agents in embodied simulations.

## Entity Parameters

The Main tab of the entity dialog includes general settings for the selected entity.

- **Name**: Label used to identify the entity.
- **Type**: Entity type, which determines the sprite and basic object type used in the world.
- **Scale**: Size relative to the entity type's native size. Affects collisions as well as appearance. See [resizing entities](#resizing-entities).
- **Scale sensors**: Move sensors in or out with the entity's scale, so they keep their place on its body. When unchecked, sensor lengths are in world pixels whatever the entity's size.
- **Heading**: Direction the entity is facing.
- **X**: Horizontal position in the world.
- **Y**: Vertical position in the world.
- **Movement mode**: Continuous moves the entity by speed and heading, with pixel collision. Grid moves it one cell per step with right-angle turns. See [Grid Movement and Mazes](gridmovement).
- **Grid speed**: Pixels per update while moving between cells in grid mode. At or above the cell size a step takes a single update. Shown only in grid mode when the entity has no NPC behavior, since a behavior uses its own max speed.
- **Enable effectors**: Enables or disables the entity's effectors. See [Sensors and Effectors](sensorseffectors).
- **Enable sensors**: Enables or disables the entity's sensors. See [Sensors and Effectors](sensorseffectors).
- **Show sensors / effectors**: Shows or hides the entity's sensor and effector nodes in the world view. 
- **Show trail**: Shows or hides the path the entity has traveled. Especially useful for braitenberg simulations to study meandering paths.
- **Draw trail without running workspace**: Continues drawing the trail even when the workspace is not running. This field is enabled when *Show trail* is on.
- **Distance per animation frame**: (This field is only shown for entity types that use animated sprites). Controls how far an animated sprite must move before advancing to the next animation frame. Lower values make the animation cycle more quickly as the entity moves, while higher values make the animation cycle more slowly. How this looks also depends on system performance and workspace update speed. On a fast system, an entity can move and animate quickly enough that frame changes are harder to see.

## Resizing Entities

Hold Alt (Option on macOS) while an entity is selected to show resize handles at its corners. Drag a handle to scale the entity about its center. Every selected entity is scaled by the same ratio. The scale snaps to native size near 1, and to quarter steps when Shift is held. Double-click a handle to return to native size. To show the handles without holding Alt, check *Always show resize handles* in the global preferences.

## Smell Sources and Stimulus Vectors

All non-agent entities in Simbrain are smell sources. Agents are not smell sources by default.

Smell sources "emit" a smell that can be sensed by smell sensors on other agents. Smell sources are basically vectors of values or "stimulus vectors" that are used to set the values on an agent's sensors. The impact of a stimulus vector on a smell sensor is scaled by a decay function associated with that particular object. Thus an object's stimulus vector is like the profile of activation it will produce on a sensor when the sensor is right on top of the object. The stimulus vector, its decay function, and other features (like random noise) are all set in the Entity Dialog.

By associating different objects with different stimulus vectors, you can make them have a differential impact on the sensory neurons of a network. For example, you can make it the case that every swiss cheese will provide an input value of 10 to the first component of smell sensor, while fish will send inputs of 10 to second component of a smell sensor

## Sensor Vectors

A smell sensor is associated with a "sensor vector", that is the result of scaling all the stimulus vectors in its vicinity based their distance from that sensor (using decay functions), and then adding these scaled stimulus vectors together. The process is illustrated below, where two objects with two stimulus vectors are sensed by the agent's left smell sensor.

<img src="/assets/images/odorWorldVectors.png" style="width:300px;"/>

In the example shown, we can suppose that the first stimulus vector decays from (1,.1,.8) to (.1,.01,.08) when it reaches the sensor, and the second decays from (1,0,.9) to (.1,0,.09). These decayed stimulus vectors are added so that the value of the sensor vector will be (.2,.01,.17). Note that the left sensor will receive larger values because it is closer to the two cheese objects.

Note that the sensor vector depends crucially on the location of the sensory apparatus on a creature. I hear things to my left more in my left ear than my right, because my left ear is closer to the source of the sound. The location of a receptor can be set in Simbrain in the sensor tab of the dialog that opens when you double click on an agent. See [smell sensor](sensorseffectors#smell-sensor) to configure sensor angle and length.

## Coupling to Smell Sensors

Smell sensors are producers in couplings. The current value of a sensor vector (either the whole vector, or one component) are sent to neurons and neuron collections (or other components) in Simbrain. Smell sensors can produce scalar and vector values. Vector values are just the sensor vector that occurs after summing and scaling as described above. Scalar values are particular components of these sensory vectors. Thus "Smell-Left-1" is the name of a scalar producer that will send the value of first component of the left sensor of an agent, and "Smell-Left-2" is the name of a scalar producer that will send the value of third component of that sensor.

## Background on Smell

Smell sources model the process in nature whereby chemicals are emitted from objects, which disperse from the center of the object and for the most part diminish with distance, and then are detected by the olfactory system of an animal. Different objects emit different chemicals. Thus, objects act as a broadcasting center for a unique stimulus patterns, much like how a fine Brie cheese disperses its odor around itself.

Objects in the world emit chemicals that bind to receptors inside a wet bank of tissue in the nose called the olfactory epithelium. Different objects produce chemicals that have a characteristic impact on the nose. If a person's [olfactory epithelium](https://en.wikipedia.org/wiki/Olfactory_epithelium) has 100-million sensory neurons, then olfactory inputs for that person consist of 100-million dimensional vectors, lists of 100-million numbers, corresponding to the activity of each receptor in the nose, in response to a given stimulus.

If we encounter more than one object, we smell them all. Thus multiple stimulus vectors are added together. Depending on where an object is relative to a creature's sensors, the impact will be different. As we come closer to those objects, more of those chemicals are released and an intensified version of the same pattern will occur. Conversely, as we move away, a weakened version of the pattern occurs. Thus the total pattern of inputs to a creature's olfactory receptors is a function of the objects in its environment together with their locations relative to the creature's receptors.

Although Odor Worlds are built around olfaction, nothing prevents us from interpreting these functions as providing a general way of producing input vectors. After all, something similar occurs with other sensory modalities. Different objects will produce characteristic patterns of activity--input vectors--on the eyes, ears, and skin. Thus OdorWorld can be seen as a general framework for modeling the differential impact of objects on an agent's sensory apparatus.

# Preferences

Odor World has both global preferences and per-world properties.

## Global Preferences

Global preferences apply to all odor worlds in the workspace. Access them via `File > Preferences > Odor World preferences...` in the main Simbrain menu.

- **Tile map directory**: Default directory for loading tile maps
- **Always show resize handles**: Show [resize handles](#resizing-entities) on selected entities without holding Alt

## World Properties

Each odor world also has local properties that can be set via `File > Properties...` in the odor world menu. These include settings for map boundaries wrapping, object blocking behavior, camera centering, and the [grid cell size](gridmovement#grid-cells) used by grid movement and mazes.

# Menu Commands

## File Menu

- **Import from xml**: Import an odor world from a file
- **Export to xml**: Export this odor world to a file
- **Rename**: Rename this world
- **Load tile map**: Replace the current tile map with one loaded from a Tiled (.tmx) file
- **Properties**: Set [world properties](#world-properties) for this odor world (<kbd>Cmd/Ctrl+,</kbd>)
- **Close**: Close this odor world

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

Right-clicking an empty part of the world shows `Add agent`, `Add entity`, the tile and layer items from the `Edit` menu, and `Properties`.

Right-clicking an entity shows:

- **Edit entity** and **Delete selected entities**
- **Show trail**: Show the trail behind this entity
- **Record locations**: Record the entity's location in a coupled [Data World](dataworld)
- **Show first person view**: Open a window showing what the entity sees
- **Create couplings**: Couple this entity to other components. See [couplings](../workspace/couplings).
