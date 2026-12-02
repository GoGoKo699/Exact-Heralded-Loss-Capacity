# Reproduce the finite checks

Run from the repository root with Python 3.10 or later.

```sh
python -m pip install -r verification/requirements.txt
python verification/check_science.py
python verification/check_thermal.py
python verification/check_docs.py
```

The verifier checks the following finite examples.

| Check | What the script computes |
| --- | --- |
| Vacuum-loss split maps | The qubit and bosonic occupation matrices, (L^\dagger L), both partial traces, and the crossed covariance through the explicit environment-register swap. It also checks both flattened Gaussian covariances with a two-dimensional logical register. |
| Exact accepted map | The filter on independent seeded qubit and bosonic encoders, its contraction property, its common scalar on every loss column, and the resulting map on half of a logical Bell state. |
| Four-mode, three-photon witness | The commuting one-loss Gram blocks, their optimal common minorant, and the full accepted Choi matrix. At transmissivity (3/4), taking both the zero-loss branch and the optimal one-loss branch gives (189/256) total acceptance. |
| Achievable normal expansion | The binomial count quantile, the exact dimension ratio evaluated in log form, and its first- and second-order terms at two block sizes. For qubit damping at transmissivity (3/4), the script also compares the fixed-weight and ordinary coherent-information variances at the optimal input weight. |
| Thermal dual-rail branch | An independent beam-splitter sum over thermal number states checks every zero- and one-photon output matrix element for the qubit operator basis. |
| Four- and five-qubit thermal receivers | Enumerate the logical normalizers and every erasure set. Exact rational Pauli counts verify the first undetected weight, the zero-temperature yield, and error ratios at two small bath occupations. |

A normalized Choi matrix specifies a linear map on every input operator. The accepted Choi matrix is the logical Bell projector times the reported success probability, up to numerical precision. The concentration and capacity arguments in the scientific account establish the general guarantees.
