---
title: Supervised Models
layout: default
parent: Learning
grand_parent: Networks
has_children: false
nav_order: 20
---

# Supervised Models

A supervised model trains any collection of neuron arrays, neuron collections, or neuron groups connected by weight matrices or synapse groups, a feature introduced in Simbrain 4. It is a lightweight wrapper: it finds every path through the network from a source to a target, including multiple paths and skip connections, and trains them all at once with backpropagation.

<img src="/assets/images/supervisedModel.png" alt="A supervised model's interaction box spanning a source layer and a target layer connected by a weight matrix" style="width:300px;"/>

To create one:

1. Connect two neuron arrays or collections, for example with the [1-2 or 1-3 trick](../buildingBasics#quick-connect-1-2-and-1-3-tricks)
2. Select the source's interaction box and press <kbd>1</kbd>
3. Select the target's interaction box and press <kbd>Cmd/Ctrl+M</kbd>, or right-click and select `Create supervised model`{: .ui}

# Immediate Learning

Press <kbd>l</kbd> to train the model one step on the current source and target activations, as a single training example. Press it repeatedly and you can watch the association form as the weight matrix colors change.

# Right Click Menu

Right-click a supervised model's interaction box for these items:

- **Rename...**, **Remove supervised model...**, **Edit**
- **Train...**: Open the [training dialog](#training)
- **Add current data to training set** / **Add current data to testing set**: Add the current input and target activations as a new example
- **Apply immediate learning**: Train on the values currently in the input and target layers (<kbd>l</kbd>)

# Data Import and Export

The `File`{: .ui} menu contains commands for importing and exporting training data:

- **Export Data to CSV**: Export the input and target data to a CSV file
- **Import Data from CSV**: Import data from a CSV file

The ARFF file format (Attribute-Relation File Format) is also supported for import, but CSV is the recommended format.

# Training

`Train...`{: .ui} opens the [training dialog](supervisedLearning#training-dialog). Running it feeds each row of the input table to the source, in order or at random depending on the [update type](trainingParameters#update-type), compares the target's activations with the target table, and updates the weights by [backpropagation](https://en.wikipedia.org/wiki/Backpropagation), until a stopping condition is met or you stop it. See [training parameters](trainingParameters) for the settings.
