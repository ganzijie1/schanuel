# The balanced window forbids a universal Katz--Pade coefficient identity

Status: THEOREM and correction to an overstrong reading of Notes 984 and
986; PRECISE TARGET for a counterexample-dependent balanced section.

Let `r=2k` and let

    q_r=F_k^6 F_(3k)^2/F_(2k)^6                       (1.1)

be the nonzero integer in Note 984.  It is the square of the number of
plane partitions in a `k by k by k` box and is the leading value of the
universal Pade balanced coefficient.

## 1. The universal coefficient cannot carry the Katz divisor

Note 984 proves

    log q_r=c_P r^2+O(r log r),
    c_P=(9/4)log 3-3log 2.                              (1.2)

The desired complete-Katz balanced divisor would be

    v_7(alpha_r)>=2S_(r,k)
      =(7/24)r^2+O(r log r),                            (1.3)

and hence, for a nonzero integer carrying that divisor,

    log|alpha_r|>=c_K r^2+O(r log r),
    c_K=(7/24)log 7.                                    (1.4)

But

    c_K-c_P=0.175120...>0.                              (1.5)

Therefore `q_r` itself cannot satisfy (1.3) for all sufficiently large
`r`.  More generally there is no universal nonzero rational coefficient
which is simultaneously the exact Pade coefficient (1.1), has only
`o(r^2)` additional height, and carries the complete Katz divisor.

This is not a failure of the positive window.  It is exactly what the
window is supposed to prove by the product formula.

## 2. Correct role of the canonical balanced line

Note 986 proves only that the two local quantities have the same
determinant-line **type**:

    B_S=(det S)^2 tensor (det E)^(-1).                  (2.1)

It does not identify their coefficients.  One may put a Katz norm at the
finite place and a Pade norm at the complex place on an abstract adelic
line, but arbitrary local norms do not make the underlying vectors equal
and do not create a product-formula divisor.

The missing datum is the exterior-power form of the coefficient
correspondence/no-naturality obstruction of Notes 510 and 548.  It must be
constructed before the positive constant in (1.5) can be used.

## 3. The viable counterexample-dependent statement

Assume a minimal Schanuel counterexample with circuit variety `W`.  A valid
completion would construct, on the fixed cofactor-etale arithmetic grid, a
canonical algebraic balanced section

    s_r(W) in B_(target top) tensor B_(source)^(-1)       (3.1)

such that:

1. its selected finite realization has order at least `2S_(r,k)`;
2. at every complex embedding its norm is bounded by the universal Pade
   coefficient `exp(c_P r^2+o(r^2))`;
3. every other place and transition contributes `o(r^2)`; and
4. the construction uses the circuit cofactor/cokernel map itself, so
   (3.1) is one algebraic section rather than two unrelated local vectors.

Then the product formula and (1.5) imply

    s_r(W)=0                                             (3.2)

for all sufficiently large even `r`.  The universal `q_r` remains nonzero:
it is only the complex comparison bound for `s_r(W)`, not the value of
`s_r(W)`.

The exact subsequent target is to show that the compatible vanishings
(3.2) force either a fixed circuit Jacobian minor to vanish or a
positive-dimensional exponential atypical germ.  Only at that point does
Ax--Schanuel enter.

Thus the remaining central theorem is:

> **BALANCED COEFFICIENT CORRESPONDENCE.**  Construct the section (3.1)
> functorially from the labeled circuit residual and the primitive Katz
> extension, retaining the unit endpoint and the middle exterior line.

The all-rank cokernel frame of Note 969 and descent of Note 970 provide
candidate local pieces.  They do not yet prove that their finite and
complex representatives are one algebraic section; Notes 510 and 548 show
why this cannot be inferred from common rank, common base, or matching
central character alone.

The checker `tools/check_universal_balanced_coefficient_no_go.py` verifies
the exact integers, their 7-adic valuations, and the asymptotic strict
separation.

