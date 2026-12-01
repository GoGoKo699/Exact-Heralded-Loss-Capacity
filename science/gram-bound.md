# Gram concentration for a constant-excitation code

The decoder must separate the logical input from all possible patterns of lost excitations. A Gaussian encoder gives a matrix whose columns describe those patterns. Its entries are dependent because each encoder coefficient occurs in every way of splitting its input occupation. The bound below controls the smallest singular value despite these repetitions, for qubit amplitude damping and bosonic pure loss.

## The two loss splitters

Let $`w`$ be the total excitation count of the input across $`n`$ carriers, and let $`k`$ be the loss count. Write $`\mathcal U`$, $`\mathcal T`$, and $`\mathcal S`$ for the basis occupations with counts $`w`$, $`w-k`$, and $`k`$, respectively. Their sizes are $`D`$, $`b`$, and $`e`$. For each input occupation $`U`$, the real matrix $`L_U`$ has entries $`L_U[T,S]`$ with $`T\in\mathcal T`$ and $`S\in\mathcal S`$. The common attenuation factor in a loss sector is left outside the splitter.

For qubits, occupations are subsets of $`[n]`$, with $`0\le k\le w\le n`$. The rule is $`L_U[T,S]=\mathbf 1\{U=T\sqcup S\}`$, where $`\sqcup`$ denotes disjoint union. For bosons, occupations are nonnegative integer vectors, and $`|S|=\sum_i S_i`$ denotes total occupation. The beamsplitter amplitudes give the weighted rule

```math
L_U[T,S]=\mathbf 1\{U=T+S\}\sqrt{\prod_{i=1}^n\binom{U_i}{S_i}} .
```

In either case each $`L_U`$ has at most one nonzero entry in each row and column. This ensures both covariance sums below are diagonal. The map $`J:\mathbb C^{\mathcal U}\to\mathbb C^{\mathcal T}\otimes\mathbb C^{\mathcal S}`$ formed from the same entries, $`J_{(T,S),U}=L_U[T,S]`$, has disjoint column supports. Counting splits of each input gives $`J^\dagger J=BI`$ with $`B=\binom wk`$ for both models. For bosons this count uses $`\sum_{|S|=k}\prod_i\binom{U_i}{S_i}=\binom wk`$.

## The Gaussian matrix and its covariance

Let $`G`$ be the $`D\times K`$ matrix of independent standard complex Gaussian entries $`g_{a,U}`$, normalized by $`\mathbb E|g_{a,U}|^2=1`$, with $`1\le K\le D`$. The loss matrix and its deterministic coefficient matrices are

```math
M_k(G)[T,(a,S)]=\sum_{U\in\mathcal U}g_{a,U}L_U[T,S],
\qquad A_{a,U}=\langle a|\otimes L_U.
```

Thus $`M_k(G)=\sum_i g_iA_i`$ for $`i=(a,U)`$. Let $`r_1`$ and $`r_2`$ denote the common diagonal values in the two covariance sums.

```math
\sum_i A_i^\dagger A_i=r_1 I,
\qquad
\sum_i A_i A_i^\dagger=r_2 I.
```

For qubits $`r_1=\binom{n-k}{w-k}`$ and $`r_2=K\binom{n-w+k}{k}`$ by counting disjoint sets. For bosons, a fixed $`S`$ has the diagonal entry

```math
\sum_{|T|=w-k}\prod_{i=1}^n\binom{T_i+S_i}{S_i}
=[z^{w-k}](1-z)^{-n-k}=\binom{n+w-1}{w-k}.
```

The same coefficient extraction with $`T`$ fixed gives $`r_2=K\binom{n+w-1}{k}`$. Taking traces and using $`\mathrm{Tr}(J^\dagger J)=DB`$ now gives

```math
e r_1=D B,
\qquad b r_2=K D B,
\qquad \frac{r_2}{r_1}=\frac{Ke}{b},
\qquad \frac{B}{r_1}=\frac{e}{D}.
```

The displayed binomial formulas give $`B\le r_1`$ and $`B\le r_2`$ for the qubit construction when $`w\le n/2`$ and for the bosonic construction at any count. The covariance term $`B`$ measures how often each Gaussian coefficient is repeated with its splitter weights.

## Gram concentration

For qubits the following bound holds with a universal constant $`C`$. For bosons it holds with a constant depending at most on the fixed hard photon cap $`w\le En`$. All norms are operator norms.

```math
\mathbb E\big\|M_k(G)^\dagger M_k(G)-r_1 I\big\|
\le C(n+1)\max\{\sqrt{r_1r_2},\,r_2,\,B\}.
```

When $`r_2\le r_1`$ and $`B\le r_1,r_2`$, this yields $`\mathbb E\|M_k(G)^\dagger M_k(G)/r_1-I\|\le C(n+1)\sqrt{Ke/b}`$. In particular, the dimension ratio controls near-isometry even with the repeated, weighted Gaussian entries.

### Rectangular Gaussian series

For a $`p\times q`$ series $`Z=\sum_j g_j C_j`$ with independent standard complex Gaussian coefficients, the Gaussian norm bound reads

```math
\mathbb E\|Z\|
\le C_0\sqrt{\log(2(p+q))}
\max\left\{
\left\|\sum_j C_j^\dagger C_j\right\|^{1/2},
\left\|\sum_j C_j C_j^\dagger\right\|^{1/2}
\right\}.
```

To obtain it from the real Hermitian Gaussian series bound, apply that bound to the Hermitian dilation of $`Z`$. Each $`g_j`$ contributes two independent real coefficients at scale $`1/\sqrt 2`$, multiplying the dilations of $`C_j`$ and $`iC_j`$. Their squared dilations give the same two covariance blocks. Integrating the tail yields the displayed expectation. See [Tropp, Theorem 4.1](https://tropp.caltech.edu/papers/Tro11-User-Friendly-preprint.pdf).

### Decoupling the Gram matrix

Let $`M=M_k(G)`$ and let $`N`$ be independent with the same law. Jensen's inequality first replaces $`r_1I`$ by $`N^\dagger N`$ inside the expected norm. The matrices $`X=(M+N)/\sqrt 2`$ and $`Y=(M-N)/\sqrt 2`$ are independent because their Gaussian coefficients are related by an orthogonal transformation. The difference of the two Gram matrices is $`X^\dagger Y+Y^\dagger X`$, so

```math
\mathbb E\|M^\dagger M-r_1I\|
\le 2\,\mathbb E\|X^\dagger Y\|.
```

Condition on $`X`$. The coefficient matrices of the Gaussian series $`X^\dagger Y`$ are $`X^\dagger A_i`$. One covariance is $`r_2 X^\dagger X`$. The other is $`V(X)^\dagger V(X)`$, where $`V(X)`$ is the vertical stack of the blocks $`X^\dagger A_i`$. One application of the rectangular bound gives

```math
\mathbb E\|X^\dagger Y\|
\le C_1\sqrt{n+1}\left(\sqrt{r_2}\,\mathbb E\|X\|
+\mathbb E\|V(X)\|\right).
```

The dimensions here and below are exponential at most in $`n`$. For qubits each occupation space has dimension at most $`2^n`$. For bosons and $`j\le w\le En`$, the count-$`j`$ space has dimension $`\binom{n+j-1}{j}\le 2^{(1+E)n}`$. The logical dimension $`K`$ is at most $`D`$, and the stacked matrices use only products of these dimensions. Applying the same Gaussian bound to $`X`$ itself bounds its contribution by $`C_2\sqrt{n+1}\max\{\sqrt{r_1r_2},r_2\}`$ inside the parentheses.

### The covariance of the stacked matrix

Write $`X=\sum_j x_j A_j`$. The conjugates $`\bar x_j`$ are again independent standard complex Gaussians. In the expansion $`V(X)=\sum_j\bar x_j D_j`$, the $`i`$th block of $`D_j`$ is $`A_j^\dagger A_i`$. Its right covariance is

```math
\sum_j D_j^\dagger D_j
=\sum_i A_i^\dagger\left(\sum_j A_j A_j^\dagger\right)A_i
=r_1r_2 I.
```

The $`(i,h)`$ block of the left covariance is $`\sum_j A_j^\dagger A_i A_h^\dagger A_j`$. For $`i=(a,U)`$, $`h=(c,V)`$, and $`j=(\beta,W)`$, the tensor factorization above gives

```math
A_j^\dagger A_i A_h^\dagger A_j
=\mathbf 1\{a=c\}\,
|\beta\rangle\langle\beta|\otimes L_W^\dagger L_U L_V^\dagger L_W .
```

Thus the left covariance preserves both logical labels $`a`$ and $`\beta`$. For each fixed pair of labels, its block on $`\mathbb C^{\mathcal U}\otimes\mathbb C^{\mathcal S}`$ is the same operator $`\mathcal H`$. Let $`P`$ swap the two loss registers in $`\mathbb C^{\mathcal T}\otimes\mathbb C^{\mathcal S}\otimes\mathbb C^{\mathcal S}`$. Then

```math
\mathcal H=(J^\dagger\otimes I)P^\dagger
\big[(JJ^\dagger)\otimes I\big]P(J\otimes I).
```

Indeed, the matrix element from $`(V,R)`$ to $`(U,S)`$ of the right side is

```math
\sum_{T,T',L,W}
L_U[T,L]\,L_W[T,S]\,L_W[T',R]\,L_V[T',L].
```

Since the splitter is real, this is exactly the matrix element of $`\sum_W L_W^\dagger L_U L_V^\dagger L_W`$ from $`R`$ to $`S`$. This factorization gives $`\|\mathcal H\|\le\|J\|^4=B^2`$ and applies to the weighted bosonic amplitudes as well as the unit-weight qubit splitter.

Applying the rectangular bound to $`V(X)`$ now gives

```math
\mathbb E\|V(X)\|\le C_3\sqrt{n+1}\max\{\sqrt{r_1r_2},B\}.
```

Substitution in the decoupled estimate proves the claimed Gram bound.

## One orthonormal encoder for all accepted sectors

Let $`H=G^\dagger G/D`$. The Gaussian matrix has full column rank almost surely. The columns of $`Q=G H^{-1/2}/\sqrt D`$ are orthonormal, and the same whitening acts on the logical index in every loss sector.

```math
M_k(Q)=D^{-1/2}M_k(G)\big(H^{-1/2}\otimes I_{\mathcal S}\big).
```

For a set of accepted counts, include $`k=0`$ in the Gram check. At $`k=0`$, the Gram matrix is $`G^\dagger G`$ and $`r_1=D`$. Suppose all checked sectors satisfy $`\|M_k(G)^\dagger M_k(G)-r_1 I\|\le \delta r_1`$ for some $`0\lt \delta\lt 1`$. The $`k=0`$ check gives $`H\le(1+\delta)I`$, and the lower Gram bound for each other sector survives whitening:

```math
\sigma_{\min}\big(M_k(Q)\big)^2
\ge\frac{r_1}{D}\frac{1-\delta}{1+\delta}.
```

The probability that any check fails is at most

```math
\frac{C(n+1)}{\delta}
\sum_{k\,\mathrm{checked}}
\max\left\{\sqrt{r_2/r_1},\ r_2/r_1,\ B/r_1\right\},
```

by Markov's inequality and a union bound. For example, if all checked counts have $`r_2/r_1\le n^{-12}`$ and $`B/r_1\le n^{-6}`$, then $`\delta=n^{-2}`$ makes this probability $`O(n^{-2})`$ under the fixed total cap. The simultaneous event yields a single encoder for every accepted count.

For a sector with $`\sigma=\sigma_{\min}(M_k(Q))\gt 0`$, the success Kraus operator is $`F_k=\sigma M_k(Q)^+`$, where $`+`$ denotes the Moore–Penrose inverse. It has norm one and $`F_k M_k(Q)=\sigma I`$. The output has a logical register and a register labelled by $`S`$. Once that second register is discarded, each loss pattern contributes $`\sigma^2`$ times the logical identity channel, with the same channel attenuation factor for all patterns of count $`k`$. The identity $`e r_1/D=B`$ therefore makes the fraction of that sector retained by the filter at least $`(1-\delta)/(1+\delta)`$.
