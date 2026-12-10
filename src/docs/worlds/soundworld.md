---
title: Sound World
layout: default
parent: Worlds
has_children: false
nav_order: 100
published: false
---

# Sound World

Sound World is an experimental component that plays tones in response to [couplings](../workspace/couplings), to sonify network activity or give simple auditory feedback. Create it with `Insert > New world > Sound World`{: .ui} or the world button in the toolbar.

It has one sound generator, a beeper that plays sine wave tones.

## Properties

- **Duration**: Length of each beep in seconds
- **Max duration**: Longest allowed beep
- **Frequency**: Pitch of the tone in Hz
- **Volume**: Between 0 (silent) and 1

## Couplings

Each consumer plays a beep when it receives a value:

- **playBeepAtVolume**: At the received volume, between 0 and 1
- **playBeepAtFrequency**: At the received frequency
- **playBeepForDuration**: For the received number of seconds

For example, coupling a neuron to frequency gives a pitch that follows its activation. A beep sounds on every update, so use an [On change](../workspace/transforms) transform to beep only when the value changes.
