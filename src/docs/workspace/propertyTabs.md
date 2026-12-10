---
title: Property Tabs
layout: default
parent: Workspace
has_children: false
nav_order: 50
---

# Property Tabs

The bottom dock, shown with `View > Bottom dock`{: .ui} or the toolbar button, has tabs for monitoring and controlling the workspace.

## Terminal

A command line for inspecting, building, and running simulations. See [terminal](../utilities/terminal).

## Components

One row per [component](components), with its name and type and two checkboxes:

- **GuiOn**: Uncheck to hide the component's window while it keeps updating, which speeds up a simulation
- **Update On**: Uncheck to stop the component from updating when the workspace iterates. See [workspace update](workspaceUpdate)

## Performance

Shows the minimum, average, and maximum time in seconds of each [update action](workspaceUpdate) since the tab was opened, which helps find what is slowing a simulation. It also shows which threads are running which actions, to check that components update in parallel. Monitoring runs only while the tab is selected.
