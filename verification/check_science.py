"""Finite checks for exact heralded transmission through vacuum loss."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, floor, lgamma, log, log2, prod, sqrt
from statistics import NormalDist

import numpy as np


ATOL = 1e-11


def occupation_basis(modes, weight, bosonic):
    if bosonic:
        if modes == 1:
            return [(weight,)]
        return [
            (first,) + tail
            for first in range(weight + 1)
            for tail in occupation_basis(modes - 1, weight - first, bosonic)
        ]
    return [tuple(int(mode in sites) for mode in range(modes))
            for sites in combinations(range(modes), weight)]


def split_tensor(modes, weight, losses, bosonic):
    basis = occupation_basis(modes, weight, bosonic)
    received = occupation_basis(modes, weight - losses, bosonic)
    lost = occupation_basis(modes, losses, bosonic)
    positions = {occupation: index for index, occupation in enumerate(basis)}
    tensor = np.zeros((len(basis), len(received), len(lost)))
    for receiver_index, receiver in enumerate(received):
        for loss_index, environment in enumerate(lost):
            occupation = tuple(x + y for x, y in zip(receiver, environment))
            if occupation in positions:
                multiplicity = prod(comb(x, y) for x, y in zip(occupation, environment))
                tensor[positions[occupation], receiver_index, loss_index] = sqrt(multiplicity)
    return tensor


def left_stacks(coefficients):
    return [np.concatenate([current.T @ other for other in coefficients], axis=0)
            for current in coefficients]


def check_covariances(modes, weight, losses, bosonic, logical_size=1):
    tensor = split_tensor(modes, weight, losses, bosonic)
    input_size, receiver_size, loss_size = tensor.shape
    split = tensor.reshape(input_size, receiver_size * loss_size).T
    count = comb(weight, losses)
    receiver_scale = count * input_size / receiver_size
    loss_scale = count * input_size / loss_size

    np.testing.assert_allclose(split.T @ split, count * np.eye(input_size), atol=ATOL)
    np.testing.assert_allclose(np.einsum("ute,utf->ef", tensor, tensor),
                               loss_scale * np.eye(loss_size), atol=ATOL)
    np.testing.assert_allclose(np.einsum("ute,uve->tv", tensor, tensor),
                               receiver_scale * np.eye(receiver_size), atol=ATOL)

    stacks = left_stacks(tensor)
    crossed = sum(stack @ stack.T for stack in stacks)
    placed = np.kron(split, np.eye(loss_size)).reshape(
        receiver_size, loss_size, loss_size, input_size * loss_size
    ).swapaxes(1, 2).reshape(receiver_size * loss_size**2, input_size * loss_size)
    factorized = placed.T @ np.kron(split @ split.T, np.eye(loss_size)) @ placed
    np.testing.assert_allclose(crossed, factorized, atol=ATOL)
    assert np.linalg.eigvalsh(crossed)[-1] <= count**2 + ATOL

    # Insert the logical label into the flattened Gaussian coefficients.
    coefficients = []
    for block, label in product(tensor, range(logical_size)):
        coefficient = np.zeros((receiver_size, logical_size, loss_size))
        coefficient[:, label, :] = block
        coefficients.append(coefficient.reshape(receiver_size, logical_size * loss_size))
    coefficients = np.array(coefficients)
    row_covariance = sum(block @ block.T for block in coefficients)
    column_covariance = sum(block.T @ block for block in coefficients)
    np.testing.assert_allclose(row_covariance,
                               logical_size * receiver_scale * np.eye(receiver_size), atol=ATOL)
    np.testing.assert_allclose(column_covariance,
                               loss_scale * np.eye(logical_size * loss_size), atol=ATOL)
    logical_stacks = left_stacks(coefficients)
    right_covariance = sum(stack.T @ stack for stack in logical_stacks)
    np.testing.assert_allclose(right_covariance, logical_size * receiver_scale * loss_scale
                               * np.eye(logical_size * loss_size), atol=ATOL)
    left_covariance = sum(stack @ stack.T for stack in logical_stacks)
    left_covariance = left_covariance.reshape(
        input_size, logical_size, logical_size, loss_size,
        input_size, logical_size, logical_size, loss_size,
    ).transpose(1, 2, 0, 3, 5, 6, 4, 7).reshape(
        input_size * loss_size * logical_size**2, input_size * loss_size * logical_size**2
    )
    np.testing.assert_allclose(left_covariance, np.kron(np.eye(logical_size**2), crossed), atol=ATOL)

    channel = "Boson" if bosonic else "Qubit"
    print(f"{channel} split n={modes}, w={weight}, k={losses}: both marginals and crossed covariance passed")


def flatten_code(tensor, code, count):
    _, receiver_size, loss_size = tensor.shape
    logical_size = code.shape[1]
    columns = np.einsum("ua,ute->tae", code, tensor)
    return columns.reshape(receiver_size, logical_size * loss_size) / sqrt(count)


def check_accepted_choi(columns, logical_size, loss_size, acceptance):
    # The normalized Choi state is the decoder output on half of a Bell state.
    # Its identity-channel form certifies the same unnormalized map on all inputs.
    kraus = columns.reshape(logical_size, loss_size, logical_size, loss_size)
    kraus = kraus.transpose(1, 3, 0, 2).reshape(loss_size**2, logical_size**2)
    choi = kraus.T @ kraus.conj() / logical_size
    bell = np.eye(logical_size).reshape(-1) / sqrt(logical_size)
    np.testing.assert_allclose(choi, acceptance * np.outer(bell, bell), atol=ATOL)


def check_gram_filter(modes, weight, losses, bosonic, seed):
    tensor = split_tensor(modes, weight, losses, bosonic)
    input_size, _, loss_size = tensor.shape
    rng = np.random.default_rng(seed)
    gaussian = rng.standard_normal((input_size, 2)) + 1j * rng.standard_normal((input_size, 2))
    code, _ = np.linalg.qr(gaussian)
    columns = flatten_code(tensor, code, comb(weight, losses))
    smallest = np.linalg.svd(columns, compute_uv=False)[-1]
    assert smallest > 1e-6

    decoder = smallest * np.linalg.pinv(columns)
    assert np.linalg.norm(decoder, ord=2) <= 1 + ATOL
    accepted_columns = decoder @ columns
    np.testing.assert_allclose(accepted_columns, smallest * np.eye(2 * loss_size), atol=ATOL)
    conditional_acceptance = loss_size * smallest**2
    assert 0 < conditional_acceptance <= 1 + ATOL
    check_accepted_choi(accepted_columns, 2, loss_size, conditional_acceptance)
    channel = "Boson" if bosonic else "Qubit"
    print(f"{channel} Gram filter n={modes}, w={weight}, k={losses}: "
          f"accepted Choi identity at probability {conditional_acceptance:.9f}")


def check_bosonic_witness():
    modes, weight = 4, 3
    basis = occupation_basis(modes, weight, bosonic=True)
    code = np.array([[0.5 if max(occupation) == weight else 0.0,
                      0.5 if max(occupation) == 1 else 0.0] for occupation in basis])
    np.testing.assert_allclose(code.T @ code, np.eye(2), atol=ATOL)

    split = split_tensor(modes, weight, 1, bosonic=True)
    columns = flatten_code(split, code, comb(weight, 1))
    gram = columns.T @ columns
    identity = np.eye(modes)
    symmetric = np.ones((modes, modes)) / modes
    orthogonal = identity - symmetric
    np.testing.assert_allclose(gram[:modes, :modes], identity / 4, atol=ATOL)
    np.testing.assert_allclose(gram[modes:, modes:], identity / 6 + symmetric / 3, atol=ATOL)
    np.testing.assert_allclose(gram[:modes, modes:], np.zeros_like(identity), atol=ATOL)

    minorant_sqrt = symmetric / sqrt(4) + orthogonal / sqrt(6)
    decoder = np.kron(np.eye(2), minorant_sqrt) @ np.linalg.pinv(columns)
    assert np.linalg.norm(decoder, ord=2) <= 1 + ATOL
    acceptance = 1 / 4 + (modes - 1) / 6
    # The diagonal entries of every common positive minorant are bounded by
    # the smaller eigenvalue of the two blocks in their shared eigenbasis.
    upper_bound = np.minimum(np.linalg.eigvalsh(gram[:modes, :modes]),
                             np.linalg.eigvalsh(gram[modes:, modes:])).sum()
    np.testing.assert_allclose(acceptance, upper_bound, atol=ATOL)
    check_accepted_choi(decoder @ columns, 2, modes, acceptance)

    no_loss = flatten_code(split_tensor(modes, weight, 0, bosonic=True), code, 1)
    np.testing.assert_allclose(no_loss.T @ no_loss, np.eye(2), atol=ATOL)
    for losses in (2, 3):
        split = split_tensor(modes, weight, losses, bosonic=True)
        columns = flatten_code(split, code, comb(weight, losses)).reshape(-1, 2, split.shape[-1])
        support = np.linalg.norm(columns, axis=0) > ATOL
        assert not np.any(support[0] & support[1])

    eta = Fraction(3, 4)
    no_loss_probability = eta**weight
    one_loss_probability = weight * (1 - eta) * eta**(weight - 1)
    total = no_loss_probability + one_loss_probability * Fraction(acceptance)
    assert acceptance == 0.75 and total == Fraction(189, 256)
    print(f"Four-mode bosonic witness: accepted Choi identity at 3/4 conditional on one loss, "
          f"total {total} at eta=3/4 versus {no_loss_probability} for zero losses only")


def entropy(x, bosonic):
    if bosonic:
        return (1 + x) * log2(1 + x) - x * log2(x)
    return -x * log2(x) - (1 - x) * log2(1 - x)


def entropy_slope(x, bosonic):
    return log2((1 + x) / x) if bosonic else log2((1 - x) / x)


def log_dimension(modes, weight, bosonic):
    top = modes + weight - 1 if bosonic else modes
    return (lgamma(top + 1) - lgamma(weight + 1) - lgamma(top - weight + 1)) / log(2)


def count_quantile(weight, loss, target):
    # Relative binomial probabilities starting at the mode avoid underflow in
    # the far tails and need only the standard library and NumPy.
    mode = floor((weight + 1) * loss)
    weights = np.zeros(weight + 1)
    weights[mode] = 1
    for k in range(mode, 0, -1):
        weights[k - 1] = weights[k] * k * (1 - loss) / ((weight - k + 1) * loss)
    for k in range(mode, weight):
        weights[k + 1] = weights[k] * (weight - k) * loss / ((k + 1) * (1 - loss))
    cdf = np.cumsum(weights / weights.sum())
    quantile = int(np.searchsorted(cdf, target))
    assert cdf[quantile] >= target and (quantile == 0 or cdf[quantile - 1] < target)
    return quantile


def check_achievable_expansion(eta, density, bosonic, rejection=0.1):
    loss = 1 - eta
    capacity_rate = entropy(eta * density, bosonic) - entropy(loss * density, bosonic)
    slope = entropy_slope(eta * density, bosonic) + entropy_slope(loss * density, bosonic)
    variance = density * eta * loss * slope**2
    normal_quantile = NormalDist().inv_cdf(rejection)
    assert capacity_rate > 0 and variance > 0

    for modes in (1024, 8192):
        weight = floor(modes * density)
        cutoff = count_quantile(weight, loss, 1 - rejection)
        normal_cutoff = weight * loss - sqrt(weight * eta * loss) * normal_quantile
        assert abs(cutoff - normal_cutoff) < 3

        def log_ratio(losses):
            return (log_dimension(modes, weight - losses, bosonic)
                    - log_dimension(modes, losses, bosonic))

        assert log_ratio(cutoff - 1) > log_ratio(cutoff) > log_ratio(cutoff + 1)
        leading = modes * capacity_rate
        normal = leading + sqrt(modes * variance) * normal_quantile
        finite = log_ratio(cutoff)
        assert abs(finite - normal) <= 6 * log2(modes)
        assert abs(finite - normal) < abs(finite - leading)
    channel = "Boson" if bosonic else "Qubit"
    print(f"{channel} fixed composition: rate {capacity_rate:.9f}, variance {variance:.9f}, "
          f"finite-sector normal remainder {finite - normal:.6f} bits at n={modes}")


def check_qubit_variance_at_optimum(eta):
    loss = 1 - eta

    def slope(density):
        return eta * entropy_slope(eta * density, False) - loss * entropy_slope(loss * density, False)

    lower, upper = 1e-10, 0.5
    assert slope(lower) > 0 > slope(upper)
    for _ in range(60):
        center = (lower + upper) / 2
        if slope(center) > 0:
            lower = center
        else:
            upper = center
    density = (lower + upper) / 2
    probabilities = np.array([1 - density, eta * density, loss * density])
    information = np.log2([(1 - loss * density) / (1 - eta * density),
                           (1 - loss * density) / (eta * density),
                           loss * density / (1 - eta * density)])
    capacity_rate = entropy(eta * density, False) - entropy(loss * density, False)
    np.testing.assert_allclose(probabilities @ information, capacity_rate, atol=ATOL)
    ordinary_variance = probabilities @ (information - capacity_rate)**2
    fixed_weight_variance = density * eta * loss * (information[1] - information[2])**2
    np.testing.assert_allclose(ordinary_variance, fixed_weight_variance, atol=ATOL)
    print(f"Qubit optimizer at eta={eta}: q={density:.9f}, both variances {ordinary_variance:.9f}")


def main():
    check_covariances(5, 3, 1, bosonic=False, logical_size=2)
    check_covariances(3, 4, 2, bosonic=True, logical_size=2)
    check_gram_filter(7, 3, 1, bosonic=False, seed=37)
    check_gram_filter(4, 4, 1, bosonic=True, seed=37)
    check_bosonic_witness()
    check_achievable_expansion(0.75, 0.4, bosonic=False)
    check_achievable_expansion(0.75, 0.7, bosonic=True)
    check_qubit_variance_at_optimum(0.75)


if __name__ == "__main__":
    main()
