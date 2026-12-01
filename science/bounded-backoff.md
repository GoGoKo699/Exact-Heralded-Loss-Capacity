# Bounded backoff for exact heralded loss coding

This strengthens the elementary estimate in the [capacity proof](capacity.md) to bounded backoff from the achievable Gaussian expression. It uses a sharper bound on the least singular value of the same loss matrix.

Fix a loss fraction $`0\lt \gamma\lt 1/2`$, rejection target $`0\lt \varepsilon\lt 1`$, and $`w=qn+O(1)`$ with fixed $`q\gt 0`$. For qubits assume $`w\le n/2`$. For bosons assume the hard total cap $`w\le En`$, fixed $`E\gt 0`$. Let $`D_j`$ be the dimension of the count-$`j`$ space, namely $`\binom nj`$ or $`\binom{n+j-1}j`$, respectively. Set $`D=D_w`$, $`b_k=D_{w-k}`$, and $`e_k=D_k`$.

## Least singular value

Use the real splitters $`L_U[T,S]=\mathbf 1\{U=T\sqcup S\}`$ for qubits and $`L_U[T,S]=\mathbf 1\{U=T+S\}\sqrt{\prod_i\binom{U_i}{S_i}}`$ for bosons. Form $`M_k(G)=\sum_{a,U}g_{a,U}A_{a,U}`$ with $`A_{a,U}=\langle a|\otimes L_U`$ and independent standard circular Gaussians of variance one. Define
```math
B_k=\binom wk,\qquad r_{1,k}=D B_k/e_k,\qquad
r_{2,k}=K D B_k/b_k,\qquad
\alpha_k=r_{2,k}/r_{1,k}=K e_k/b_k .
```
The exact row and column covariance sums are $`r_{2,k}I`$ and $`r_{1,k}I`$. Each $`A_{a,U}`$ has squared Hilbert–Schmidt norm $`B_k`$ by Vandermonde. Distinct pairs $`(a,U)`$ occupy disjoint matrix entries.

Apply [Bandeira, Boedihardjo and van Handel, Theorem 3.14 and Lemma 3.15](https://web.math.princeton.edu/~rvan/mconcfree-230228.pdf) to $`X=M_k(G)/\sqrt{r_{1,k}}`$. To match their real Gaussian representation, write $`g_i=(x_i+iy_i)/\sqrt2`$, so the complex coefficient matrices are $`A_i/\sqrt{2r_{1,k}}`$ and $`iA_i/\sqrt{2r_{1,k}}`$, with independent real $`x_i,y_i`$. In vectorized covariance, the two outer products for each $`i`$ sum to $`\mathrm{vec}(A_i)\mathrm{vec}(A_i)^\dagger/r_{1,k}`$. Their ranges are orthogonal over $`i`$ by disjoint support. Thus their parameters satisfy
```math
v(X)^2=B_k/r_{1,k}=e_k/D,\qquad
\sigma(X)^2=\max\{1,\alpha_k\},\qquad
\sigma_*(X)\le v(X).
```
When $`\alpha_k\le1`$, Lemma 3.15 gives $`s_{\min}(X_{\rm free})\ge1-\sqrt{\alpha_k}`$. Theorem 3.14 at $`t=n`$ therefore gives
```math
\frac{\sigma_{\min}(M_k(G))}{\sqrt{r_{1,k}}} \ge 1-\sqrt{\alpha_k}-C\,\xi_k,
\qquad \xi_k=(e_k/D)^{1/4}\log^{3/4}(b_k+Ke_k)+n(e_k/D)^{1/2}.
```
with probability at least $`1-e^{-n^2}`$.

For $`k\le w/2`$, $`e_k/D\le e^{-c n}`$ uniformly in $`k`$. For qubits, use monotonicity of $`D_j`$ up to $`n/2`$ and the strictly positive entropy gap $`h_2(q)-h_2(q/2)`$. For bosons,
```math
e_k/D=\prod_{j=k+1}^{w}\frac{j}{n+j-1}
\le\left(\frac{E}{E+1/2}\right)^{w-k}\quad(n\ge2).
```
All logarithms of dimensions are $`O(n)`$ from the total cap. The whole error is at most $`e^{-c'n}`$ for a suitable $`c'\gt 0`$. The union bound over $`O(n)`$ checked sectors applies to the same Gaussian encoder across all sectors.

## Encoder and averaged filter loss

Put $`f(k)=\log_2(b_k/e_k)`$. Choose an integer $`m=\gamma w+O(\sqrt n)`$ and $`K=\lfloor 2^{f(m)}/4\rfloor`$. For sufficiently large $`n`$, $`m\le w/2`$ and $`K`$ grows exponentially. There is a constant $`a\gt 0`$ such that $`f(k)-f(k+1)\ge a`$ for every $`0\le k\lt m`$. For qubits the difference is
```math
\log_2\frac{n-w+k+1}{w-k}+\log_2\frac{n-k}{k+1}.
```
The first term is nonnegative and the second is at least one for $`n\ge8`$, since $`k\le n/4`$. For bosons the difference is
```math
\log_2\frac{n+w-k-1}{w-k}+\log_2\frac{n+k}{k+1}.
```
The first term is at least $`\log_2(1+1/(2E))`$ for $`n\ge2`$, and the second is nonnegative. Thus $`\alpha_k\le 2^{-a(m-k)}/4`$, including $`\alpha_0=K/D\le e^{-c''n}`$ since $`m=\Theta(n)`$.

Let $`H=G^\dagger G/D`$ and $`Q=G H^{-1/2}/\sqrt D`$. The elementary Gram estimate at $`k=0`$ gives $`\mathbb E\|H-I\|\le C(n+1)\sqrt{K/D}`$. By Markov, a suitable $`c'''\gt 0`$ gives $`\|H-I\|\le e^{-c'''n}`$ with probability at least $`1-e^{-c'''n}`$. Fix one $`G`$ in the intersection with the simultaneous singular-value event, which has positive probability for large $`n`$. The whitening identity $`M_k(Q)=D^{-1/2}M_k(G)(H^{-1/2}\otimes I)`$ implies
```math
\frac D{r_{1,k}}\sigma_{\min}(M_k(Q))^2
\ge\frac{(1-\sqrt{\alpha_k}-e^{-c'n})^2}{1+e^{-c'''n}}
\ge 1-2\sqrt{\alpha_k}-C'e^{-c_0n}.
```
All $`k\le m`$ have positive least singular value. The exact inverse filter accepts a fraction $`e_k\sigma_{\min}(M_k(Q))^2/B_k=D\sigma_{\min}(M_k(Q))^2/r_{1,k}`$ of that sector. Let $`Y\sim\mathrm{Binomial}(w,\gamma)`$, the true loss count. Then
```math
\Pr[\mathrm{failure}]\le \Pr[Y\gt m]
+2\sum_{k=0}^m\Pr[Y=k]\sqrt{\alpha_k}+C'e^{-c_0n}.
```
The maximum binomial mass is $`O(n^{-1/2})`$ for fixed $`q,\gamma`$. Also $`\sum_{k=0}^m\sqrt{\alpha_k}\le1/[2(1-2^{-a/2})]`$. Therefore the two additional terms are at most $`C_1/\sqrt n`$, with $`C_1`$ independent of any fixed offset in $`m`$.

## Quantile and rate

Let $`z=\Phi^{-1}(1-\varepsilon)`$, $`s=\sqrt{w\gamma(1-\gamma)}`$, and $`m=\lceil\gamma w+sz+A\rceil`$ for a fixed positive $`A`$. By Berry–Esseen at the integer $`m`$,
```math
\Pr[Y\gt m]\le1-\Phi(z+A/s)+C_2/\sqrt n.
```
For large $`n`$, the Gaussian density between $`z`$ and $`z+A/s`$ is at least $`\phi(z)/2\gt 0`$. Choose $`A`$ such that $`A\phi(z)/(2s)\ge(C_1+C_2)/\sqrt n`$ for large $`n`$, using convergence of $`s/\sqrt n`$ to a positive constant. Then the total failure is at most $`\varepsilon`$.

Let $`p=h_2`$ for qubits, and $`p(x)=(1+x)\log_2(1+x)-x\log_2 x`$ for bosons. Stirling on a compact neighborhood of the two positive central count densities gives
```math
f(m)=n[p((w-m)/n)-p(m/n)]+O(1).
```
The two terms $`-\tfrac12\log_2 n`$ cancel. Taylor expansion, $`w=qn+O(1)`$, and $`-\Phi^{-1}(1-\varepsilon)=\Phi^{-1}(\varepsilon)`$ give
```math
\log_2 K\ge n[p(q(1-\gamma))-p(q\gamma)]
+\sqrt{nV(q,\gamma)}\,\Phi^{-1}(\varepsilon)-O(1),
```
where
```math
V(q,\gamma)=q\gamma(1-\gamma)[p'(q(1-\gamma))+p'(q\gamma)]^2.
```
These are achievability bounds. A matching unrestricted Gaussian converse is an independent question.
