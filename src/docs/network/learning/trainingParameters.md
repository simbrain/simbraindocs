---
title: Training Parameters
layout: default
parent: Learning
grand_parent: Networks
has_children: false
nav_order: 15
---

# Training Parameters

Settings for training [supervised models](supervisedModels), [backprop networks](../subnetworks/backprop), and other supervised networks.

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

When *Show effective step size* is checked in the trainer properties, training dialogs display Effective step size, the root mean square of the parameter changes applied during the most recent training iteration. It is computed after the optimizer has done its work, so effects of the learning rate, optimizer state, and current gradients are already included.

Very small values mean training is making only tiny changes to the network. Large or rapidly growing values can indicate unstable learning, especially if the error is also increasing.

## Update Type

Determines how training examples are presented and when weights are updated. The key distinction is between online methods (which apply weight updates immediately after each example) and batch methods (which accumulate gradients across multiple examples before updating weights).

- **Stochastic**: Randomly selects one training example, computes gradients, and immediately updates weights. This is an online method (see [stochastic gradient descent](https://en.wikipedia.org/wiki/Stochastic_gradient_descent))
- **Sequential online**: Processes all training examples in sequential order, updating weights immediately after each one. This online approach is required for temporal sequence learning (e.g., SRN networks) where the order of examples matters
- **Epoch**: Accumulates gradients from all training examples processed in order, then applies the accumulated weight update once. This batch method provides more stable gradients
- **Batch**: Accumulates gradients from a fixed-size randomly selected batch of examples, then applies the accumulated weight update. This batch method balances stability and computational efficiency (see [mini-batch gradient descent](https://en.wikipedia.org/wiki/Stochastic_gradient_descent#Iterative_method))
  - **Batch size**: Number of examples to process together before updating weights (only visible when Batch is selected)

## Weight Initialization Strategy

How weights are initialized before training. A good choice keeps gradients flowing and can make a large difference to learning.

- **[Xavier](https://proceedings.mlr.press/v9/glorot10a.html)**: General purpose initialization, works well for sigmoid and tanh activations. Also known as Glorot initialization
- **[He](https://arxiv.org/abs/1502.01852)**: Designed for ReLU activation functions. Scales weights based on the number of input connections
- **LeCun**: Designed for SELU activation functions. Classic initialization method that scales weights based on the number of inputs

The strategy is applied to every weight matrix when training is initialized. To try strategies on a single weight matrix, use the [weight matrix histogram dialog](../arraysMatrices#weight-matrix-histogram-dialog).

## Stopping Condition

Training automatically stops when any of the enabled stopping conditions is met. With none enabled, training runs until you stop it. Once training stops, you must press run again to resume.

To get a feel for this, use `Simulations > Backprop > Feed-forward MNIST`, whose sidebar includes a tutorial on overfitting and early stopping.

[Early stopping](https://en.wikipedia.org/wiki/Early_stopping) prevents overfitting by monitoring test error. It tracks the best test error seen so far and counts consecutive test evaluations that fail to improve upon it. When test error improves by more than the minimum delta, the counter resets to zero. Each time the counter increments, the network is failing to improve and "trying our patience". When the counter reaches the patience value, training stops. Patience is needed because test error is noisy, and a test that fails to improve is often followed by a new best.

The best test error and the counter start over each time you press run, and the training dialog shows both as training proceeds. When early stopping ends training, the network keeps its current weights, which are from a few tests past the best point.

- **Use max iterations** and **Max iterations**: Stop after a number of iterations, counted from the start of the run
- **Use error threshold** and **Error threshold**: Stop when the training error falls below the threshold
- **Use early stopping**: Stop when test error stops improving. Requires test data and [test configuration](#test-configuration)
  - **Early stopping patience**: Number of test evaluations in a row without improvement before stopping
  - **Early stopping min delta**: Smallest decrease in test error that counts as improvement and resets the count

## Test Configuration

Testing on held-out data during training shows how well the network generalizes.

- **Enabled**: Test the network periodically during training
- **Test Frequency**: Number of training iterations between tests. The test error appears in the error plot after the first test.

## Compute Accuracy

When checked, shows classification accuracy: the percentage of patterns for which every output is within a threshold of its target. Accuracy requires [one-hot](https://en.wikipedia.org/wiki/One-hot) targets, with a single 1 and the rest 0 in each row, as in classification. Otherwise, as in regression, it shows N/A.

## Toolbar Actions

- **Run** / **Stop**: Starts or stops continuous training
- **Step**: Runs one iteration of the training algorithm
- **Init parameters**: Reinitializes weights using the selected weight initialization strategy and biases using the randomizer in network preferences. This starts the run over: the iteration count returns to zero, the optimizer is reset, and the error plot is cleared.
- **Trainer properties**: Opens the trainer settings described on this page

Below the buttons, the dialog lists the iteration count, training error, and, when enabled, testing error, training and testing accuracy, effective step size, and early stopping progress. An error plot shows training error over iterations.

The training data table has its own toolbar:

- **Apply inputs**: Applies the selected input row to the network and propagates activations without updating weights. The row error next to it compares the network's output with that row's target. This is the error for one row, not the dataset-wide training error.
- **Auto advance**: After applying a row's inputs, move the selection to the next row, so repeated clicks step through the data

The training and testing data are [tables](../../utilities/tables), with the usual operations for editing, importing, and plotting.
