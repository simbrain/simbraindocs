---
title: Supervised Learning
layout: default
parent: Learning
grand_parent: Networks
has_children: false
nav_order: 10
---

# Supervised Learning

In supervised learning, a network is trained on pairs of inputs and target outputs. Each input is fed to the network, its output is compared with the target, and the error is used to update the weights, for example by [backpropagation](https://en.wikipedia.org/wiki/Backpropagation).

The main ways to do supervised learning in Simbrain are:

- [Supervised models](supervisedModels): Train any collection of neuron arrays and groups connected by weight matrices or synapse groups
- [Backprop networks](../subnetworks/backprop): Traditional feedforward networks trained with backpropagation
- [Classifiers](../subnetworks/classifier): Trained in one go rather than iteratively

## Training Dialog

These all use a training dialog with a common layout:

<img src="/assets/images/trainingDialog.png" alt="Training dialog with parameters at the top, run controls, statistics, and an error plot in the middle, and input and target tables at the bottom" style="width:500px;"/>

- **Parameters**, at the top: See [training parameters](trainingParameters) for loss functions, optimizers, stopping conditions, and other settings. Double-click the iteration counter to reset it.
- **Run controls and statistics**, in the middle: Run, stop, step, and initialize, with the iteration, training error, and, when enabled, testing error and accuracy, and an error plot. See [toolbar actions](trainingParameters#toolbar-actions). Run trains until a stopping condition is met or you stop it.
- **Data tables**, at the bottom: The training data, in [tables](../../utilities/tables) that can be edited and analyzed

## Training Data

The [training data](https://en.wikipedia.org/wiki/Training,_validation,_and_test_data_sets) is in two tables, input data and target data, also called samples and labels. Each row is one training example: an input vector and the output the network should produce for it. Columns correspond to neurons, so a network with 3 inputs and 2 outputs has an input table with 3 columns and a target table with 2. Both tables have the same number of rows.

The data should include examples of everything the network should learn. A classifier for images of fruit needs many images of each kind of fruit.

## Testing

Testing data measures how well the network generalizes to examples it was not trained on. When [test configuration](trainingParameters#test-configuration) is enabled, the network is evaluated on the test set at regular intervals, and the results appear in the testing tab.

The testing error is usually smoother than the training error, as in the image above. Testing always averages over the whole test set, while training error depends on the [update type](trainingParameters#update-type). With batch or stochastic updates, each iteration uses only some examples, so the training error jumps around depending on which were chosen. This is normal. The smooth test curve is a stable measure of generalization, while the noisier training curve reflects the iterative nature of learning.
