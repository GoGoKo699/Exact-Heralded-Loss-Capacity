# Loss channel and exact accepted recovery

Alice encodes an unknown state in a logical space of dimension $`K`$ into $`n`$ carriers. The state can be entangled with a reference that neither Alice nor Bob can access. The carriers are either bosonic modes subject to independent vacuum pure loss or qubits subject to independent zero-temperature amplitude damping. Every carrier has the same transmissivity $`\eta`$. Each counts as one channel use, regardless of whether the receiver accepts. The environment is inaccessible. There is no preshared entanglement, feedback, or other channel assistance.

For bosonic modes, the code has exactly $`w=\lfloor nE\rfloor`$ input photons for a fixed budget $`E>0`$. Every input, including every superposition in the code, therefore obeys the hard total photon bound $`nE`$. For qubits the code has Hamming weight $`w`$, which is a free code-design parameter. The encoders are isometries into these fixed-excitation sectors. Bob may act jointly on the received carriers.

Bob's decoder is an instrument with a quantum output and a classical accept or reject flag. Its accepted operation $`\mathcal R_{\rm acc}`$ must satisfy

```math
\mathcal R_{\rm acc}\circ\mathcal N_\eta^{\otimes n}\circ\mathcal V
   = p_{\rm acc}\,\mathrm{id}_K,
\qquad \mathcal V(\rho)=V\rho V^\dagger.
```

This is an equality of linear maps. The acceptance probability is independent of the logical state, and extending the equality by the identity on a reference preserves all logical correlations on accepted trials. The probability of rejection is charged across all trials. The exact heralded capacity is the supremum of asymptotic rates $`n^{-1}\log_2 K`$ for which the rejection probability tends to zero.

## What the receiver can observe

For a single bosonic mode, the beam-splitter isometry with a vacuum environment maps $`|u\rangle`$ to

```math
\sum_{s=0}^{u}\sqrt{\binom{u}{s}}\,
  \eta^{(u-s)/2}(1-\eta)^{s/2}
  |u-s\rangle_B|s\rangle_F.
```

The qubit amplitude-damping isometry is this same formula restricted to $`u\in\{0,1\}`$. For $`n`$ carriers, write $`\mathbf u`$ for an input occupation vector of total weight $`w`$, $`\mathbf t`$ for the receiver vector, and $`\mathbf s`$ for the lost vector. They obey $`\mathbf u=\mathbf t+\mathbf s`$. The receiver observes only $`k=w-|\mathbf t|`$ by measuring total output excitation number. The detailed loss vector $`\mathbf s`$, with $`|\mathbf s|=k`$, stays in the environment. The requisite loss-count sectors are already incoherent at the receiver, since their environment states have different total excitation numbers.

The probability of observing $`k`$ is binomial and is independent of the input:

```math
\pi_k=\binom{w}{k}\eta^{w-k}(1-\eta)^k.
```

In fact, the coefficient at fixed $`k`$ separates into a common transmissivity amplitude and a normalized split isometry. Let $`W_w`$, $`B_{w-k}`$, and $`F_k`$ denote the input, receiver, and environment occupation spaces. With $`r_k=\binom wk`$, the normalized isometry is

```math
J_k|\mathbf u\rangle
 =
 \frac{1}{\sqrt{r_k}}
 \sum_{\substack{\mathbf t+\mathbf s=\mathbf u\\|\mathbf s|=k}}
 \sqrt{\prod_i\binom{u_i}{s_i}},
 |\mathbf t\rangle_B|\mathbf s\rangle_F.
```

For each input basis vector, the squares sum to one by the binomial theorem. Distinct input vectors have disjoint supports in the joint basis. Thus $`J_k^\dagger J_k=I`$ and the conditional channel at loss count $`k`$ is $`\rho\mapsto\operatorname{Tr}_F(J_k\rho J_k^\dagger)`$. Both this channel and the decoder described below are independent of $`\eta`$.

## Exact decoder for a fixed loss count

For a code isometry $`V`$, define the synthesis matrix $`T_k\colon\mathbb C^K\otimes F_k\to B_{w-k}`$ by arranging the conditional Kraus operators in columns:

```math
T_k(|a\rangle\otimes|\mathbf s\rangle)
   =(I_B\otimes\langle\mathbf s|)J_kV|a\rangle .
```

When $`T_k`$ has full column rank, let $`\lambda_k`$ be the smallest eigenvalue of $`T_k^\dagger T_k`$. The linear filter $`\sqrt{\lambda_k}\,T_k^+`$, using the Moore–Penrose inverse, is a contraction. On the columns of $`T_k`$ its action is exactly $`\sqrt{\lambda_k}I`$. Its accepted output retains the logical register and discards the $`F_k`$ register, so the conditional accepted channel is $`\dim(F_k)\lambda_k\,\mathrm{id}_K`$. The complementary measurement effect completes the instrument. If the matrix is singular, this scalar prescription rejects the entire count. More general filters can accept some singular blocks.

More precisely, a positive operator $`X`$ on $`F_k`$ is feasible if and only if

```math
I_K\otimes X\preceq T_k^\dagger T_k.
```

The contraction $`(I_K\otimes\sqrt X)T_k^+`$ gives acceptance $`\operatorname{Tr}X`$. The inequality implies that $`I_K\otimes\sqrt X`$ vanishes on the kernel of $`T_k`$, so the filter has the required action even for singular $`T_k`$. For necessity, write the accepted recovery in Kraus form. The accepted logical Choi matrix has rank one whenever its probability is positive. Each composite of a recovery Kraus operator and a conditional loss Kraus operator must therefore be a scalar multiple of the logical identity. Stacking the recovery Kraus operators gives a contraction, and the Gram matrix of the scalar multiples is $`X`$. This proves the inequality and identifies its trace with the probability. The criterion is a form of [probabilistic quantum error correction](https://arxiv.org/abs/2206.05232) used previously for [covariant erasure recovery](https://github.com/GoGoKo699/Covariant-Erasure-Yield/blob/main/science/exact_recovery.md).

A code can choose an exact filter at each count and reject all other counts. Its total acceptance is $`\sum_k\pi_k p_k`$, where $`p_k`$ is the conditional acceptance. Even if a receiver starts with a single operation acting across all counts, exactness implies that each count's accepted channel is a nonnegative multiple of the identity. Their positive Choi matrices add to a rank-one matrix. This permits optimizing or analyzing each count independently for a fixed encoder.

The [Gram estimate](gram-bound.md) controls how much probability the scalar filter recovers. The [capacity proof](capacity.md) selects a fixed encoder and count cutoff. The Haar encoder and collective filter are specified as finite-dimensional operations on the corresponding sectors. Their circuit complexity and robustness to imperfect synthesis remain open. The [limits](limits.md) explain what changes with an unobserved thermal environment.
