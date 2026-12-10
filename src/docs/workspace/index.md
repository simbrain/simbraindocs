---
title: Workspace
layout: default
has_children: true
nav_order: 10
---

# Workspace Intro

The workspace is the Simbrain desktop, where a simulation runs. It holds [components](components) such as networks, worlds, and plots, the [couplings](couplings) that pass values between them, and the [update](workspaceUpdate) actions that run each iteration. The bottom dock, shown with `View > Bottom dock`{: .ui}, has tabs for components, the terminal, and performance.

Workspaces are saved as .zip files containing XML for each component and coupling. The XML can be inspected, but an edited and rezipped file cannot be reopened. For setups a workspace file cannot capture, write a [simulation](/docs/simulations/).

# Running the Workspace

- **Run**: Iterate the workspace until pressed again
- **Iterate workspace** (<kbd>Space</kbd>): Iterate once. Pressing it repeatedly is a useful way to test a simulation
