---
title: Sensors and Effectors
layout: default
parent: Odor World
grand_parent: Worlds
has_children: false
nav_order: 30
---

# Sensors and Effectors

Sensors and effectors connect an Odor World entity to networks. Sensors detect smells, objects, collisions, tiles, location, temperature, and other agents' speech, and are usually [coupled](../workspace/couplings) to input neurons. Effectors move the agent and make it speak, and are usually coupled from output neurons.

To add, edit, or delete them, double-click an entity and open its *Sensors* or *Effectors* tab. `Add`{: .button} asks for a type and its parameters. To edit one, double-click its row or right-click it and choose `Edit`{: .ui}. `Delete`{: .button} removes the selected rows.

# Sensors

Most sensors sit at a point on the agent's body, set by these parameters:

- **Label:** Name shown in coupling menus. Should say what the sensor does.
- **Sensor angle:** Angle of the sensor from the agent's heading. 0 is straight ahead, positive angles are to the left, and negative angles to the right.
- **Sensor length:** Distance of the sensor from the agent's center. At 0 the sensor angle has no effect.
- **Max value:** Value when the sensor is right on top of what it detects
- **Show label:** Show the label on the sensor

## Smell Sensor

Detects the smells of nearby objects as a vector. See [smell](odorworld#smell) for how smells are combined and coupled. By default agents have three smell sensors: a left whisker, a central sensor, and a right whisker, at the sensor angle θ shown below.

![An agent's left and right whiskers moving outward as the sensor angle changes](/assets/images/agentSensors.gif)

- **Dispersion tab:** How the smell fades with distance. See [decay functions](../utilities/decayFunctions).

## Hearing Sensor

Responds to one utterance from another agent's [speech effector](#speech-effector). When it hears it, a thought bubble shows the utterance and the sensor sends a value through its couplings.

- **Utterance:** The phrase it responds to
- **Output amount:** Value sent while it hears the utterance
- **Linger time:** Number of iterations an utterance stays heard, giving the network time to respond
- **Characters per row:** Width of the thought bubble

## Grid Sensor

Divides a region of the world into a grid and outputs a vector with one element active, for the cell the agent is in. A neuron coupled to it acts like a [place cell](https://en.wikipedia.org/wiki/Place_cell). Couple it to a neuron array of the same shape, such as 5×5 for a 5×5 grid.

- **Activation amount:** Value of the active element
- **Start X** and **Start Y:** Top-left corner of the grid
- **Num columns** and **Num rows**
- **Cell width** and **Cell height:** Size of each cell in pixels
- **Grid visibility:** Show the grid in the world
- **Highlighter visibility:** Highlight the agent's cell

## Object Sensor

A simpler alternative to the [smell sensor](#smell-sensor) that responds to one type of object, set by the type in the [entity dialog](odorworld#entity-parameters). Shown as a white dot.

- **Object type:** Type of object it responds to, such as Swiss or Fish
- **Decay function:** How the response fades with distance. See [decay functions](../utilities/decayFunctions).

## Bump Sensor

Responds when the agent touches a collidable object, such as a tree or a wall. Shown as a white dot.

## Tile Sensor

Responds to nearby tiles of one type in the [tile map](tilemaps), such as water or grass.

- **Tile type:** Type of tile it responds to
- **Decay function:** How the response fades with distance from matching tiles, set in the dispersion tab

## Temperature Sensor

Reports the temperature at the sensor, from a temperature gradient that runs from the left edge of the world to the right.

- **Thermal gradient:** The gradient's *Center temperature*, at the middle of the world, its *Span* from edge to edge, its *Direction* (1 for warm on the right, −1 for warm on the left), and an *Offset* that warms or cools the whole world

## 3D View Sensor

Renders a first-person view from the agent. See [3D World](3dworld).

# Effectors

## Speech Effector

Makes the agent say an utterance, shown in a speech bubble, when its input exceeds a threshold. [Hearing sensors](#hearing-sensor) for the same utterance on other agents within range hear it. Useful for simple signaling between agents.

- **Utterance:** What the agent says
- **Threshold:** Input above which the agent speaks
- **Characters per row:** Width of the speech bubble
- **Dispersion tab:** How far away the utterance can be heard, in pixels. Only the dispersion of the [decay function](../utilities/decayFunctions) is used.

## Straight Movement Effector

Moves the agent forward while its input is active, unless something blocks it.

- **Base movement amount:** Distance in pixels the agent moves. Negative values move it backward.

## Turning Effector

Turns the agent while its input is active.

- **Turning direction and weight:** Positive values turn left and negative values turn right. Values other than 1 or −1 scale the turn.
- **Turning amount:** Size of the turn in radians
