---
title: Tile Maps
layout: default
parent: Odor World
grand_parent: Worlds
has_children: false
nav_order: 40
---

# Tile Maps

Each world is associated with a tilemap, a grid of tiles created using the [Tiled](https://www.mapeditor.org/) map editor. Often this map is simply empty and so nothing is visible. To see a map use `File > Load tile map...` and choose one. This will give you a sense of how maps work. 

The concept of a tile map comes from [tile-based video games](https://en.wikipedia.org/wiki/Tile-based_video_game). Tiles are arranged into layers and can be associated with properties like blocking agents or not. Tiles can also be associated with tile sensors, e.g. water tiles can be sensed by a tile sensor. Each tile is associated with one member of a "tile set" (Simbrain currently just has one that it uses from a dungeon game), and the tiles can also be associated with types like `water` so that tile sensors can sense them.

## Editing Tiles

To set the tile anywhere in the world just double click. This shows the tile set
available. The one that is surrounded has black around it. You can
double click again to set that tile.

![Tile Set](/assets/images/tileSelector.png)

## Editing Layers

The tile map is also organized into layers. To edit the layers use the
`Edit > Edit layers` dialog. This allows you to specify some layers as
blocking, which means agents won't be able to pass through nonempty
tiles in that layer. This is the Yulin's World tile map. If you open
Yulin's work and open this dialog and click on the visible checkboxes
the way it works should be intuitive,

![Tile Layer Editor](/assets/images/tileLayerEditor.png)

## Building custom tilemaps and tilesets

This can be done using [Tiled](https://www.mapeditor.org/). To start you can open one of the `.tmx` files included with simbrain and use it as a base. Then you can import that.

Note: when you edit the tilemap in Simbrain these updates can be saved. However you cannot export these changes and then edit in Tiled. That is, workflows from Tiled to Simbrain are possible (keep editing in Tiled and importing to Simbrain), but once you start editing in Simbrain it has to stay in Simbrain.
