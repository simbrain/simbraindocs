---
title: Training Parameters
layout: default
parent: Learning
grand_parent: Networks
has_children: false
nav_order: 15
---

# Training Parameters

This page provides a comprehensive reference for parameters used when training neural networks in Simbrain. These parameters apply to various trainable components including [supervised models](supervisedModels), [backprop networks](../subnetworks/backprop), and other supervised learning approaches.

## Loss Function

The error metric used during training:
- **SSE (Sum of Squared Errors)**: For regression tasks
- **MSE (Mean Squared Error)**: For regression tasks
- **[Cross Entropy](https://en.wikipedia.org/wiki/Cross-entropy)**: For classification tasks

## Optimizer

The optimization algorithm for updating weights during training.

### Basic Optimizer

Uses learning rate and [momentum](https://en.wikipedia.org/wiki/Stochastic_gradient_descent#Momentum) parameters.

- **Learning rate**: Controls the step size for weight updates
- **Momentum**: Value between 0-1 that helps accelerate learning by considering previous weight updates

### Adam Optimizer

[Adaptive moment estimation](https://en.wikipedia.org/wiki/Stochastic_gradient_descent#Adam) with adaptive learning rates.

- **Learning rate**: Initial learning rate
- **Beta1**: Controls the exponential decay rate for first moment estimates
- **Beta2**: Controls the exponential decay rate for second moment estimates

### AdamW Optimizer

[Adam with decoupled weight decay](https://arxiv.org/abs/1711.05101) for better [regularization](https://en.wikipedia.org/wiki/Regularization_(mathematics)).

- **Learning rate**: Initial learning rate
- **Beta1**: Controls the exponential decay rate for first moment estimates
- **Beta2**: Controls the exponential decay rate for second moment estimates
- **Weight decay**: Regularization parameter that prevents overfitting
- **Learning rate decay**: Gradually reduces learning rate during training

## Effective Step Size

When **Show effective step size** is checked in the trainer properties, training dialogs display Effective step size, the root mean square of the parameter changes applied during the most recent training iteration. It is computed after the optimizer has done its work, so effects of the learning rate, optimizer state, and current gradients are already included.

Very small values mean training is making only tiny changes to the network. Large or rapidly growing values can indicate unstable learning, especially if the error is also increasing.

## Update Type

Determines how training examples are presented and when weights are updated. The key distinction is between online methods (which apply weight updates immediately after each example) and batch methods (which accumulate gradients across multiple examples before updating weights).

- **Stochastic**: Randomly selects one training example, computes gradients, and immediately updates weights. This is an online method (see [stochastic gradient descent](https://en.wikipedia.org/wiki/Stochastic_gradient_descent))
- **Sequential online**: Processes all training examples in sequential order, updating weights immediately after each one. This online approach is required for temporal sequence learning (e.g., SRN networks) where the order of examples matters
- **Epoch**: Accumulates gradients from all training examples processed in order, then applies the accumulated weight update once. This batch method provides more stable gradients
- **Batch**: Accumulates gradients from a fixed-size randomly selected batch of examples, then applies the accumulated weight update. This batch method balances stability and computational efficiency (see [mini-batch gradient descent](https://en.wikipedia.org/wiki/Stochastic_gradient_descent#Iterative_method))
  - **Batch size**: Number of examples to process together before updating weights (only visible when Batch is selected)

## Weight Initialization Strategy

Strategy for initializing network weights before training begins. These strategies help ensure proper gradient flow during training and can significantly impact learning performance.

- **[Xavier](https://proceedings.mlr.press/v9/glorot10a.html)**: General purpose initialization, works well for sigmoid and tanh activations. Also known as Glorot initialization
- **[He](https://arxiv.org/abs/1502.01852)**: Designed for ReLU activation functions. Scales weights based on the number of input connections
- **LeCun**: Designed for SELU activation functions. Classic initialization method that scales weights based on the number of inputs

When training is initiated, the selected strategy automatically initializes all weight matrices in the network. You can also manually apply these strategies to individual weight matrices using the [weight matrix histogram dialog](../arraysMatrices#weight-matrix-histogram-dialog), which provides visual feedback and allows experimentation with different initialization approaches.

## Stopping Condition

Training automatically stops when any of the enabled stopping conditions is met. With none enabled, training runs until you stop it. Once training stops, you must press run again to resume.

To get a feel for this, use `Simulations > Backprop > Feed-forward MNIST`, whose sidebar includes a tutorial on overfitting and early stopping.

Three stopping conditions can be enabled independently: max iterations stops training after a fixed number of iterations of the current run, error threshold stops training when the training error reaches a target value, while [early stopping](https://en.wikipedia.org/wiki/Early_stopping) prevents overfitting by monitoring test error. Early stopping tracks the best test error seen so far and counts consecutive test evaluations that fail to improve upon it. When test error improves by more than the minimum delta, the counter resets to zero. Each time the counter increments, the network is failing to improve and "trying our patience". When the counter reaches the patience value, training stops. Patience is needed because test error is noisy, and a test that fails to improve is often followed by a new best.

The best test error and the counter start over each time you press run, and the training dialog shows both as training proceeds. When early stopping ends training, the network keeps its current weights, which are from a few tests past the best point.

- **Use max iterations**: When enabled, stops training after a fixed number of iterations, counted from when training starts
  - **Max iterations**: Number of iterations in each run (only enabled when Use max iterations is checked)
- **Use error threshold**: When enabled, stops training when training error falls below the specified threshold
  - **Error threshold**: Target error value (only enabled when Use error threshold is checked)
- **Use early stopping**: When enabled, stops training when test error stops improving (requires test data to be available and test configuration to be enabled)
  - **Early stopping patience**: Number of consecutive test evaluations without improvement before stopping. For example, with patience set to 3, training continues as long as test error improves within any 3-evaluation window (only enabled when Use early stopping is checked)
  - **Early stopping min delta**: Minimum improvement in test error required to count as progress and reset the patience counter. For example, with min delta set to 0.01, the test error must decrease by at least 0.01 to reset the counter (only enabled when Use early stopping is checked)

## Test Configuration

Settings for testing the network on validation data during training to monitor generalization.

- **Enabled**: When checked, the network is periodically tested on validation data during training
- **Test Frequency**: How often to test on validation data, measured in training iterations (only visible when Enabled is checked)

Note: The testing error signal in the error plot will not appear until the first test evaluation occurs. With the default test frequency of 10, the testing signal appears starting at iteration 10.

## Compute Accuracy

When checked, calculates and displays classification accuracy for networks with [one-hot encoded](https://en.wikipedia.org/wiki/One-hot) targets.

Accuracy is computed per input pattern as follows: If all output neuron activations are within a threshold distance of their target activations, the pattern is counted as "correct." Accuracy is displayed as a percentage: (Number of Correct Patterns / Total Number of Patterns) × 100.

This threshold-based approach provides a practical measure of how well the network matches target patterns, accounting for small numerical variations that don't significantly impact functionality.

Note: If accuracy displays as "N/A", this indicates the target data is not properly one-hot encoded. Accuracy computation requires targets where each pattern has exactly one value of 1.0 and all other values are 0.0, representing a choice between multiple classes. This is appropriate for classification tasks but not for regression tasks where targets are continuous values.

## Toolbar Actions

Common actions available in training interfaces:

- **Run** / **Stop**: Starts or stops continuous training
- **Step**: Runs one iteration of the training algorithm
- **Init parameters**: Reinitializes weights using the selected weight initialization strategy and biases using the randomizer in network preferences. This starts the run over: the iteration count returns to zero, the optimizer is reset, and the error plot is cleared.
- **Trainer properties**: Opens the trainer settings described on this page

Below the buttons, the dialog lists the iteration count, training error, and, when enabled, testing error, training and testing accuracy, effective step size, and early stopping progress. An error plot shows training error over iterations.

The training data table has its own toolbar:

- **Apply inputs**: Applies the selected input row to the network and propagates activations without updating weights. The row error next to it compares the network's output with that row's target. This is the error for one row, not the dataset-wide training error.
- **Auto advance**: After applying a row's inputs, move the selection to the next row, so repeated clicks step through the data

## Data Table Actions

The training and testing data tables support various operations for editing, analyzing, and visualizing training data. See [Tables](../../utilities/tables) for complete documentation of available operations, including:
- Import/Export CSV
- Randomization and filling
- Visualization tools (Box plots, Correlation/Matrix plots, PCA projections)
- Structural editing (add/remove rows and columns)
