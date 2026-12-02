# Heralded yield under weak thermal noise

[Exact accepted recovery fails at every positive bath occupation](limits.md#positive-thermal-noise). A fixed dual-rail stabilizer code can still suppress the error of its accepted output by a power of the bath occupation. The best power at a given limiting yield is determined by which vacuum-loss patterns the receiver needs to accept.

## Channel and error

Encode $`k\ge 1`$ logical qubits in an $`[[m,k,d]]`$ stabilizer code. Use two bosonic modes and exactly one photon to encode each of the $`m`$ physical qubits. The $`2m`$ modes pass through independent identical thermal attenuators of transmissivity $`0\lt\eta\lt1`$ and bath occupation $`\bar n`$ per mode. Hold the encoder, $`m`$, and $`\eta`$ fixed as $`\bar n`$ tends to zero.

The accepted map $`\mathcal A`$ takes logical input to logical output, without its success flag. For logical dimension $`K=2^k`$, define

```math
p=\operatorname{Tr}\mathcal A(I_K/K),\qquad
\epsilon=\frac{\|\mathcal A-p\,\mathrm{id}\|_\diamond}{2p}.
```

Here $`p`$ is the yield on a maximally mixed input. The error penalizes deviations from input-independent acceptance and includes arbitrary entanglement with a reference. The explicit receiver below has input-independent acceptance. The converse permits arbitrary joint receivers on the entire bosonic output, including instruments and choices that depend on $`\bar n`$.

## Yield determines the exponent

For an erasure set $`E\subseteq\{1,\ldots,m\}`$, let $`d(E)`$ be the minimum number of sites outside $`E`$ in the support of a nontrivial logical Pauli. Equivalently, minimize over the Pauli normalizer of the stabilizer with its stabilizer subgroup removed, ignoring scalar phases. In particular, $`d(\varnothing)=d`$ and an erasure set is exactly correctable precisely when $`d(E)\ge 1`$. Define

```math
w_E=\eta^{m-|E|}(1-\eta)^{|E|},\qquad
Q_r=\sum_{E:\,d(E)\ge r}w_E,\qquad Q_{d+1}=0.
```

These are pure-loss probabilities. Given a required limiting yield $`p_\star\in(0,1]`$, define $`r_\star`$ by $`Q_{r_\star+1}\lt p_\star\le Q_{r_\star}`$, with $`Q_0=1`$.

**Theorem.** Among receiver families with $`\liminf_{\bar n\to0^+}p\ge p_\star`$, the sharp relative diamond-error order is $`\Theta(\bar n^{r_\star})`$. For $`r_\star=0`$, the error must stay bounded away from zero. The upper bound can attain limiting yield exactly $`p_\star`$ by classical thinning.

The equality convention matters. Requiring yield $`Q_r`$ in the limit permits exponent $`r`$. The statement leaves the sign of the finite-$`\bar n`$ yield correction open at that boundary.

## One dual rail

Use the vacuum attenuator followed by a quantum-limited amplifier, with gain $`G=1+(1-\eta)\bar n`$ and first-stage transmissivity $`\tau=\eta/G`$. This [Gaussian-channel decomposition](../references/RELATED_WORK.md#thermal-noise-and-phase-space-support) follows by composing the first and second moments. In a single mode, a vacuum input to the amplifier yields $`j`$ photons with probability $`G^{-1}(1-G^{-1})^j`$. The no-addition Kraus operator for a two-mode input of fixed total photon number $`N`$ is a scalar with squared magnitude $`G^{-(N+2)}`$.

The output of each pair is block diagonal in total photon number. Each product Kraus operator of loss followed by gain shifts the pair's total photon number by a definite integer. The block diagonality therefore also holds with an external reference and jointly across all pairs. The zero-photon branch is a vacuum replacement with weight $`c=(1-\tau)/G^2`$. The one-photon branch is

```math
\mathcal M_1(\rho)=a\rho+b\,\operatorname{Tr}(\rho)I_2/2,\qquad
a=\frac{\tau}{G^3},\qquad
b=\frac{2(1-\tau)(G-1)}{G^3}.
```

The term $`a`$ comes from surviving loss and adding no photons. The term $`b`$ comes from a loss followed by adding one photon to either rail. Its output is maximally mixed on the one-photon qubit. In Pauli form the one-photon branch has identity weight $`u_0=a+b/4`$ and weight $`u_1=b/4`$ for each of the three nonidentity Paulis. The events with at least two photons have total weight $`1-c-u_0-3u_1=O(\bar n)`$. In particular, $`c=1-\eta+O(\bar n)`$, $`u_0=\eta+O(\bar n)`$, and $`\lambda=u_1/u_0=\Theta(\bar n)`$. All unnormalized weights are independent of the qubit input.

## Receiver that attains the exponent

For a target positive exponent $`r`$, measure the total photon number of each pair without resolving its rail. Reject any outcome above one. The zero-photon pairs specify $`E`$. Keep only erasure sets with $`d(E)\ge r`$.

Replace each erased qubit by a maximally mixed qubit and measure the stabilizer syndrome. Equivalently, the replacement applies a uniformly random Pauli supported on $`E`$ to the encoded block. Accept only syndromes that can be produced by an error confined to $`E`$. For such a syndrome, apply the inverse of any matching Pauli on $`E`$ and decode. If the surviving-qubit error had weight below $`d(E)`$, the corrected Pauli has zero syndrome and cannot implement a nontrivial logical Pauli. This includes every zero-survivor-error branch. Every accepted branch is a logical Pauli map, with probability independent of the input.

Any accepted logical error has at least $`r`$ nonidentity Pauli events on surviving pairs. The block is fixed and each nonidentity weight is $`O(\bar n)`$, so the total unnormalized error probability is $`O(\bar n^r)`$. The yield tends to $`Q_r`$ by the exact correction of zero-survivor-error branches and the rejection of all other erasure sets. For $`r=0`$, accepting every trial and using a bounded-error channel suffices for the constant-order statement.

## Converse for arbitrary receivers

For a zero/one-photon pattern $`E`$, isolate the vacuum erasures on $`E`$ and the identity Pauli on all remaining pairs. This clean component has weight

```math
\ell_E=c^{|E|}u_0^{m-|E|}.
```

Write its normalized output channel, including the erasure positions and the encoder, as $`\mathcal C_E`$. Let $`P_E`$ be the trace of the normalized-input Choi matrix of $`\ell_E\mathcal R_{\rm acc}\mathcal C_E`$ for the actual receiver. Thus $`0\le P_E\le \ell_E`$. The physical channel contains these clean components as a positive sum. Their aggregate weight is $`(c+u_0)^m=1-O(\bar n)`$, so

```math
0\le p-\sum_E P_E\le 1-(c+u_0)^m.
```

This inequality charges every output of higher photon number and every nonidentity survivor Pauli, regardless of what the receiver does with those events.

Let $`\Phi`$ be the normalized maximally entangled projector and $`J(\mathcal A)`$ the Choi matrix obtained by applying $`\mathcal A`$ to one half of $`\Phi`$. Its mass off $`\Phi`$ is $`\Delta=\operatorname{Tr}[(I-\Phi)J(\mathcal A)]`$. The Choi difference $`J(\mathcal A)-p\Phi`$ has trace zero, so testing with $`I-\Phi`$ yields $`\epsilon\ge\Delta/p`$.

For each $`E`$ choose a minimum logical Pauli with surviving weight $`d(E)`$ and denote its action on the logical qubits by $`L`$. The physical Pauli restriction to $`E`$ disappears on taking the partial trace. Its restriction to surviving qubits therefore acts on $`\mathcal C_E`$ exactly as a logical input conjugation by $`L`$. When $`d(E)\ge 1`$, the channel contains a distinct component of weight $`\ell_E\lambda^{d(E)}`$ with this conjugation. After the receiver the two components have the same Choi trace after extracting their respective weights, since conjugation fixes the maximally mixed input. The two Choi tests for perfect recovery before and after conjugation project onto orthogonal Bell vectors, since $`L`$ is a nontrivial logical Pauli. The clean and conjugated components thus contribute at least $`\lambda^{d(E)}P_E`$ to $`\Delta`$ for $`0\le\lambda\le 1`$. When $`d(E)=0`$, the clean component itself is invariant under logical input conjugation, so its Choi mass on $`\Phi`$ is at most $`P_E/2`$.

These lower bounds use disjoint positive components across the different patterns. For sufficiently small $`\bar n`$, they give

```math
\Delta\ \ge\ \tfrac12\lambda^{r_\star}
\sum_{E:\,d(E)\le r_\star}P_E.
```

The clean contribution of the remaining patterns is at most $`Q_{r_\star+1}+O(\bar n)`$. Since $`p_\star\gt Q_{r_\star+1}`$ and $`\liminf p\ge p_\star`$, the sum on the right is bounded below by a positive constant. This proves the matching order even when the receiver varies with temperature or couples all output sectors.

## Four and five physical qubits

For the $`[[4,2,2]]`$ code with generators $`XXXX`$ and $`ZZZZ`$, $`d(E)=\max\{2-|E|,0\}`$. For the $`[[5,1,3]]`$ code with four cyclic shifts of $`XZZXI`$ as generators, $`d(E)=\max\{3-|E|,0\}`$. The finite [verifier](../verification/check_thermal.py) obtains these distances by enumerating the logical Paulis in the normalizer. It also evaluates the first damaging error weights and probabilities for the syndrome receiver.

| Code | Limiting yield available at each vanishing-error exponent |
| --- | --- |
| Four qubits | Exponent 2 up to $`\eta^4`$. Exponent 1 up to $`\eta^4+4(1-\eta)\eta^3`$. |
| Five qubits | Exponent 3 up to $`\eta^5`$. Exponent 2 up to $`\eta^5+5(1-\eta)\eta^4`$. Exponent 1 up to $`\eta^5+5(1-\eta)\eta^4+10(1-\eta)^2\eta^3`$. |

The fixed-code exponent leaves open the coefficient, optimization over encoders, and limits in which the code size grows as the bath occupation falls. The existing [vacuum capacity theorem](capacity.md) takes a different limit with global fixed-excitation codes.
