#!/usr/bin/env python3
"""Exact Q audit of sparse dual/row-space FTS certificates for s=2,3,4.

The identities are checked directly from the defining coefficient formula;
no RREF or modular rank computation is used.  They expose binomial finite-
difference packets in the boundary-row coefficients.
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE/filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


BOUNDARY = load("check-general-stable-boundary-symbol.py", "fts_boundary")


@lru_cache(None)
def coefficient(kind, deficit, t_degree):
    a, r, v = kind
    answer = Fraction(0)
    for alpha in range(r+1):
        for ell in range(v, t_degree+1):
            beta = t_degree-r-alpha-ell
            if beta < 0 or deficit != a+r+alpha+beta+2*ell:
                continue
            if a == 0 and beta:
                continue
            negative = (1 if beta == 0 else
                        (-1)**beta*comb(a+beta-1, beta))
            answer += Fraction(comb(r, alpha)*2**(r-alpha)*negative
                               *factorial(v)*BOUNDARY.stirling2(ell, v),
                               factorial(ell))
    return answer


@lru_cache(None)
def data(s):
    D, R = 2*s+1, 2*(s+1)**2
    B = s*s+3*s+1
    honest = tuple((a, r, v) for a in range(D+1)
                   for r in range(a+1)
                   for v in range((D-a-r)//2+1))
    types = BOUNDARY.saturated_chart(s, honest)
    assert len(types) == R
    labels = [(u,)+kind for u in range(B) for kind in types]
    return B, R, types, labels


def row(s, q, deficit):
    B, R, types, _labels = data(s)
    answer = [Fraction(0)]*(B*R)
    for u in range(max(0, q-B+1), min(B-1, q)+1):
        degree = q-u
        for j, kind in enumerate(types):
            answer[u*R+j] = coefficient(kind, deficit, degree)
    return answer


def add(target, source, scale=Fraction(1)):
    for j, value in enumerate(source):
        target[j] += scale*value


def diagonal_packet(s, q_shift, deficit_offset, order):
    """sum_j binom(order,j) R_(B+q_shift+j, q_shift+j+offset)."""
    B, R, _types, _labels = data(s)
    answer = [Fraction(0)]*(B*R)
    for j in range(order+1):
        q_offset = q_shift+j
        add(answer, row(s, B+q_offset, q_offset+deficit_offset),
            Fraction(comb(order, j)))
    return answer


def negative_binomial(a, beta):
    if beta < 0:
        return 0
    if a == 0:
        return int(beta == 0)
    return (-1)**beta*comb(a+beta-1, beta)


def diagonal_packet_closed_value(s, source_label, q_shift,
                                 deficit_offset, order):
    """Closed Hermite-shell value of a diagonal packet on one source."""
    B, _R, _types, _labels = data(s)
    u, chart_a, radial, hermite = source_label
    node_gap = B-u
    ell = deficit_offset-node_gap-chart_a
    if ell < hermite or ell < 0:
        return Fraction(0)
    hermite_factor = Fraction(
        factorial(hermite)*BOUNDARY.stirling2(ell, hermite),
        factorial(ell))
    total = 0
    for alpha in range(radial+1):
        beta0 = node_gap+q_shift-radial-alpha-ell
        convolution = sum(comb(order, j)*negative_binomial(
            chart_a, beta0+j) for j in range(order+1))
        total += comb(radial, alpha)*2**(radial-alpha)*convolution
    return hermite_factor*total


def audit(s):
    B, R, _types, labels = data(s)
    alpha = (-1)**s*(s-1)
    target = row(s, B, 2)
    c = labels.index((B-1, 0, 0, s-1))
    target[c] -= alpha

    certificate = [Fraction(0)]*(B*R)
    add(certificate, row(s, B-1, 1), Fraction(-1))
    packets = []
    if s == 2:
        pass
    elif s == 3:
        packet = diagonal_packet(s, 0, 3, 2)
        assert all(packet[j] == diagonal_packet_closed_value(
            s, labels[j], 0, 3, 2) for j in range(B*R))
        add(certificate, packet)
        packets.append({"scale": "1", "q_shift": 0,
                        "deficit_offset": 3, "order": 2,
                        "binomial": [1, 2, 1]})
    elif s == 4:
        packet = diagonal_packet(s, 0, 3, 2)
        assert all(packet[j] == diagonal_packet_closed_value(
            s, labels[j], 0, 3, 2) for j in range(B*R))
        add(certificate, packet, Fraction(3, 2))
        packets.append({"scale": "3/2", "q_shift": 0,
                        "deficit_offset": 3, "order": 2,
                        "binomial": [1, 2, 1]})
        packet = diagonal_packet(s, 1, 4, 3)
        assert all(packet[j] == diagonal_packet_closed_value(
            s, labels[j], 1, 4, 3) for j in range(B*R))
        add(certificate, packet, Fraction(-1))
        packets.append({"scale": "-1", "q_shift": 1,
                        "deficit_offset": 4, "order": 3,
                        "binomial": [1, 3, 3, 1]})
    else:
        raise ValueError("the audited exact certificates are s=2,3,4")
    assert target == certificate
    return {
        "s": s,
        "target_factor": alpha,
        "terminal_coordinate": labels[c],
        "lower_term": ((B-1, 1), "-1"),
        "finite_difference_packets": packets,
        "identity_holds_over_Q": True,
    }


if __name__ == "__main__":
    for s in (2, 3, 4):
        print(audit(s))
    print("PASS over Q: sparse FTS dual certificates for s=2,3,4")
