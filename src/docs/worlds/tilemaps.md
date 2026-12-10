---
title: Tile Maps
layout: default
parent: Odor World
grand_parent: Worlds
has_children: false
nav_order: 40
---

# Tile Maps

Each Odor World has a tile map, a grid of tiles like those in [tile-based video games](https://en.wikipedia.org/wiki/Tile-based_video_game), made with the [Tiled](https://www.mapeditor.org/) map editor. The map is often empty. To try one, use `File > Load tile map...`{: .ui}.

Tiles come from a tile set (Simbrain has one, from a dungeon game) and are arranged in layers. A tile can have a type, such as `water`, that [tile sensors](sensorseffectors) detect, and a layer can block agents.

## Editing Tiles

Double-click anywhere in the world to show the tile set, with the current tile outlined in black. Double-click a tile to place it.

![Tile set chooser, with the current tile outlined](/assets/images/tileSelector.png)

## Editing Layers

`Edit > Edit layers`{: .ui} shows the map's layers. Agents cannot pass through nonempty tiles in a blocking layer. This is the tile map of Yulin's World:

![Layer editor with visible and blocking checkboxes for each layer](/assets/images/tileLayerEditor.png)

## Custom Tile Maps

Make tile maps and tile sets in [Tiled](https://www.mapeditor.org/), starting from one of the `.tmx` files included with Simbrain, and load them with `File > Load tile map...`{: .ui}. Edits made in Simbrain are saved with the workspace but cannot be exported back to Tiled, so once you edit a map in Simbrain, keep editing it there.
