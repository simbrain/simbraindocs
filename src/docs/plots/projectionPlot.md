---
title: Projection Plot
layout: default
parent: Plots
has_children: false
nav_order: 105
---

# Projection Plot

A projection plot shows high-dimensional data, usually the states of a network, as points in two dimensions, using [dimensionality reduction](https://en.wikipedia.org/wiki/Dimensionality_reduction) methods such as [PCA](https://en.wikipedia.org/wiki/Principal_component_analysis) and [multidimensional scaling](https://en.wikipedia.org/wiki/Multidimensional_scaling). Each point is one state, and points close together are similar states, so the plot gives a picture of a network's dynamics. It is derived from a program called [HiSee](https://hisee.sourceforge.net/).

To get a feel for this, use `Simulations > Dynamical systems > Lorenz attractor`.

To create one, right-click a neuron array, neuron collection, or other model and choose the projection plot from its plot submenu. It can also be [coupled](../workspace/couplings) by hand.

## Example

Below, a PCA projection plots the states of a 5-neuron network. The red [hot](#hot-color) dot is the current state and the green [base](#base-color) dots are earlier states. The network repeatedly visits the same 54 states in sequence, a [limit cycle](https://en.wikipedia.org/wiki/Limit_cycle).

<img src="../../assets/images/projection.gif" alt="Points added one by one by a PCA projection until they form a closed loop, the current point in red" style="width:600px;"/>

## Adding New Points

A new state is added as a point only if it is farther than the [tolerance](#preferences) from every existing point, measured in the high-dimensional space. Otherwise the existing point becomes the current point. To keep the plot stable and watch how new states relate to it, set the tolerance to a large number such as 100, so no new points are added.

Methods handle new points in different ways:

- Coordinate and PCA reapply the projection to the whole dataset.
- Sammon and t-SNE must be run with the [play button](#run-button), and you can watch them organize the points, even while points arrive. While stopped, they add new points by [coordinate projection](#coordinate-projection) and [triangulation](#triangulate). If the points diverge and the plot goes blank, press [randomize](#randomize-button).
- Triangulate places new points relative to those already plotted. Project some data with PCA, for example, then switch to Triangulate to add later points to that layout.

# Projection Methods

Choose the method in the toolbar. Every projection distorts the data in its own way, so comparing methods helps build intuition about its shape.

## Coordinate Projection

Plots two of the data's components against each other and ignores the rest.

- **Dimension 1** and **Dimension 2**: The components to plot

## Principal Component Analysis (PCA)

Projects the data onto the two directions along which it is most spread out. The first three points use coordinate projection.

Normally PCA is refit to all points whenever a point is added, so the whole plot can shift and slow down as data grow.

- **Freeze space**: Keep the current components and project new points onto them. The plot then stays still and updates faster, which makes it easier to see how new states relate to existing ones. A clamp icon in the toolbar shows when the space is frozen.

## Sammon Map

An iterative form of [multidimensional scaling](https://en.wikipedia.org/wiki/Multidimensional_scaling) that moves the points so that their distances in the plot match their distances in the original space as closely as possible. Run it with the [play button](#run-button). Before it runs, the first 15 points use coordinate projection and later points are triangulated.

- **Epsilon**: Step size, found by trial and error. Too small and the points barely move. Too large and they diverge. If progress is slow, try 100 or 1000.

## Triangulate

Places each new point so that its distances to its two nearest neighbors match those in the original space. When that is impossible, the point goes on the line between the two neighbors, positioned by its relative distance to each.

## TSNE

[t-SNE](https://en.wikipedia.org/wiki/T-distributed_stochastic_neighbor_embedding) preserves local structure, placing similar points near one another, and is especially good at revealing clusters. Run it with the [play button](#run-button). Results depend heavily on its parameters, so if you do not like a result, randomize and try other values.

- **Perplexity**: Effective number of neighbors each point considers. Low values, around 5 to 30, emphasize local structure, and higher values more global structure. Tune it to the size of the dataset.
- **Learning rate**: Step size. Too high and the points diverge, too low and they barely move. Around 200 is a common starting point.
- **Iteration per update**: Iterations run per workspace update

# Toolbar

- **<span id="freeze-button">Freeze</span>** (clamp icon): Freeze the [PCA](#principal-component-analysis-pca) space. Shown only for PCA.
- **<span id="iterate-button">Iterate</span>**, **<span id="run-button">Run</span>**, and **<span id="stop-button">Stop</span>**: Step, run, or stop Sammon or t-SNE
- **<span id="randomize-button">Randomize</span>**: Scatter the points randomly, to restart Sammon or t-SNE
- **<span id="clear-button">Clear</span>**: Remove all points
- <span id="preferences-button"></span>**Preferences**

# Preferences

- **Tolerance**: Minimum distance from existing points for a new state to be added as a point. See [adding new points](#adding-new-points).
- **Connect points**: Draw lines between consecutive points
- **<span id="hot-color">Hot color</span>**: Color of the current point
- **<span id="base-color">Base color</span>**: Color of other points
- **Show labels**: Show labels set by [simulations](../simulations)
- **Use hot point**: Draw the current point in the hot color
- **Coloring Manager**: See [below](#coloring-manager)

## Coloring Manager

Colors points by their history. Some managers track how often each point is visited.

- **None**: Only the hot and base colors
- **Decay**: A visited point turns the hot color and fades back to the base color over *Steps* updates, leaving a trail of recent states
- **Frequency**: Points visited more often are shaded toward the *High frequency color*, showing which states the system visits most
- **Markov**: Records transitions between states and shades points toward the *High probability color* by how likely they are to come next from the current state
- **Halo**: Shades points toward the hot color by their distance from the current point in the original space, not the plot, out to *Radius*. Shows which states are truly similar to the current one.
