---
title: Adjust Value
layout: default
parent: Wand Tool
grand_parent: Networks
has_children: false
---

# Adjust Value Action

The most common wand action. It sets or changes neuron activations or synapse strengths, and covers activating, inhibiting, setting, randomizing, incrementing, and decrementing.

# Parameters

## Amount

The value to apply:

- **Upper bound** or **Lower bound**: The target's bound
- **Value**: A fixed *Value*
- **Relative**: A *Relative value* from −1, the lower bound, to 1, the upper bound, with 0 meaning zero
- **Random**: A value drawn from a [randomizer](../../utilities/randomizers)

## Operation

- **Set**: Replace the current value
- **Add**: Add to the current value

## Target

Neuron activation or Synapse strength.

## Clamp to Bounds

Keep the result within the target's bounds.

For [common properties](.#common-properties) like Letter, Color, and Radius, see the main wand tool page.

# Common Configurations

- **Activate**: Amount = upper bound, Operation = Set, Target = Neuron Activation
- **Inhibit**: Amount = lower bound, Operation = Set, Target = Neuron Activation
- **Set to Zero**: Amount = Value (0.0), Operation = Set, Target = Neuron Activation
- **Randomize**: Amount = Random, Operation = Set, Target = Neuron Activation
- **Increment**: Amount = Value (0.1), Operation = Add, Target = Neuron Activation
- **Decrement**: Amount = Value (-0.1), Operation = Add, Target = Neuron Activation
- **Set Synapse Weight**: Amount = Value (1.0), Operation = Set, Target = Synapse Strength
