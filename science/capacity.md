# Capacity and the finite-block Gaussian bound

Write $`\gamma=1-\eta`$. Let $`g(x)=(1+x)\log_2(1+x)-x\log_2x`$ and let $`h_2`$ be the binary entropy, using the continuous values at zero and one where needed. For bosonic pure loss under the hard input-energy cap $`nE`$, the exact heralded capacity is

```math
Q^{\rm ex}_{\rm bos}(\eta,E)=\max\{0,g(\eta E)-g(\gamma E)\}.
```

For qubit amplitude damping, the exact heralded capacity is

```math
Q^{\rm ex}_{\rm qubit}(\eta)=
\begin{cases}
\displaystyle\max_{0\le q\le 1/2}\left[h_2(\eta q)-h_2(\gamma q)\right],&\eta\gt 1/2,\\
0,&\eta\le 1/2.
\end{cases}
```

Both equal the ordinary unassisted quantum capacities under their respective physical constraints. For $`1/2\lt \eta\lt 1`$, the same proof gives a finite-block Gaussian achievable rate at any fixed rejection allowance $`0\lt \varepsilon\lt 1`$.

## From the Gram estimate to one encoder

Let $`D=\dim W_w`$, $`b_k=\dim B_{w-k}`$, and $`f_k=\dim F_k`$. In the bosonic model these are, respectively,

```math
\binom{n+w-1}{w},\qquad
\binom{n+w-k-1}{w-k},\qquad
\binom{n+k-1}{k}.
```

For qubits, they are $`\binom nw`$, $`\binom n{w-k}`$, and $`\binom nk`$. For a Gaussian coefficient matrix $`Z`$ of size $`D\times K`$, with independent standard complex normal entries, take $`S=Z^\dagger Z/D`$ and $`V=ZS^{-1/2}/\sqrt D`$. For $`K\le D`$, this is a Haar isometry with probability one. Let $`\widetilde T_k`$ be the synthesis matrix for the unnormalized code $`Z/\sqrt D`$. The conditional split is normalized as in the [channel model](channel.md), so

```math
\mathbb E\,\widetilde T_k^\dagger\widetilde T_k
   = \frac{1}{f_k}I_{Kf_k}.
```

The [Gram estimate](gram-bound.md) gives, for $`Kf_k\le b_k`$,

```math
\mathbb E\left\|f_k\widetilde T_k^\dagger\widetilde T_k-I\right\|
   \le C(n+1)\sqrt{\frac{Kf_k}{b_k}}.
```

Here $`w=O(n)`$, and the constant is uniform in $`k`$ at fixed $`E`$ for bosons. For qubits, use $`w\le n/2`$ and $`k\le w/2`$. The normalized synthesis is $`T_k=\widetilde T_k(S^{-1/2}\otimes I_{f_k})`$. Write $`\Delta_k=\|f_k\widetilde T_k^\dagger\widetilde T_k-I\|`$ and $`H=\max\{1,\|S\|\}`$. The scalar filter of [the channel model](channel.md#exact-decoder-for-a-fixed-loss-count) accepts with probability at least $`(1-\Delta_k)_+/H`$. Its rejection is therefore bounded by $`\Delta_k+H-1`$. At $`k=0`$, the Gram matrix in the estimate is $`S`$, so the normalization deficit has expectation at most $`C(n+1)\sqrt{K/D}`$. In either model, $`f_k/b_k`$ is nondecreasing for the counts considered and equals $`1/D`$ at $`k=0`$. Consequently,

```math
\mathbb E(1-p_k)\le 2C(n+1)\sqrt{\frac{Kf_k}{b_k}}.
```

This argument uses a single draw of $`V`$ for all counts. For a cutoff $`t`$, average the inequality over the actual binomial loss count and reject all $`k\gt t`$. Since $`b_t/f_t`$ is the smallest dimension ratio among the counts $`k\le t`$, there exists a fixed code with

```math
1-p_{\rm acc}\le
 \Pr(N\gt t)+2C(n+1)\sqrt{\frac{K f_t}{b_t}},
\qquad N\sim\mathrm{Bin}(w,\gamma),
\qquad K f_t\le b_t.
```

The receiver learns the count and then applies the corresponding filter. There is no loss-vector feedforward and no resampling the encoder.

## Achievable rates

For a fixed rejection allowance $`\varepsilon`$, set $`z=\Phi^{-1}(1-\varepsilon)`$, where $`\Phi`$ is the standard normal cumulative distribution function, and let

```math
t=\left\lceil w\gamma+\sqrt{w\gamma\eta}\,z\right\rceil+A,
\qquad
K=\left\lfloor\frac{b_t}{f_t}(n+1)^{-6}\right\rfloor.
```

A fixed nonnegative integer $`A`$ is enough to make the total rejection at most $`\varepsilon`$ for all sufficiently large $`n`$. In fact, when $`w`$ grows linearly with $`n`$, Berry–Esseen bounds the binomial tail by the corresponding normal tail plus $`O(n^{-1/2})`$. Increasing $`A`$ lowers that normal tail by $`A\phi(z)/\sqrt{w\gamma\eta}+O(n^{-1})`$, where $`\phi`$ is the normal density. The filter contributes only $`O(n^{-2})`$ to expected rejection. For qubits and $`\gamma\lt 1/2`$, this cutoff lies below $`w/2`$ for sufficiently large $`n`$.

For bosons, set $`w=\lfloor nE\rfloor`$. Stirling's formula gives the log dimension ratio as $`n[g((w-t)/n)-g(t/n)]+O(\log n)`$. Taylor expanding as $`t`$ varies about $`w\gamma`$ yields

```math
\log_2 K\ge n[g(\eta E)-g(\gamma E)]
  +\sqrt{nV_{\rm bos}}\,\Phi^{-1}(\varepsilon)-O(\log n),
```
```math
V_{\rm bos}
  =E\gamma\eta\,[g'(\eta E)+g'(\gamma E)]^2,
\qquad
g'(x)=\log_2(1+1/x).
```

For qubits, use $`w=\lfloor nq\rfloor`$ at any fixed $`0\lt q\le 1/2`$. The log dimension ratio is $`n[h_2((w-t)/n)-h_2(t/n)]+O(\log n)`$ and the same expansion gives

```math
\log_2 K\ge n[h_2(\eta q)-h_2(\gamma q)]
  +\sqrt{nV_{\rm qubit}(q)}\,\Phi^{-1}(\varepsilon)-O(\log n),
```
```math
V_{\rm qubit}(q)
  =q\gamma\eta\,[h_2'(\eta q)+h_2'(\gamma q)]^2,
\qquad
h_2'(x)=\log_2((1-x)/x).
```

The two coefficients describe finite-block achievability with fixed composition. A [sharper singular-value estimate](bounded-backoff.md) reduces the achievable backoff in both formulas from logarithmic to bounded. An all-code second-order converse would be needed to identify the optimal dispersion.

To obtain a sequence with rejection tending to zero, choose a cutoff a fixed small linear distance above the mean. Choose that distance small enough for the target rate to stay strictly below $`n^{-1}\log_2(b_t/f_t)`$. Then the binomial upper tail and the filter deficit both tend to zero exponentially. The first-order rates follow by sending the distance to zero in the achievable-rate bound.

## Capacity converse and endpoints

Replace each rejection with a fixed logical output. The resulting trace-preserving decoder has entanglement fidelity at least $`p_{\rm acc}`$. Any rate achieved with vanishing rejection is therefore a rate for ordinary unassisted quantum communication. For bosons, the hard cap implies the average energy bound used in [Wilde, Hayden, and Guha](https://arxiv.org/abs/1105.0119) and [Wilde and Qi](https://arxiv.org/abs/1609.01997). This gives the stated upper bound. For qubits, the [amplitude-damping capacity](https://doi.org/10.1103/PhysRevA.71.032314) optimizes the same coherent-information expression over $`0\le q\le1`$ in the degradable regime.

The qubit maximizer belongs to $`[0,1/2]`$. Indeed, for $`1/2\lt \eta\lt 1`$ the coherent-information expression is strictly concave on the open interval. Its derivative at $`q=1/2`$, multiplied by $`\ln 2`$, is $`f(\eta)-f(\gamma)`$ for $`f(x)=x\ln((2-x)/x)`$. The difference $`f(x)-f(1-x)`$ vanishes at $`x=0`$ and $`x=1/2`$, and is strictly concave between them. To see this, use $`f''(x)=-4/[x(2-x)^2]`$ and $`x(2-x)^2-(1-x)(1+x)^2=(2x-1)(x^2-x+1)`$. The derivative at $`q=1/2`$ is then negative.

At $`\eta\le 1/2`$ both channels are antidegradable and their ordinary quantum capacities vanish. At $`\eta=1`$ the noise is absent. The bosonic input sector of weight $`\lfloor nE\rfloor`$ itself attains $`g(E)`$ asymptotically with zero rejection. The qubit sector of weight $`\lfloor n/2\rfloor`$ achieves one qubit per carrier asymptotically, also with zero rejection.

The decoder for each fixed count is independent of $`\eta`$. In particular, for an unknown transmissivity constant over the block and confined to $`[\eta_0,1]`$ with $`\eta_0\gt 1/2`$, a cutoff selected at $`\eta_0`$ controls the upper tail uniformly. To control the filter contribution uniformly, sum its expected rejection over $`k\le t`$ before picking the code. This incurs at most $`t+1=O(n)`$ times the preceding expectation bound and can be absorbed by the polynomial backoff. The worst-channel upper bound follows by setting $`\eta=\eta_0`$.
