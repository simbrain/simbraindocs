---
title: Evolution
layout: default
parent: Learning
grand_parent: Networks
has_children: false
nav_order: 30
---

# Evolving Neural Networks

Simbrain can evolve neural networks with [evolutionary algorithms](https://en.wikipedia.org/wiki/Evolutionary_algorithm), a form of [neuroevolution](https://en.wikipedia.org/wiki/Neuroevolution). Genomes can encode a network's structure as well as its weights, adding neurons and connections and changing update rules and layouts, and can also encode [odor worlds](../../worlds/odorworld) and other Simbrain components.

To see this in action, try the simulations in `Simulations > Evolution`, such as `Evolve XOR`{: .sim}, which evolves a network to solve the [XOR problem](https://en.wikipedia.org/wiki/Exclusive_or), or the Odor World simulations, which evolve networks that control agents. There is not yet a point-and-click way to design new evolutionary simulations. They are built with the evolution library in the [simulation framework](../../simulations/), by defining what is evolved, how it mutates, and a fitness function.

Each generation works like this:

1. Each member of the population, a simulation built from one genome, runs for a number of iterations and receives a [fitness score](https://en.wikipedia.org/wiki/Fitness_function)
2. The worst-scoring portion of the population is eliminated (see [selection](https://en.wikipedia.org/wiki/Selection_(genetic_algorithm)))
3. The survivors produce offspring with [mutations](https://en.wikipedia.org/wiki/Mutation_(genetic_algorithm)) to replace them

This repeats until the maximum number of generations or the target fitness or error is reached.

## Trainer

Most evolution simulations open a trainer:

- **Step**: Evolve one generation
- **Run/Stop**: Evolve continuously, or pause
- **Evolution properties**: Edit the [parameters](#evolution-parameters) below
- **Express current best**: Show the current best genome in the workspace, in simulations that support it

The trainer shows the generation, the fitness or error at the evaluation percentile, and a plot of it over generations. Below them is the current best genome, its genes grouped into sections, with values that will be expressed into networks or world entities, and sometimes its generation or ancestry. Watching it shows which traits change across generations, and expressing it connects the gene values to the network or agent they produce.

<img src="/assets/images/evolutionTrainerGenomeGui.png" alt="Evolution trainer with a fitness plot above the genes of the current best genome" style="width:600px;"/>

## Evolution Parameters

- **Population size**: Number of simulations in each generation
- **Elimination ratio**: Fraction of the population eliminated and replaced each generation
- **Iterations per run**: Number of iterations each simulation runs before it is scored
- **Max generations**: Generations after which evolution stops, returning the best network
- **Target error** or **Target fitness**: Value at which evolution stops, below a target error or above a target fitness, depending on the simulation
- **Evaluation percentile**: Percentile of the population whose score is compared with the target. Lower percentiles are better performers.
- **Seed**: Random seed, for replicability
