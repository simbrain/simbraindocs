---
title: Data World
layout: default
parent: Worlds
has_children: false
nav_order: 30
---

# Data World

Data World is a [table](../utilities/tables) that streams data into a simulation or records data from it. Each row is a vector and each column usually corresponds to a neuron. As the workspace updates, the current row is sent to coupled components, and values coupled into Data World are written to the current row. It is commonly used to feed a network a sequence of inputs.

To see it in action, use `Simulations > Neuroscience > Synapses > STDP`.

Create one with `Insert > New world > Data World` or the world button in the toolbar.

# Preferences

Set these in `File > Data world preferences...`.

- **Row advancement**: *Loop* advances one row per update and wraps to the first row at the end, for repeating sequences. *Static* stays on the current row.
- **Write behavior**: *Overwrite* writes into the current row and keeps the table's size. *Append* adds a row whenever the last row is written, so the table grows to hold however much data a simulation records.

# Couplings

The current row can be sent to neurons, neuron collections, plots, and other components, and values from them can be written to it.

- **Create DataWorld coupling** (`Edit` menu): Couple the current row to another component
- **Couple plots** (`Edit` menu): Send the current row to a plot at each update

# Table Operations

Data World has the usual [table operations](../utilities/tables) in its toolbar, right-click menu, and `Edit` menu, such as inserting and deleting rows and columns, filling, randomizing, and plotting. `File > Import csv...` loads a table from a [CSV file](../utilities/tables#import-csv).
