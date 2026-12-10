---
title: Classifiers in Simbrain
layout: default
grand_parent: Networks
parent: Subnetworks
has_children: false
nav_order: 35
---

# Classifiers in Simbrain

The classifier object is a Simbrain front end to a machine learning library, [Smile](https://haifengl.github.io/classification.html) that allows standard [machine learning](https://en.wikipedia.org/wiki/Machine_learning) tools to be interfaced with other Simbrain components. It uses ideas and concepts from the Simbrain GUI to make it easy to use these components. However, these are not neural network implementations.

To get a feel for classifiers see the simulations in `Simulations > Machine learning`

Four types of classifier are supported: support vector machine, logistic regression, K nearest neighbors, and random forest.

Each classifier is trained on a set of input-target pairs, where the inputs are feature vectors and targets are sets of class labels. The classifier can then be used to assign class labels to new input patterns. Each class label is associated with one of the output neurons. Usually only one output is active for any input (one-hot, winner-take-all).

The classifier is implemented as a [subnetwork](.), with:

- An input layer, consisting of a set neurons. Input vectors are sometimes called "feature vectors" in machine learning.
- An output layer, with one neuron for each possible class. 


<img src="/assets/images/SVMClassifer.png" alt="SVM Classifier in Simbrain" style="width:300px;"/>

Unlike [weight matrices](../arraysMatrices) and [synapse groups](../synapsegroups), the arrow from the input to the output layer has no interaction box, because these algorithms don't use weights.

Classifiers are first-class components of Simbrain that can interact with other Simbrain components. Because inputs and outputs are just [neuron collections](../neuroncollections), classifiers can be connected to other Simbrain components. For example, the output of a neural network can be passed into a classifier, and its result sent to another network.

# Training and testing

Double-click the classifier's interaction box to open the training dialog. Edit the training and testing data in its tables, set the classifier's parameters, and click `Train`{: .button}. Training and testing statistics update after each run. To classify new data, send it to the input layer and update the workspace.

Output neurons are labeled "Class 1", "Class 2", and so on. To give classes meaningful names, edit the output neurons' labels. The names appear in the plot legend.

# Visualizing the classifier

Right-click the interaction box and select `Plot decision regions...`{: .ui} (two inputs) or `Plot data...`{: .ui} (otherwise). Training points are filled and testing points hollow, colored by class. With two inputs, the background is shaded by the class assigned at each point, showing the decision boundaries. New inputs appear as points while the workspace runs.

The plot is a snapshot of the data and class names when it was opened. After editing data or renaming classes, reopen it.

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

To see how the forest decides, right-click it and select `Show trees...`{: .ui}. This shows one tree at a time as nested if/then/else rules, using the input and output neuron labels as names. Arrow buttons step through the trees. **Show leaf counts** shows, after each prediction, how many training points that reach it have each class.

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

