# Exact Heralded Loss Capacity

**Can a lossy channel carry quantum information at its ordinary capacity if every accepted block must be recovered exactly?** For qubit amplitude damping and bosonic vacuum loss, the answer is yes. At any rate below the ordinary capacity, the receiver can recover the logical state and its entanglement with an external reference exactly on acceptance, with rejection tending to zero.

Encode into a fixed total excitation sector. At the output, measure the total number of surviving excitations and apply a joint filter for that count. The receiver has no access to the environment or to the positions at which excitations were lost. The filter succeeds because a random code makes the matrix of unresolved loss patterns nearly isometric when the output sector is sufficiently larger than the logical and loss spaces combined.

| Channel | Exact heralded capacity for transmissivity above one half |
| --- | --- |
| Qubit amplitude damping | Maximum of the binary entropy difference at the surviving and lost excitation densities |
| Bosonic vacuum loss | Difference of the thermal entropies at the surviving and lost photon densities, under a hard total input photon cap |

[Capacity formulas and proof](science/capacity.md) · [Channel and recovery instrument](science/channel.md)

In a four-mode, three-photon example, the receiver accepts **75% of one-loss events** and every no-loss event. At transmissivity 3/4, the resulting exact success probability is **189/256**. [Worked example](science/examples.md)

For nonzero vacuum loss, no finite-block code under a hard excitation cap can make exact success certain. Even arbitrarily weak unobserved thermal noise forces exact success to zero for a nontrivial logical system. [Proofs and scope](science/limits.md)

## Read the science

| Question | Account |
| --- | --- |
| What does the decoder measure and guarantee? | [Channel model and exact filter](science/channel.md) |
| Why can a filter handle different loss patterns using the same code? | [Structured Gram bound](science/gram-bound.md) |
| How does sector recovery reach capacity? | [Capacity and achievable Gaussian term](science/capacity.md) |
| When does exact recovery fail? | [Vacuum and thermal limits](science/limits.md) |
| Which ingredients are inherited? | [Related work](references/RELATED_WORK.md) |

## Learn and reproduce

The educational anchor is John Preskill’s *Quantum Shannon Theory*, updated June 2025. The [reading bridge](learning/ANCHOR_BRIDGE.md) connects coherent information and decoupling to the exact recovery condition. The [30 milestones](learning/MILESTONES.md) follow the proof from the channel dilation through the capacity result, and the [worked example](science/examples.md) makes the unresolved loss patterns explicit. [Reading guide](llms.txt)

Run the finite checks from the repository root:

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/check_science.py
python3 verification/check_docs.py
```

The [verification notes](verification/README.md) describe the matrix identities and finite recovery examples checked by the suite.

## Scope

The channel uses are independent, the receiver holds the success flag, and all trials count toward the rate. The Shannon-rate result allows unrestricted ideal joint encoding and recovery. The achievable Gaussian term has [bounded backoff](science/bounded-backoff.md). Optimality at that order and the cost of implementing the filters remain open.

## Purpose and contact

This repository records the science and supports self-directed study. For discussion or potential collaboration, contact [Ruge Lin](mailto:gogoko699@gmail.com).
