---
title: Classifiers in Simbrain
layout: default
grand_parent: Networks
parent: Subnetworks
has_children: false
nav_order: 35
---

# Classifiers in Simbrain

<!-- We can take pure machine learning stuff and put it into Simbrain where we don’t see weights, we don't see this neural analog. We just see it in machine learning terms, and we see kind of how they’re similar input output structures, but it’s just kind of framed differently. 

Of course it could also be used just to study the machine learning stuff on its own using Simbrain's visualization -->

The classifier object is a Simbrain front end to a machine learning library, [Smile](https://haifengl.github.io/classification.html) that allows standard [machine learning](https://en.wikipedia.org/wiki/Machine_learning) tools to be interfaced with other Simbrain components. It uses ideas and concepts from the Simbrain GUI to make it easy to use these components. However, these are not neural network implementations.

To get a feel for classifiers see the simulations in `Simulations > Machine learning`

Four types of classifier are supported: support vector machine, logistic regression, K nearest neighbors, and random forest.

Each classifier is trained on a set of input-target pairs, where the inputs are feature vectors and targets are sets of class labels. The classifier can then be used to assign class labels to new input patterns. Each class label is associated with one of the output neurons. Usually only one output is active for any input (one-hot, winner-take-all).

The classifier is implemented as a [subnetwork](.), with:

- An input layer, consisting of a set neurons. Input vectors are sometimes called "feature vectors" in machine learning.
- An output layer, with one neuron for each possible class. 


<img src="/assets/images/SVMClassifer.png" alt="SVM Classifier in Simbrain" style="width:300px;"/>

Note that the arrow between the input and output layer _cannot_ be clicked on, which is different from [weight matrices](../arraysMatrices) and [synapse groups](../synapsegroups), which allow weights to be edited. In the image above note that there is no interaction box on the arrow from the input to the output layer. Machine learning algorithms like these don't use weights directly, but apply mathematical and statistical techniques directly.

Classifiers are first-class components of Simbrain that can interact with other Simbrain components. Because inputs and outputs are just [neuron collections](../neuroncollections), classifiers can be connected to other Simbrain components. For example, the output of a neural network can be passed into a classifier, and its result sent to another network.

# Training and Testing

Double clicking on a classifier's interaction box opens the training dialog, which provides comprehensive training and testing functionality.

## Training Dialog Interface

The training dialog includes:

- Classifier Properties: Configuration panel for algorithm-specific parameters
- Training Statistics: Real-time display of training performance metrics
- Testing Statistics: Performance metrics on held-out testing data
- Training Data Panel: Table view of input features and target classes
- Testing Data Panel: Table view of testing dataset

## Data Management

Training and testing data are displayed in interactive tables:

- Input Data: Feature vectors shown as rows in the input table
- Target Data: Class labels displayed with appropriate randomizers
- Class Naming: Uses integer coding internally. Output neurons are labeled "Class 1", "Class 2", etc. by default. To use meaningful class names, edit the labels of the output neurons directly (right-click on a neuron, select `Edit 1 neuron...`, and set its label). These custom labels will appear in the visualization plot legend.
- Data Editing: Tables support adding, removing, and modifying training examples

## Training Process

To train the classifier:

1. Edit training data in the data tables as needed
2. Adjust classifier parameters in the properties panel
3. Click `Train` to fit the model to the current training data
4. Monitor training and testing statistics for performance

## Testing Workflow

Testing can be performed in two ways:

- Step through data: Use the step button to test specific inputs from the testing table
- Live testing: Send data to the input layer and update the workspace to see real-time classification

The classifier can also be tested on new data simply by passing data to the input layer and updating the workspace. 

# Visualizing the Classifier

Right clicking on the interaction box and selecting `Plot decision regions...` (for classifiers with two inputs) or `Plot data...` (otherwise) opens a projection plot that provides visual insight into classifier behavior.

## Visualization Plot Features

The visualization plot shows:

- Data points: Training examples as filled dots and testing examples as hollow dots, colored by class label
- Decision regions: With two inputs, the background is shaded by the class the classifier assigns to each point of the plane, so its decision boundaries are visible behind the data. The shading follows zooming and panning.
- Real-time Testing: New data passed through the classifier appears as new points in the plot
- Legend: Shows class names based on output neuron labels

This visualization provides an intuitive and standard way of understanding how the classifier works and how it partitions the input space.

## Plot Update Behavior

The visualization plot has specific update characteristics:

- **New points**: When the workspace updates and the classifier processes input data, new points are added to the plot showing the current classification
- **Existing data**: The initial training data points shown in the plot are fixed at creation time
- **After retraining**: Decision regions update to reflect the new model, but the plotted training and testing points do not change if you edit the data
- **After changing class names**: If you change the labels of output neurons, the legend in the existing plot will not update

To see updated training data, new classifications of existing data, or updated class names in the visualization, close the current plot window and select the plot item again from the right-click menu.

# Creation Parameters

- **Number of inputs:** The dimensionality of the input data (i.e., the number of features per training example)
- **Number of outputs:** The number of class labels (ignored for SVM, which only supports binary classification)
- **Classifier type:** Select between different supported algorithms

# Support Vector Machine (SVM)

A [support vector machine](https://en.wikipedia.org/wiki/Support_vector_machine) is a binary classifier (that only ever has two output nodes) that separates data into one of two classes by projecting inputs into a higher dimensional space. The model finds a hypersurface that separates the two kinds of inputs in the higher dimensional space using the largest margin possible. The figure shows decision regions for a polynomial kernel of degree 1 and degree 2, drawn as in Simbrain's [decision region plot](#visualizing-the-classifier): filled points are training data and hollow points are test data.

<img src="/assets/images/svmKernelDegree.svg" alt="Decision regions for two classes: a straight boundary with kernel degree 1, and an elliptical boundary enclosing one class with degree 2" style="width:370px;"/>

SVM only supports two output classes. Internally, class labels are encoded using a bipolar scheme (-1 and 1).

## Parameters

- **Polynomial kernel degree:** The degree of the polynomial kernel used to separate the two classes. When the degree is 1, the surface is linear. Higher degrees allow the model to capture more complex, nonlinear relationships between features, but also risk overfitting.
- **Soft margin penalty parameter:** A regularization parameter that controls the trade-off between maximizing the margin and correctly classifying training points. Larger values prioritize correct classification (resulting in a smaller margin and potential overfitting), while smaller values allow more misclassifications in order to achieve a larger margin and better generalization.
- **Tolerance of convergence test:** The stopping criterion for the optimization algorithm. Smaller values lead to more precise convergence but longer training times. Larger values result in faster training but less precise solutions.

# Logistic Regression

The [logistic regression classifier](https://en.wikipedia.org/wiki/Logistic_regression) fits a model that outputs probabilities for each class based on the input features. It uses the statistical technique of maximum likelihood estimation to find the parameters of either a sigmoid or a softmax function, depending on whether the task involves two classes (two output nodes in Simbrain) or more (three or more output nodes in Simbrain). These parameters are optimized so that the predicted outputs match the training labels as closely as possible. This is easiest to visualize in the binary (two-category, two output node) case, where a sigmoid function is fit. For example, in the figure below, the input might be the number of hours studied (this would be a case of just one input node), and the target indicates whether each person passed an exam:

<img src="/assets/images/logisticRegression.svg" alt="Students who failed plotted at 0 and who passed at 1 against hours studied, with a fitted sigmoid curve rising between them" style="width:280px;"/>


Thus the raw output of logistic regression is a probability distribution, which can be shown in Simbrain, and which can often be useful to look at. The input is classified by selecting the class with the highest predicted probability.

## Parameters

- **Show probabilities:** If enabled, each output neuron displays a probability of class membership (a posterior probability) relative to the current input. Together they form a probability distribution over classes. If disabled only one output is highlighted, corresponding to the highest probability output.

# K Nearest Neighbors (KNN)

The [KNN Classifier](https://en.wikipedia.org/wiki/K-nearest_neighbors_algorithm) assigns a class label to an input based on the most common label among the $$ K $$ closest inputs in the training set. The idea is illustrated in this figure. The hollow point is the current input or feature vector. Its 3 nearest neighbors are found in the training set (here $$ K=3 $$), and since two of them are blue, it is classified as blue. The shading shows the class assigned at each point of the plane, and its irregular boundary is typical of KNN.

<img src="/assets/images/knn.svg" alt="Patchy KNN decision regions, with a hollow test point whose three nearest neighbors, circled, are two blue points and one orange point" style="width:200px;"/>

The method works well for small datasets. 

Note that the classifier does not need to be trained, it simply finds nearby points in the training set.

## Parameters

- **K:** The number of nearest neighbors used for classification

# Random Forest

A [random forest](https://en.wikipedia.org/wiki/Random_forest) is a collection of [decision trees](https://en.wikipedia.org/wiki/Decision_tree_learning). Each tree is a series of yes/no questions about the inputs, such as "is input 1 greater than 0.4?", ending in a class label. Each tree is trained on its own random resample of the training data, and the forest classifies an input by majority vote across its trees. With two inputs, the decision regions are made of axis-aligned rectangles, which become blockier as trees get shallower.

The figure shows one tree and the decision regions it produces. Each split cuts the plane along one input, so tree regions are made of rectangles.

<img src="/assets/images/decisionTree.svg" alt="A tree that tests input 1 and then input 2, with leaves Class 1, Class 2, and Class 1, next to the rectangular decision regions those tests produce" style="width:460px;"/>

To see how the forest decides, right-click it and select `Show trees...`. This shows one tree at a time as nested if/then/else rules, using the input and output neuron labels as names. Arrow buttons step through the trees. **Show leaf counts** shows, after each prediction, how many training points that reach it have each class.

## Parameters

- **Number of trees:** How many trees are in the forest
- **Max depth:** Maximum number of splits from the root of each tree to a leaf. Shallow trees give simpler, blockier decision regions.
- **Min samples per leaf:** Nodes with fewer samples than this are not split further
- **Split rule:** The measure used to choose each split (Gini, entropy, or classification error)
- **Random seed:** Seed for the resampling and feature choices, so retraining gives the same forest

# Right Click Menu

Common right-click items are described on the [subnetwork](.) page.

- **Edit:** Edit the classifier's properties.
- **Train:** Open the training dialog to configure and train the classifier.
- **Show trees...:** Show the trees of a trained random forest (random forest only).
- **Plot decision regions** or **Plot data:** Open a projection plot showing training data points and classification boundaries. Plot decision regions appears when the classifier has two inputs.

