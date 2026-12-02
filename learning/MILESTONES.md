# Milestones

The ten preliminaries establish the channel and recovery language. The twenty subsequent milestones follow the construction, its converse and the noise limits. Use the [anchor bridge](ANCHOR_BRIDGE.md) for the ordinary quantum-capacity background.

## Preliminaries

| No. | Central question | Understanding target and connection | Earlier milestones | Source |
| ---: | --- | --- | --- | --- |
| 1 | What must a quantum code preserve? | Explain reference entanglement and why testing only basis inputs misses loss of coherence. | — | [Channel](../science/channel.md) |
| 2 | How can a decoder sometimes fail honestly? | Interpret a trace-nonincreasing map and its completion to an instrument. | 1 | [Channel](../science/channel.md) |
| 3 | What makes a heralded map exact? | Connect a scalar logical identity to state-independent success and a rank-one Choi matrix. | 1, 2 | [Channel](../science/channel.md) |
| 4 | Where does lost quantum information go? | Use a receiver–environment dilation and recover the Kraus description by tracing the environment. | 1 | [Preskill bridge](ANCHOR_BRIDGE.md) |
| 5 | What does one vacuum-loss use do? | Read the qubit and bosonic loss amplitudes in the occupation basis. | 4 | [Channel](../science/channel.md) |
| 6 | What is a hard excitation cap? | Distinguish support on a total-energy sector from a bound on mean energy. | 5 | [Channel](../science/channel.md) |
| 7 | Why do two sector dimensions matter? | Count binary and bosonic occupation strings and identify the receiver and environment sizes. | 5, 6 | [Channel](../science/channel.md) |
| 8 | What does a small singular value cost? | Connect the minimum singular value to a contraction that acts as a scaled inverse on every column. | 2, 3 | [Channel](../science/channel.md) |
| 9 | What rate should exact recovery be compared with? | Identify ordinary capacity, coherent information and the degradability threshold. | 1, 4 | [Preskill bridge](ANCHOR_BRIDGE.md) |
| 10 | How does a count threshold affect a rate? | Use entropy estimates, binomial tails and the fixed-error normal quantile. | 7, 9 | [Capacity](../science/capacity.md) |

## Construction and limits

| No. | Central question | Understanding target and connection | Earlier milestones | Source |
| ---: | --- | --- | --- | --- |
| 11 | Why fix the input weight? | Show that the surviving count determines the number lost without measuring which excitations survived. | 5, 6 | [Channel](../science/channel.md) |
| 12 | Why is the loss count input independent? | Use Vandermonde's identity to derive the binomial law across every input in the sector. | 5, 7, 11 | [Channel](../science/channel.md) |
| 13 | How are the unresolved losses assembled? | Build the receiver-by-logical-and-loss matrix from one isometric encoder. | 4, 7, 11 | [Channel](../science/channel.md) |
| 14 | What information must the accepted filter erase? | Explain why every loss Kraus map needs the same logical action and may leave a distinct private syndrome. | 3, 8, 13 | [Channel](../science/channel.md) |
| 15 | Why can real loss patterns share code amplitudes? | Locate the repeated input occupation in different receiver–loss pairs and explain why an independent-matrix argument fails. | 11, 13 | [Gram bound](../science/gram-bound.md) |
| 16 | What is isotropic about the random code? | Derive the two first covariance sums from uniform marginals of the split map. | 7, 13, 15 | [Gram bound](../science/gram-bound.md) |
| 17 | How does Gaussian decoupling help? | Change from a centered quadratic matrix to a product of independent Gaussian matrices. | 15, 16 | [Gram bound](../science/gram-bound.md) |
| 18 | Where does a second covariance appear? | Track both rectangular variance terms after conditioning on one Gaussian matrix. | 16, 17 | [Gram bound](../science/gram-bound.md) |
| 19 | Why is the crossed term bounded? | Follow the tensor swap of the two environment indices and bound the resulting operator norm. | 13, 18 | [Gram bound](../science/gram-bound.md) |
| 20 | How is the Gaussian encoder normalized? | Whiten the logical Gram matrix while retaining the estimate for each loss sector. | 8, 16, 19 | [Gram bound](../science/gram-bound.md) |
| 21 | Why does the decoder keep most low-loss blocks? | Bound the success deficit using the sector dimension ratio and the smallest singular value. | 14, 19, 20 | [Capacity](../science/capacity.md) |
| 22 | Why is one encoder sufficient? | Average the loss-conditioned rejection over a common random encoder and choose a single realization. | 12, 20, 21 | [Capacity](../science/capacity.md) |
| 23 | How does the qubit rate appear? | Convert binary sector sizes into entropy differences and locate a capacity-maximizing weight. | 9, 10, 22 | [Capacity](../science/capacity.md) |
| 24 | How does the bosonic rate appear? | Convert bosonic occupation counts into thermal entropies at the two output energy densities. | 6, 9, 10, 22 | [Capacity](../science/capacity.md) |
| 25 | Why can heralding not raise this capacity? | Complete the failure branch and apply the ordinary quantum-capacity converse as acceptance tends to one. | 2, 9, 22 | [Capacity](../science/capacity.md) |
| 26 | What controls the finite-block Gaussian term? | Differentiate the dimension ratio at the binomial mean and interpret the resulting variance. | 10, 12, 23, 24 | [Capacity](../science/capacity.md) |
| 27 | Can a small code accept a known number of unresolved losses? | Compute the two one-loss Gram blocks and their common positive minorant for four modes. | 13, 14, 21 | [Worked example](../science/examples.md) |
| 28 | Why can vacuum loss never give certain exact success? | Use the highest occupied sector to identify an all-loss rank-one map and a nonzero vacuum rejection floor. | 3, 5, 6 | [Limits](../science/limits.md) |
| 29 | What changes when thermal noise is unobserved? | Relate the full support of the noise operators to the impossibility of an accepted identity map. | 3, 4, 28 | [Limits](../science/limits.md) |
| 30 | How does limiting yield set the weak-thermal-error exponent? | Compute the allowed vacuum erasure patterns for an exponent, detect lower-weight survivor errors, and use two Bell tests to prove the matching limitation. Explain the fixed-code limit alongside the vacuum capacity result. | 3, 5, 25, 29 | [Thermal yield](../science/thermal-yield.md), [Capacity](../science/capacity.md) |
