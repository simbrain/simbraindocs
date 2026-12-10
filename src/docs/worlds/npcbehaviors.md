---
title: NPC Behaviors
layout: default
parent: Odor World
grand_parent: Worlds
has_children: false
nav_order: 20
---

# NPC Behaviors

NPC behaviors move [Odor World](odorworld) entities by fixed rules, with no network. They are useful for moving targets, threats, background agents, and comparison policies, alongside entities controlled by networks. Set one in an entity's *Behavior* tab. They are classic AI [steering behaviors](https://www.red3d.com/cwr/steer/gdc99/), and Pursue and Evade relate to the [pursuit-evasion](https://en.wikipedia.org/wiki/Pursuit%E2%80%93evasion) problem.

## Common Entity Settings

- **Behavior**: None, Pursue, Evade, or Wander. With None the entity is moved by hand or by its effectors.
- **Show steering debug**: Draw the candidate headings and obstacle checks around the entity, to see why it chose a direction and to tune parameters such as vision range, feeler length, and num rays.

## Pursue

Pursue steers toward the nearest visible entities of a selected target type. It can predict where targets will be in the near future and can avoid walls or non-target entities while chasing.

- **Target type**: Entity type to chase.
- **Max speed**: Maximum forward movement speed.
- **Vision range**: Maximum distance at which targets are detected.
- **Lead ticks**: Number of ticks ahead to predict the target's position.
- **Max turn**: Maximum heading change per tick.
- **Obstacle feeler length**: Distance ahead to probe for walls and other entities.
- **Obstacle avoidance weight**: Strength of obstacle avoidance relative to target attraction.
- **Num rays**: Number of candidate headings sampled each tick. More rays can find narrower paths but cost more to compute.

## Evade

Evade steers away from visible entities of a selected threat type while avoiding obstacles. It stops when no matching threat is within vision range.

- **Threat type**: Entity type to flee from.
- **Max speed**: Maximum forward movement speed.
- **Vision range**: Maximum distance at which threats are detected.
- **Lead ticks**: Number of ticks ahead to predict each threat's position.
- **Max turn**: Maximum heading change per tick.
- **Obstacle feeler length**: Distance ahead to probe for walls and other entities.
- **Obstacle avoidance weight**: Strength of obstacle avoidance.
- **Threat weight**: Strength of threat avoidance relative to obstacle avoidance.
- **Num rays**: Number of candidate headings sampled each tick.

## Wander

Wander produces coherent random motion. The entity maintains a desired heading that drifts over time, steers toward that heading, and avoids obstacles.

- **Max speed**: Maximum forward movement speed.
- **Max turn**: Maximum heading change per tick.
- **Obstacle feeler length**: Distance ahead to probe for walls and other entities.
- **Obstacle avoidance weight**: Strength of obstacle avoidance.
- **Heading drift**: Maximum random change of the desired heading per tick.
- **Num rays**: Number of candidate headings sampled each tick.
- **Grid turn chance**: In grid movement mode, the chance per cell of turning into another open direction instead of continuing straight. See [grid movement](gridmovement#npc-behaviors-in-grid-mode).

An entity that gets stuck temporarily samples more directions to escape.
