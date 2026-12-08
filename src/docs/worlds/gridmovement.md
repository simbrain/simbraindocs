---
title: Grid Movement and Mazes
layout: default
parent: Odor World
grand_parent: Worlds
has_children: false
nav_order: 10
---

# Grid Movement and Mazes

Odor world entities move in one of two modes, set by *Movement mode* in the [entity dialog](odorworld#entity-parameters). In continuous mode an entity moves by speed and heading, with pixel-level collision. In grid mode the world is divided into square cells and the entity travels one cell at a time, turning in right angles and coming to rest at cell centers. Grid mode suits tasks where an agent's positions and actions should be discrete, such as mazes and grid-world reinforcement learning. A maze adds walls between cells.

To get a feel for this, use `Simulations > Reinforcement learning > Actor critic`, which moves a mouse in grid mode and can generate a maze for it to learn.

## Grid Cells

The cell size is the world property **Grid cell size (tiles)**, set in `File > Properties...` and also by the [Add maze](#mazes) dialog. Cells should be at least as large as the entities that move through them. Changing the cell size removes any maze, since its walls were laid out for the old size.

Switching an entity to grid mode moves it to the center of its cell and turns it to face the nearest of the four cardinal directions.

## Moving in Grid Mode

A new step can only begin at a cell center. Between cells the entity moves at its *Grid speed* in pixels per update, and at or above the cell size a step takes a single update. An entity with an [NPC behavior](npcbehaviors) uses the behavior's max speed instead.

The arrow keys and <kbd>w</kbd> <kbd>a</kbd> <kbd>s</kbd> <kbd>d</kbd> move a selected grid-mode entity in fixed directions, up for north and left for west, one cell after another for as long as the key is held.

Effectors work differently in grid mode. For a [straight movement effector](sensorseffectors#straight-movement-effector) only the sign of the movement matters: positive steps forward one cell and negative steps back. [Turning effectors](sensorseffectors#turning-effector) build up turning until it reaches 45 degrees in one direction, then the entity makes a quarter turn, so a stronger turning signal turns the entity more often.

A step is refused when a maze wall lies across it, when it would leave the map, when the next cell holds a blocking tile, or when another entity is there and objects block movement. Grid steps wrap around the map edge when *Map boundary wraps around* is on and there is no maze.

## NPC Behaviors in Grid Mode

[NPC behaviors](npcbehaviors) switch to cell-based rules in grid mode. Pursue finds the nearest target it can reach through open cells and takes one step along the shortest path to it each update, so it solves mazes. When the target sits in the next cell and objects block movement, the pursuer stops and turns to face it, and when no target can be reached it stays put.

Evade steps to the neighboring cell that is furthest from the nearest threat by path length, or stays put when no neighbor is better, so it enters a dead end only when that really is the furthest place to be. Wander walks corridors. It keeps going straight, turns into another open direction with probability *Grid turn chance* when one exists, and turns back only at a dead end.

In continuous mode the behaviors instead treat walls as obstacles to steer around rather than planning a path.

## Mazes

Use `Insert > Add maze...` to lay a randomly generated maze over the world, and `Edit > Clear maze` to remove it. The maze is a perfect maze, made by [recursive backtracking](https://en.wikipedia.org/wiki/Maze_generation_algorithm#Randomized_depth-first_search), so there is exactly one path between any two cells and no loops. Walls have no thickness and sit on the boundaries between cells, so they never occupy tiles and the [tile map](tilemaps) underneath is left as it is. The outer border is always walled.

The Add maze dialog has these settings, which start from the world's current grid:

- **Columns**: Number of maze cells across
- **Rows**: Number of maze cells down
- **Cell size (tiles)**: Side length of one cell in tiles
- **Use seed**: Generate the same maze every time from the seed
- **Seed**: Random seed for the maze layout. Enabled when *Use seed* is on.

When the tile map does not already hold the chosen number of cells, it is resized to fit.

Maze walls block entities in both movement modes. In grid mode they refuse steps across them, and in continuous mode they collide like any other obstacle.

### Mazes in the 3D View

The [3D view sensor](3dworld) renders maze walls, along with the world boundary when the world does not wrap. Three of its settings control how walls look:

- **Wall height**: Height of walls relative to camera height
- **Textured walls**: Draw a brick pattern with a seam at every cell boundary, so distance along a wall is visible
- **Wall color**: Base color of walls. Walls facing north or south get a darker shade.
