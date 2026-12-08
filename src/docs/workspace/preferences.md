---
title: Preferences
layout: default
parent: Workspace
has_children: false
nav_order: 40
---

# Simbrain Preferences

Workspace preferences can be accessed from `File > Preferences > Workspace preferences...`. These preferences control default behaviors and settings for the Simbrain workspace.

## Workspace Preferences

These preferences are accessible through the workspace preferences dialog:

- **Theme**: A [theme](https://developer.android.com/design/ui/mobile/guides/styles/themes) is a coordinated set of visual choices, such as colors and fonts, that determines Simbrain's overall appearance. Choose System, Light, or Dark.

- **Repaint rate limit (fps)**: Fastest rate at which running simulations repaint. Faster update loops continue at full speed without repainting every update, while manual stepping and slower simulations still repaint on every update.

- **Show beta simulations**: When enabled, beta simulations are shown in the `Simulations` menu with "(beta)" appended to their name. Beta simulations are works in progress that may be incomplete or unstable.

- **Show info dock by default**: When enabled, the simulation info panel will be shown by default when opening Simbrain or simulations.

- **Show bottom dock by default**: When enabled, the bottom dock (containing Components, Terminal, and Performance tabs) will be shown by default.

- **Bottom dock size**: Size of the bottom dock in pixels. This determines how much vertical space the bottom dock occupies when visible.

- **Simulation directory**: Default directory for opening and saving workspace simulation files (.zip files). By default, points to the `simulations/workspaces` folder.

- **Table directory**: Default directory for importing and exporting tables stored as CSV files. By default, points to the `simulations/tables` folder.

- **Import / export directory**: Default directory for importing and exporting XML files for individual components.

## Network Preferences

Network-specific preferences (such as display colors, default neuron types, etc.) can be accessed from `File > Preferences > Network preferences...`. See the [Network documentation](../network/) for details.
