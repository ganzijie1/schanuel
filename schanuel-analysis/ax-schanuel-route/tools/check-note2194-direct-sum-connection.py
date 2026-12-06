#!/usr/bin/env python3
"""Exact direct-sum connection and boundary-leak check for Note 2194."""

import sympy as sp


for K in range(1, 8):
    for q in range(1, 8):
        # Theta divided-jet connection: the only omitted coordinate is j_(K+1).
        N = sp.zeros(K + 1)
        for r in range(K):
            N[r, r + 1] = r + 1
        theta_leak = sp.zeros(K + 1, 1)
        theta_leak[K, 0] = K + 1

        # D=(1+z)d/dz on (1,L,...,L^q).
        C = sp.zeros(q + 1)
        for r in range(1, q + 1):
            C[r, r - 1] = r

        connection = sp.diag(N, C)
        leak = theta_leak.col_join(sp.zeros(q + 1, 1))
        assert connection.rows == K + q + 2
        assert leak.rank() == 1
        assert all(entry == 0 for entry in leak[K + 1:, :])

        # A tensor product would instead duplicate the theta boundary q+1 times.
        tensor_leak = sp.kronecker_product(theta_leak, sp.eye(q + 1))
        assert tensor_leak.rank() == q + 1

        # For d confluent polynomial-exponential channels, direct sum
        # preserves rank d while tensoring with U_q inflates it to d(q+1).
        for d in range(1, 5):
            confluent_leak = sp.zeros(K + 1, d)
            confluent_leak[K, :] = sp.ones(1, d)
            # Independent covectors live on the column side; model the
            # full boundary as e_K tensor I_d.
            confluent_leak = sp.kronecker_product(sp.eye(d), theta_leak)
            direct = confluent_leak.col_join(sp.zeros(q + 1, d))
            assert direct.rank() == d
            tensor = sp.kronecker_product(confluent_leak, sp.eye(q + 1))
            assert tensor.rank() == d*(q + 1)

print("note2194 direct-sum connection checks passed")
