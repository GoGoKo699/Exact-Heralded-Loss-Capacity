"""Check the thermal dual-rail branch and two finite stabilizer receivers."""

from fractions import Fraction
from itertools import product
from math import comb, factorial, isclose, sqrt


PAULIS = range(4)
FOUR_QUBIT = ("XXXX", "ZZZZ")
FIVE_QUBIT = ("XZZXI", "IXZZX", "XIXZZ", "ZXIXZ")


def amplifier_weights(eta, occupation):
    """Return vacuum, identity-Pauli and nonidentity-Pauli weights."""
    gain = 1 + (1 - eta) * occupation
    tau = eta / gain
    vacuum = (1 - tau) / gain**2
    identity = tau / gain**3
    replacement = 2 * (1 - tau) * (gain - 1) / gain**3
    return vacuum, identity + replacement / 4, replacement / 4


def splitter_amplitude(signal, bath, output, eta):
    """Compute the physical beam-splitter amplitude in the number basis."""
    bath_output = signal + bath - output
    if bath_output < 0:
        return 0.0
    amplitude = 0.0
    for kept in range(signal + 1):
        entered = output - kept
        if 0 <= entered <= bath:
            transmitted = kept + bath - entered
            reflected = signal - kept + entered
            amplitude += (
                (-1) ** entered
                * comb(signal, kept)
                * comb(bath, entered)
                * sqrt(eta**transmitted * (1 - eta)**reflected)
            )
    return amplitude * sqrt(
        factorial(output) * factorial(bath_output) / (factorial(signal) * factorial(bath))
    )


def thermal_element(signal_ket, signal_bra, output_ket, output_bra, eta, occupation):
    """Sum the single-mode beam-splitter channel directly over thermal numbers."""
    if signal_ket - output_ket != signal_bra - output_bra:
        return 0.0
    ratio = occupation / (1 + occupation)
    return sum(
        (1 - ratio)
        * ratio**bath
        * splitter_amplitude(signal_ket, bath, output_ket, eta)
        * splitter_amplitude(signal_bra, bath, output_bra, eta)
        for bath in range(18)
    )


def check_channel():
    """Compare every vacuum and one-photon matrix element for a qubit operator basis."""
    vacuum = (0, 0)
    qubit = ((1, 0), (0, 1))
    outputs = (vacuum, *qubit)
    for eta, occupation in ((0.37, 0.08), (0.75, 0.30), (0.91, 0.02)):
        c, u0, u1 = amplifier_weights(eta, occupation)
        for x, y, u, v in product(qubit, qubit, outputs, outputs):
            measured = thermal_element(x[0], y[0], u[0], v[0], eta, occupation)
            measured *= thermal_element(x[1], y[1], u[1], v[1], eta, occupation)
            if u == v == vacuum:
                expected = c * (x == y)
            elif u in qubit and v in qubit:
                expected = (u0 - u1) * (u == x and v == y) + 2 * u1 * (x == y and u == v)
            else:
                expected = 0.0
            assert isclose(measured, expected, rel_tol=0.0, abs_tol=2e-12)
    print("Physical thermal beam splitter agrees on all vacuum and one-photon matrix elements")


def multiply(left, right):
    return tuple(x ^ y for x, y in zip(left, right))


def syndrome(pauli, generators):
    return tuple(sum(x != y and x != 0 and y != 0 for x, y in zip(pauli, g)) % 2 for g in generators)


def normalizer(generators):
    size = len(generators[0])
    zero = (0,) * size
    stabilizer = {zero}
    for g in generators:
        stabilizer |= {multiply(g, p) for p in stabilizer}
    assert len(stabilizer) == 2 ** len(generators)
    assert all(not any(syndrome(p, generators)) for p in stabilizer)
    logical = {
        p for p in product(PAULIS, repeat=size)
        if p not in stabilizer and not any(syndrome(p, generators))
    }
    assert len(logical) == (4 ** (size - len(generators)) - 1) * len(stabilizer)
    return logical


def supported_paulis(sites):
    choices = [PAULIS if included else (0,) for included in sites]
    return product(*choices)


def weight(pauli):
    return sum(bool(x) for x in pauli)


def receiver_counts(generators, logical, erased):
    """Count accepted survivor Pauli words by weight and corrected logical status."""
    surviving = tuple(not x for x in erased)
    erased_correction = {syndrome(p, generators): p for p in supported_paulis(erased)}
    first_distance = min(sum(alive and bool(x) for alive, x in zip(surviving, p)) for p in logical)
    if first_distance == 0:
        return first_distance, []
    counts = [[0, 0] for _ in range(sum(surviving) + 1)]
    for p in supported_paulis(surviving):
        correction = erased_correction.get(syndrome(p, generators))
        if correction is None:
            continue
        corrected = multiply(p, correction)
        assert not any(syndrome(corrected, generators))
        counts[weight(p)][int(corrected in logical)] += 1
    assert counts[0] == [1, 0]
    first_error = next(w for w, (_, bad) in enumerate(counts) if bad)
    assert first_error == first_distance
    return first_distance, counts


def accepted_statistics(rows, eta, occupation, exponent):
    c, u0, u1 = amplifier_weights(eta, occupation)
    success = bad = Fraction()
    for d_erased, erased_size, counts in rows:
        if d_erased >= exponent:
            remaining = len(counts) - 1
            for w, (right, wrong) in enumerate(counts):
                probability = c**erased_size * u0 ** (remaining - w) * u1**w
                success += (right + wrong) * probability
                bad += wrong * probability
    return success, bad / success


def check_code(generators, distance):
    table = {"I": 0, "X": 1, "Z": 2, "Y": 3}
    encoded = [tuple(table[x] for x in g) for g in generators]
    logical = normalizer(encoded)
    size = len(generators[0])
    rows = []
    for erased in product((False, True), repeat=size):
        d_erased, counts = receiver_counts(encoded, logical, erased)
        assert d_erased == max(distance - sum(erased), 0)
        rows.append((d_erased, sum(erased), counts))
    eta = Fraction(3, 4)
    for r in range(1, distance + 1):
        yield_limit, zero_error = accepted_statistics(rows, eta, Fraction(), r)
        expected = sum(
            comb(size, e) * eta ** (size - e) * (1 - eta)**e
            for e in range(distance - r + 1)
        )
        assert zero_error == 0 and yield_limit == expected
        success, error = accepted_statistics(rows, eta, Fraction(1, 10000), r)
        smaller_success, smaller_error = accepted_statistics(rows, eta, Fraction(1, 20000), r)
        assert abs(success - yield_limit) < Fraction(1, 1000)
        assert abs(smaller_success - yield_limit) < Fraction(1, 1000)
        assert abs(error / smaller_error / 2**r - 1) < Fraction(1, 1000)
        print(f"{size}-qubit code, exponent {r}, yield limit {yield_limit}")


if __name__ == "__main__":
    check_channel()
    check_code(FOUR_QUBIT, 2)
    check_code(FIVE_QUBIT, 3)
