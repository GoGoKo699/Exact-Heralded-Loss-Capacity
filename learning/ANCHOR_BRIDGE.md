# Reading bridge to Preskill’s Quantum Shannon Theory

The selected anchor is John Preskill, *Quantum Information*, Chapter 10, **Quantum Shannon Theory**, updated June 2025. Start with the author’s Caltech copy. [Chapter PDF](https://www.preskill.caltech.edu/ph219/chap10_6A_2025.pdf)

| Chapter section | Understanding target | Project use |
| --- | --- | --- |
| §10.1.1, Shannon entropy and data compression | Recognize why logarithmic binomial counts give a binary entropy. | [Sector dimensions and rates](../science/capacity.md) |
| §10.7.1, Coherent information and the quantum channel capacity | Purify the input and track correlations with the receiver and environment. | [Converse by completing the decoder](../science/capacity.md) |
| §10.7.2, The decoupling principle | Explain how a receiver can recover when the environment has lost its correlation with the reference. | [Reference-stable exact recovery](../science/channel.md) |
| §10.7.3, Degradable channels | Explain why loss beyond half makes the unassisted capacity zero. | [Capacity at and below the threshold](../science/capacity.md) |
| §10.7.4, Capacity of the depolarizing channel | Express a maximally mixed replacement as a uniform Pauli operation, and identify its Bell-state signature. | [One dual rail and the thermal converse](../science/thermal-yield.md#one-dual-rail) |

Preskill’s channel isometry maps an input into the receiver and an environment. Here, measuring the receiver’s total excitation identifies a block of that isometry. The environment in this block records a possible lost occupation and is inaccessible. Its dimension still matters because the decoder must separate all the Kraus columns well enough to undo the channel on acceptance.

First follow the exact-recovery discussion in §10.7.2 for a pure joint state of reference, receiver and environment. Then compare that factorization with the decoder in the [channel account](../science/channel.md). In the accepted branch, the filter makes every physical loss Kraus operator proportional to the same logical identity. Tracing the private decoder register therefore preserves every logical input, including the reference. The branch is exact at finite blocklength. Its probability, controlled by the smallest singular value, is where the approximation enters.

The chapter explains the ordinary capacity benchmark and the role of decoupling. The [structured Gram bound](../science/gram-bound.md) supplies the additional matrix estimate needed for exact acceptance when loss locations are hidden. For a finite calculation, work through the [four-mode example](../science/examples.md) before going to the [milestone map](MILESTONES.md).

For the thermal result, use the depolarizing-channel discussion in §10.7.4 to rewrite the one-photon replacement branch in Pauli form. Then compare the clean and logical-Pauli branches on a maximally entangled input. Their perfect-output tests are orthogonal, which makes the accepted logical error unavoidable when both physical branches reach the same receiver. [Thermal converse](../science/thermal-yield.md#converse-for-arbitrary-receivers)
