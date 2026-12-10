---
title: Backprop Through Time
layout: default
grand_parent: Networks
parent: Subnetworks
has_children: false
nav_order: 25
---

# Backprop Through Time

A backprop through time (BPTT) network is a recurrent network trained with [backpropagation through time](https://en.wikipedia.org/wiki/Backpropagation_through_time). It is a three-layer feed-forward network with a weight matrix from the hidden layer back to itself, so the hidden layer carries information from one time step to the next.

To get a feel for this, use the two BPTT simulations in `Simulations > Backprop`. These are beta simulations, so first enable *Show beta simulations* in [workspace preferences](../../workspace/preferences).

BPTT is closely related to the [simple recurrent network](simpleRecurrentNetwork) (SRN). An SRN treats the previous hidden state as a fixed input, so its error signal only reaches back one step. BPTT unrolls the network over several time steps and passes the error back through all of them, summing the updates to the recurrent weights across steps. Having both lets you compare the approximation with what it approximates.

<img src="/assets/images/bpttUnrolled.svg" alt="The network unrolled over three time steps: each step's hidden layer feeds the next one's, and the error flows back through all of them" style="width:380px;"/>

## Unrolled View

Right-click the network and select `Show unrolled view`{: .ui} to see it unrolled over time. Copies of the network for the preceding steps are drawn to the left of the live network, labeled t-1, t-2, and so on, so time reads left to right and the live network is the newest step. These copies are only drawn: there is one of each weight matrix however many columns are shown.

## Training

Training follows the general [supervised learning](../learning/supervisedLearning) process. The training set is divided into fixed-length sequences, each of which is unrolled and trained as a whole. The training table shades each sequence as a band.

- **Sequence length**: Number of time steps in each training sequence. The training set must contain a whole number of sequences.

## Creation Dialog

- **Number of inputs:** Number of input nodes
- **Number of hidden:** Number of hidden nodes
- **Number of outputs:** Number of output nodes

Hidden and output layers use [sigmoidal](../neurons/sigmoidal) neurons.

## Right Click Menu

Common right-click items are described on the [subnetwork](.) page.

- **Show unrolled view** / **Hide unrolled view**: Show or hide the network unrolled over time
- **Train...:** Open the training dialog
