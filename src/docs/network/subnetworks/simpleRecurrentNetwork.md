---
title: Simple Recurrent Network
layout: default
grand_parent: Networks
parent: Subnetworks
has_children: false
nav_order: 80
---

# Simple Recurrent Network

A simple recurrent network (SRN), or [Elman network](https://en.wikipedia.org/wiki/Recurrent_neural_network#Elman_network), is a recurrent network that discovers patterns in sequences. It is a [backprop network](backprop) with a context layer that holds a copy of the previous hidden layer state. This memory lets it learn temporal dependencies and predict what comes next in a sequence.

To get a feel for this, use `Simulations > Language > Next-word prediction (SRN)`.

<div style="display:flex; gap:24px; align-items:center;">
<img src="/assets/images/srn.svg" alt="Input, hidden, and output layers, with a context layer beside the input. The hidden layer is copied into the context layer, which feeds back into the hidden layer on the next step" style="width:38%;"/>
<img src="/assets/images/srn.png" alt="An SRN with input, hidden, context, and output layers, the context layer feeding back into the hidden layer" style="width:52%;"/>
</div>

A new SRN, made with `Insert > Add subnetwork > SRN (simple recurrent network)`{: .ui}, comes with a "bouncing" dataset to train on. A single active unit bounces back and forth across the input, as in (1,0,0) > (0,1,0) > (0,0,1) > (0,1,0) > (1,0,0), and the network learns to predict the next pattern. The same input (0,1,0) must produce different outputs depending on what came before, and the network resolves this using its context layer, whose state depends on the history. This kind of auto-regressive learning is common in machine learning, and it needs no labeled data, since the target at each step is simply the next item in the sequence.

## History

According to [this site](https://web.stanford.edu/group/pdplab/pdphandbook/handbookch8.html): "The Simple Recurrent Network (SRN) was conceived and first used by Jeff Elman, and was first published in a paper entitled Finding structure in time (Elman, 1990). The paper was ground-breaking for many cognitive scientists and psycholinguists, since it was the first to completely break away from a prior commitment to specific linguistic units (e.g. phonemes or words), and to explore the vision that these units might be emergent consequences of a learning process operating over the latent structure in the speech stream. Elman had actually implemented an earlier model in which the input and output of the network was a very low-level spectrogram-like representation, trained using a spectral information extracted from a recording of his own voice saying 'This is the voice of the neural network'. We will not discuss the details of this network, except to note that it learned to produce this utterance after repeated training, and contained no explicit feature, phoneme, syllable, morpheme, or word-level units."

## Training

Double-click the interaction box to open the training dialog. Training follows the general [supervised learning](../learning/supervisedLearning) process, with the difference that the patterns form a sequence. In a temporal XOR task, for example, an input of 1 after a 0 should produce 1, but the same input after a 1 should produce 0. The network has to use its context layer to remember what came before.

## Creation Dialog

- **Number of inputs:** Number of input nodes.
- **Number of hidden:** Number of hidden nodes, and of context nodes
- **Number of outputs:** Desired number of output nodes.

By default, hidden and output layers use [sigmoidal](../neurons/sigmoidal) neurons, while the input and context layers use [linear](../neurons/linear) neurons. The context layer is initialized with activations of 0.5.

## Right Click Menu

Common right-click items are described on the [subnetwork](.) page.

- **Train...:** Open the training dialog
