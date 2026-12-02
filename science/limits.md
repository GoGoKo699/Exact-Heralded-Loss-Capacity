# Vacuum and thermal limits

A sender encodes a logical system of dimension $`K\ge 2`$ into a finite set of modes or qubits. The receiver gets the entire channel output and can use an arbitrary instrument to declare acceptance. Exact acceptance means $`\mathcal R_{\rm acc}\circ\mathcal N\circ\mathcal E=p\,\mathrm{id}`$ as completely positive maps. In particular the equality holds on a logical input entangled with an external reference. The receiver can generate flags locally, including a total-excitation result and a filter outcome. The channel does not deliver an environmental loss pattern, a bath record, or a displacement value. Receiver ancillas start independently of the input, and all quantum communication goes through the stated channel.

We use the following consequence of the acceptance criterion. The Choi operator of $`p\,\mathrm{id}`$ has support in the span of the maximally entangled vector. Every Kraus operator of the accepted composition must therefore be proportional to the logical identity. Indeed, each Kraus operator contributes a positive outer product of its vectorization. The same reasoning applies almost everywhere to a continuous Kraus representation by integrating the squared overlap with each vector orthogonal to that span.

## Vacuum loss with a hard excitation cap

Let $`0\lt \eta\lt 1`$ denote excitation survival, with identical independent loss on all physical carriers. The bosonic model has a vacuum bath, and the qubit model is independent amplitude damping. Suppose the encoder has a hard total-excitation cap $`W\lt \infty`$. Then every exact accepted receiver instrument satisfies

```math
p\le 1-(1-\eta)^W \lt  1.
```

This includes encoders with amplitudes across several excitation sectors and also mixed-state encoders satisfying the same hard cap.

**Proof.** In the occupation basis, the loss Kraus operator $`A_s`$ labeled by $`s`$ sends $`|u\rangle`$ to a positive multiple of $`|u-s\rangle`$ if $`u\ge s`$ componentwise, and to zero otherwise. Choose an encoder Kraus operator $`E_a`$ and an occupation $`s`$ of largest total excitation among the nonzero occupation rows of all the $`E_a`$, with $`\langle s|E_a\ne0`$. A componentwise larger occupation has strictly greater total excitation, so

```math
A_s E_a=(1-\eta)^{|s|/2}|\mathrm{vac}\rangle\langle s|E_a.
```

For any accepted receiver Kraus operator $`B_b`$, the product $`B_b A_sE_a`$ has rank at most one and must be proportional to $`I_K`$. It must vanish. The chosen row is nonzero, so every $`B_b`$ kills the vacuum. Consequently the acceptance effect is bounded above by $`I-|\mathrm{vac}\rangle\langle\mathrm{vac}|`$.

Loss from occupation $`u`$ to vacuum is accompanied by the environment record $`u`$. Distinct occupations therefore contribute to the vacuum probability incoherently. For encoded state $`\rho`$, that probability is $`\mathrm{tr}[(1-\eta)^{\hat N}\rho]`$, where $`\hat N`$ is total excitation. It is at least $`(1-\eta)^W`$ on the cap. This gives the bound and rules out deterministic exact correction. The endpoint $`\eta=0`$ is a replacement by vacuum, and $`\eta=1`$ is noiseless. $`\square`$

## Positive thermal noise

For independent bosonic thermal attenuators on finitely many modes, suppose every mode has $`0\lt \eta\lt 1`$ and bath occupation $`\bar n\gt 0`$. Any exact accepted receiver instrument has $`p=0`$. The argument also allows unequal transmissivities and bath occupations in these ranges. It requires normal physical operations but no hard or mean excitation cap.

Use the thermal state's coherent-state mixture with circular complex Gaussian amplitude of variance $`\bar n`$. With beam-splitter transmissivity $`\eta`$, a coherent bath amplitude $`\beta`$ produces a receiver displacement of amplitude $`\sqrt{1-\eta}\,\beta`$ after vacuum attenuation. Tracing out the bath removes its own displacement. Thus the thermal channel is vacuum attenuation followed by a random displacement $`D(\alpha)`$ with joint density strictly positive on the full phase space. For independent identical modes the complex variance of each component is $`(1-\eta)\bar n`$. See the [Gaussian channel references](../references/RELATED_WORK.md#thermal-noise-and-phase-space-support).

**Proof.** The vacuum no-loss Kraus operator $`A_0=\eta^{\hat N/2}`$ is injective. With unequal transmissivities it is $`\prod_r\eta_r^{\hat N_r/2}`$ and remains injective. Fix any nonzero encoder Kraus operator $`E_a`$ and an index $`i`$ with $`v=A_0E_a|i\rangle\ne0`$. By positivity of the Choi contributions, for every accepted receiver Kraus operator $`B_b`$,

```math
B_bD(\alpha)A_0E_a\in\mathbb C I_K
```

for almost every $`\alpha`$ in the Gaussian measure. Strong continuity of the Weyl operators and full support extend this statement to every displacement. For each logical basis vector $`|j\rangle`$ with $`j\ne i`$, it gives $`\langle B_b^\dagger j|D(\alpha)v\rangle=0`$ for all $`\alpha`$. The Weyl orbit of any nonzero vector spans a dense subspace in the finite-mode Fock representation. Its closed span is invariant under all the displacements, and this representation is irreducible. Therefore $`B_b^\dagger|j\rangle=0`$ for every $`j\ne i`$. This leaves $`B_b`$ of rank at most one. The scalar-identity condition now forces $`B_bD(\alpha)A_0E_a=0`$ for every $`\alpha`$. Applying the same orbit argument to the $`i`$ row gives $`B_b^\dagger|i\rangle=0`$. All accepted Kraus operators vanish. $`\square`$

The obstruction applies to a full-support displacement on all transmitted modes. A supplied displacement record could be used to undo that displacement. A receiver excitation flag is already covered by the instrument, since gain and loss can both contribute to that outcome. The statement concerns exact acceptance at each finite block length. The [fixed dual-rail yield law](thermal-yield.md) quantifies the best small-error order at positive limiting yield for a stabilizer encoder.
