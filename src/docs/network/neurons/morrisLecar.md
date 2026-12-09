---
title: Morris Lecar
layout: default
grand_parent: Networks
parent: Neurons
has_children: false
---

# Morris-Lecar Neuron

The [Morris-Lecar](https://en.wikipedia.org/wiki/Morris%E2%80%93Lecar_model) model (see also [Scholarpedia](http://www.scholarpedia.org/article/Morris-Lecar_model)) is a two-variable neuron model based on calcium and potassium conductances. It simplifies [Hodgkin-Huxley](hodgkinHuxley) dynamics by leaving out the sodium channels, since potassium and calcium capture many of the core dynamics. In the family tree of two-variable models, Hodgkin-Huxley came first, then [FitzHugh-Nagumo](fitzhughNagumo), then Morris-Lecar.

Activation is the membrane potential. The parameters are described below, but it may help to simply think of them as the parameters of a complex dynamical system. Similar parameters are described in more detail on the [AdEx](adaptiveExIntegAndFire) page.

The model tracks the membrane voltage $$V$$ and a potassium gating variable $$w_K$$, the fraction of potassium channels open:

$$
\begin{align*}
C \frac{dV}{dt} &= I_{bg} + I_{syn} + I_{noise} - I_{ion} \\[2mm]
\frac{dw_K}{dt} &= \phi \, \lambda(V) \left(K_{\infty}(V) - w_K\right)
\end{align*}
$$

The ionic current is the sum of calcium, potassium, and leak currents, each pulling the voltage toward its own equilibrium potential:

$$
\begin{align*}
I_{ion} &= I_{Ca} + I_K + I_L \\[2mm]
I_{Ca} &= g_{Ca} \, m_{\infty}(V) (V - V_{Ca}) \\[2mm]
I_K &= g_K \, w_K (V - V_K) \\[2mm]
I_L &= g_L (V - V_L)
\end{align*}
$$

Calcium channels open at once as the voltage rises, to the level $$m_{\infty}(V)$$. Potassium channels move more slowly toward their own level $$K_{\infty}(V)$$, at a rate set by $$\lambda(V)$$:

$$
\begin{align*}
m_{\infty}(V) &= \tfrac{1}{2}\left(1 + \tanh\frac{V - V_{m1}}{V_{m2}}\right) \\[2mm]
K_{\infty}(V) &= \tfrac{1}{2}\left(1 + \tanh\frac{V - V_{w1}}{V_{w2}}\right) \\[2mm]
\lambda(V) &= \cosh\frac{V - V_{w1}}{2V_{w2}}
\end{align*}
$$

A spike is recorded when the voltage exceeds the threshold.

## Parameters

**Ion properties**
- **Ca²⁺ conductance (µS/cm²)**: Maximal calcium conductance.
- **K⁺ conductance (µS/cm²)**: Maximal potassium conductance.
- **Leak conductance (µS/cm²)**: Maximal leak conductance.
- **Ca²⁺ equilibrium (mV)**: Reversal potential for calcium current.
- **K⁺ equilibrium (mV)**: Reversal potential for potassium current.
- **Leak equilibrium (mV)**: Reversal potential for leak current.

**Membrane properties**
- **Capacitance (µF/cm²)**: Affects the rate of membrane voltage change.
- **Voltage Const. 1, 2**: Shape the voltage dependence of calcium activation.
- **Threshold (mV)**: Spike occurs when voltage exceeds this threshold.
- **Background current (nA)**: Constant applied input current.

**Potassium Constants**
- **K⁺ Const. 1, 2**: Shape the voltage dependence of potassium gating.
- **K⁺ φ**: Time constant for potassium gating variable dynamics.

For all other parameters, see [common neuron properties](/docs/network/neurons/index#common-neuron-properties)


