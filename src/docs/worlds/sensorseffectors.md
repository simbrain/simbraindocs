---
title: Sensors and Effectors
layout: default
parent: Odor World
grand_parent: Worlds
has_children: false
nav_order: 30
---

# Sensors and Effectors

Odor world entities can be equipped with one or more sensors and effectors and in this way coupled to neural networks to produce simulations of agents in environments. 

An agent in Odor World uses sensors to react to the environment, detect objects, where it is, what tile is it on, or another agent's speech. They are coupled to input neurons in a neural network, which activate when the relevant stimulus occurs. Effectors make the agent move and speak. Effectors are coupled with output neurons in neural networks. When neurons activate an agent's effectors, it performs the action associated with the effector, either moving, turning, or making an utterance. 

Sensors and effectors do not come built-in to agents by default, but can be added using by
opening the `Add sensor` and `Add effector` windows.

Double click on the agent to display the entity dialog and select the sensors or effectors tab.

<!-- Show dialog here? -->

To delete a sensor, select all the sensors to be deleted in the list and click on the `Delete` button at the bottom of the panel. To add a sensor, click on the `Add` button at the bottom of the panel. Then, select the sensor type and input the appropriate parameters.

To display an agent's sensors or effectors, double click on the agent in Odor World and select the effectors tab. The effector panel lists all of an agent's effectors along with its effector type and label.

To edit a sensor effector, right click on any part of the row and select `Edit effector...`

To add an effectoror sensor, click on the "Add" button at the bottom of the panel. Then select the effector type and input the appropriate parameters.

To delete an effector or sensor, select the effectors to be deleted in the list
and click on the "Delete" button at the bottom of the panel.
# Sensors

<!-- -   Explain how to set dispersion on object sensors. It's kind of
    hidden.
-   The dispersion tab of the entities is also confusing.
-   Smell is only vector now.
-   Scalar function is taken on by object sensor. The case of scalar
    smells was really used to capture object detection, which we now
    handle with a new function: object detectors.
 -->

Here are some generic properties of multiple sensor types

- **Label:** Shows up in coupling menu and can be used to identify the sensor. Should indicate what the sensor does.

- **Sensor angle:** Determines the angle from the agent's center of perspective at which the sensor will be placed. An angle of 0 places a sensor directly in front of the agent, a positive angle places a sensor to the left of the agent, and a negative angle places a sensor to the right of the agent.

- **Sensor length:** Determines the distance from the agent's center to which the sensor will be added. A sensor length of 0 places a sensor at the very center of the agent, which makes the sensor angle irrelevant.


## Smell Sensor

Objects in Odor World can emit smells that smell sensors can detect. See [smell sources and stimulus vectors](odorworld#smell-sources-and-stimulus-vectors) for more details on how smell vectors and sensor vectors work, and how they can be used in couplings.

By default agents have three smell sensors: a left whisker, a central sensor, and a right whisker. The left and right whiskers shoot off symmetrically from the center perspective of the agent at an angle determined by the parameter `Sensor angle`, denoted by theta in the image below, which is in degrees.

![Odor World](/assets/images/agentSensors.gif)

### Parameters

- **Max value:** Maximum value of the sensor when agent is right on top of the sensor.
- **Show label:** If true, show a label for the smell sensor
- **Dispersion tab:** See [dispersion](../utilities/decayFunctions)


## Hearing Sensor

A Hearing sensor is associated with a specific utterance. When a hearing sensor is activated by another agent's speech effector, a thought bubble containing the associated utterance is displayed, and it can send an value to a neural network via a coupling.

### Parameters

- **Utterance:** The string or phrase associated with a hearing sensor which activates only in the presence of a speech effector using the same string or phrase.

- **Output amount:** Specifies the amount of activation sent to any neuron coupled to this sensor. This is usually set to 1 (0 for inactivation).

- **Linger time:** Anything heard will remain "heard" for this many iterations. Allows the agent to process a signal before it disappears. 

- **Characters per row:** The maximum number of characters that can be displayed in one row of the hearing bubble. This only affects visual presentation/display and has no effect on activation parameters.


## Grid Sensor

Agents can detect their spatial location in the OdorWorld map via grid sensors. The sensor divides a region of the world into a grid of cells, and outputs a vector where one element is active (set to the activation amount) depending on which cell the agent currently occupies. An input neuron coupled with a grid sensor acts like a [place cell](https://en.wikipedia.org/wiki/Place_cell). 

To use grid sensors effectively, create a neuron array with dimensions that match the grid sensor's rows and columns (e.g., a 5x5 grid sensor should be coupled to a 5x5 neuron array).

### Parameters

- **Activation amount:** The activation value sent to a neuron when the agent is in the corresponding grid cell
- **Start X:** X-coordinate for the location of the top-left corner of the grid sensor
- **Start Y:** Y-coordinate for the location of the top-left corner of the grid sensor
- **Num columns:** Number of columns in the sensor grid
- **Num rows:** Number of rows in the sensor grid
- **Cell width:** Width (horizontal length) of each cell in the sensor grid (in pixels)
- **Cell height:** Height (vertical length) of each cell in the sensor grid (in pixels)
- **Grid visibility:** Whether to display the sensor grid overlay in the world view
- **Highlighter visibility:** Whether to highlight the currently active grid cell

## Object Sensor

Agents in Simbrain are able to detect the presence of objects via object
sensors. This is a simple alternative to using [smell sensors](#smell-sensor).
An object sensor reacts to a specific object type (which is set in the
type field of the [entity dialog](odorworld#entity-parameters)). Object sensors are
graphically represented by a white dot.

### Parameters

- **Object type:** Determines the type of object a sensor responds to
    (ex. Swiss, Candle, Fish).

- **Show label:** Determines whether or not to make the label visible
    on top of the sensor node. 'Yes' to show label, 'No' to hide label.

- **Base Value:** Specifies the base value of the output before the
    decay function applies.

- **Decay function:** Specifies the type of decay function applied to
    the sensor (Gaussian, Linear, Quadratic, Step).

## Bump Sensor

Agents can detect collisions with objects in OdorWorld (such as trees, tents, walls, etc.) via bump sensors. When the agent touches or collides with any collidable object, the bump sensor activates. Bump sensors are graphically represented by a white dot.

### Parameters

- **Sensor angle:** Angle from the agent's center at which the sensor is positioned (degrees)
- **Sensor length:** Distance from the agent's center to the sensor
- **Base Value:** Output value when the sensor detects a collision
- **Show label:** Whether to display the sensor's label in the world view

## Tile Sensor

Agents are able to sense specific tile types in a [tile map](tilemaps). The sensor responds when the agent is on or near tiles of a specified type (e.g., "water", "grass"). The sensor uses a decay function to determine activation based on distance from matching tiles.

### Parameters

- **Tile type:** The type of tile this sensor responds to (e.g., "water", "grass")
- **Sensor angle:** Angle from the agent's center of perspective at which the sensor is placed (degrees)
- **Sensor length:** Distance from the agent's center to the sensor location
- **Base Value:** Base activation value before decay is applied
- **Decay function:** Determines how the sensor's response diminishes with distance from matching tiles. Configured in a separate dispersion tab.

## 3D View Sensor

Odor World includes a `View3DSensor` that provides a pseudo-3D first-person render from an agent perspective.

See [3D World](3dworld) for setup details, parameters, coupling outputs, and related 3D simulations.


# Effectors

## Speech Effector

Agents in Simbrain can emit speech via speech effectors. These simulate simple singaling between agents. Each effector is associated with a specific utterance. When the effector is activated above a specified threshold, the agent will make that utterance, which will appear in a speech bubble. The speech will be "hearable" by a hearing sensor on any other agent within a specified radius. 

### Parameters

- **Utterance:** The string or phrase associated with a speech effector which, when in close proximity, activates a hearing sensor associated with the same string or phrase.

- **Threshold:** The activation threshold above which an utterance can be detected by a speech effector's hearing sensor counterpart.

- **Characters per row:** The maximum number of characters that can be displayed in one row of the hearing bubble. This only affects visual presentation/display and has no effect on activation parameters.

- **Dispersion tab:** How far away the utterance can be heard (a radius in pixels). Only uses the `dispersion` field of the [decay function](../utilities/decayFunctions) it is associated with.

## Straight Movement Effector

Agents in Simbrain can be prompted to move forward via straight movement effectors. So long as the neuron coupled to a straight movement effector is activated, the Agent will continue to move forward unless another entity stops it from doing so.

### Parameters

- **Base movement amount:** Determines the distance in pixels that the agent moves when this effector is activated. A positive value moves the agent straight forward, a negative value moves the agent straight backward.

## Turning Effector

Agents in Simbrain can be prompted to shift its direction to the left or right via turning effectors. When the neuron coupled to a turning effector is activated, the agent's movement will shift according to the turning direction and magnitude specified by the effector. 

### Parameters

- **Turning direction and weight:** Determines the direction and magnitude of an agent's turn. Direction - A positive value makes the agent turn left, a negative value makes the agent turn right. Weight - Any number besides 1 or -1 will scale the turn's magnitude. This is basically a scalar multiplied by the turning magnitude to determine the change in an agent's movement.

- **Turning amount:** Determines the magnitude of an agent's turn (in radians) with respect to the turning direction.
