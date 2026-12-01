# Four modes and three photons

Four bosonic modes carry a logical qubit in a three-photon sector. Let $`|3_j\rangle`$ denote three photons in one mode $`j`$, and let $`|1_T\rangle`$ denote one photon in each mode of a three-element subset $`T`$ of the four modes. Use

```math
|0_L\rangle=\frac12\sum_{j=1}^4|3_j\rangle,
\qquad
|1_L\rangle=\frac12\sum_{|T|=3}|1_T\rangle.
```

The codewords are orthonormal. When no photon is lost, the receiver inverts the encoding and accepts with certainty. The one-loss count also supports an exact decoder, even though the environment keeps the identity of the lost mode.

## The one-loss filter

Conditioned on one loss, the four Kraus operators are $`a_j/\sqrt3`$, where $`a_j`$ annihilates a photon in mode $`j`$. Their images of $`|0_L\rangle`$ are $`|2_j\rangle/2`$. Their images of $`|1_L\rangle`$ each have amplitude $`1/(2\sqrt3)`$ on the three distinct two-mode occupations that avoid mode $`j`$. The two families have disjoint occupations, so the synthesis Gram matrix has zero off-diagonal logical blocks. The diagonal blocks, in the lost-mode basis, are

```math
G_0=I_4/4,
\qquad
G_1=I_4/6+J_4/12,
```

where $`J_4`$ is the all-ones matrix. For $`G_1`$, each diagonal entry counts three common pairs and each off-diagonal entry counts one. If $`P`$ projects onto the normalized all-ones vector, the eigenvalues of $`G_1`$ are $`1/2`$ on $`P`$ and $`1/6`$ on $`I-P`$. The choice

```math
X=\tfrac14 P+\tfrac16(I-P)
```

lies below both blocks. The [exact Gram filter](channel.md#exact-decoder-for-a-fixed-loss-count) therefore accepts with conditional probability $`\operatorname{Tr}X=3/4`$. This is optimal for this encoder and count. For any feasible $`X`$, the inequality $`X\preceq G_0`$ bounds its trace on $`P`$ by $`1/4`$, while $`X\preceq G_1`$ bounds its trace on $`I-P`$ by $`3/6`$.

## All counts

When two photons are lost, the Kraus branch for losing both from mode $`j`$ maps $`|0_L\rangle`$ to a nonzero multiple of the one-photon state $`|1_j\rangle`$ and kills $`|1_L\rangle`$. For exact acceptance, every recovery–loss Kraus product must be a scalar identity. The branch that kills $`|1_L\rangle`$ can only give scalar zero, so every accepted recovery Kraus operator kills $`|1_j\rangle`$. This holds for all four modes, and the receiver's entire one-photon space is exhausted by these states. The two-loss count therefore has zero exact yield. The three-loss receiver is always in the vacuum and also has zero exact yield.

For this code the optimal total acceptance is

```math
p_{\rm acc}=\eta^3+\frac94\eta^2(1-\eta).
```

At $`\eta=3/4`$, this is $`189/256\approx0.7383`$, compared with $`27/64\approx0.4219`$ if the receiver accepted only the no-loss branch of this same encoder. All four modes and all three input photons are charged on every trial.
