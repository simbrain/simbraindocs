---
title: Log-STDP
published: false
layout: default
grand_parent: Networks
parent: Synapses
has_children: false
nav_order: 95
---

# Log-STDP Rule

Log-STDP is a variant of [STDP](stdp), introduced by Gilson and Fukai (2011), that pushes weights toward a log-normal distribution. Standard STDP tends to drive weights apart without limit. Log-STDP keeps them stable while still letting individual synapses specialize, and the long-tailed distribution it produces fits experimental data on synaptic strengths.

Like STDP, it works only between spiking neurons.

## How It Works

The rule uses a small weight threshold ($$ J_0 $$) that determines how LTD is applied:

- **For weights below the threshold**: LTD linearly approaches 0 as the weight approaches 0
- **For weights above the threshold**: LTD is logarithmically related to synapse strength

The weight change depends on the spike timing difference $$ \Delta t = t_{\text{pre}} - t_{\text{post}} $$:

**For positive weights:**

When $$ \Delta t < 0 $$ (pre before post, LTP):
$$
\Delta w = \eta \cdot c_+ \cdot e^{-\lvert \Delta t \rvert/\tau_+} \cdot e^{-\lvert w \rvert/(\beta J_0)} \cdot (1 + \text{noise})
$$

When $$ \Delta t > 0 $$ (post before pre, LTD):
$$
\Delta w = -\eta \cdot c_- \cdot e^{-\lvert \Delta t \rvert/\tau_-} \cdot f(\lvert w \rvert) \cdot (1 + \text{noise})
$$

where $$ f(\lvert w \rvert) $$ depends on weight magnitude relative to $$ J_0 $$.

**For negative weights:** 
The rule uses a simplified anti-hebbian approach.

## Parameters

It has the same parameters as [STDP](stdp):

- **Tau plus**: Time constant for LTP.
- **Tau minus**: Time constant for LTD.
- **W+**: Learning rate constant for LTP ($$ c_+ $$)
- **W-**: Learning rate constant for LTD ($$ c_- $$)
- **Learning rate**: Global learning rate $$ \eta $$.
- **Hebbian**: If true, use hebbian learning, else anti-hebbian

## Reference

Gilson M, Fukai T (2011) Stability versus Neuronal Specialization for STDP: Long-Tail Weight Distributions Solve the Dilemma. PLoS ONE 6(10): e25339. [doi:10.1371/journal.pone.0025339](https://doi.org/10.1371/journal.pone.0025339)
