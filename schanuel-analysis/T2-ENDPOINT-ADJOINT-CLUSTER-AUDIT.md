# T2 endpoint adjoint cluster audit

Date: 2026-11-25

## 1. Exact object

Put `t=B-1`.  The uniform bottom theorem gives the actual two-covector

```text
C(t) =
[0 0 -61/27 0 -4/(9t^3) -4/(9t^2) -4/(9t) 0 0 -4/9]
[0 0 0 14t^4/9 2/3 2t/3 2t^2/3 2t^3/3 -14t^4/9 0].       (1)
```

It has exactly 21 nonzero Plucker coordinates.  Let `M_e` be the corrected,
raw-solve-calibrated mode transfer and let

```text
X_j(e)=D_j^(-1) M_e D_j.                                  (2)
```

The final ordinary forward step maps mode 6 to mode 4 at colour `t-1`.
Thus the first bottom-to-interior adjoint state is exactly

```text
C_1(t)=C(t)X_(t-1)(6).                                    (3)
```

When the preceding step is ordinary, the next state is

```text
C_2(t)=C_1(t)X_(t-2)(8).                                  (4)
```

For both parity branches (4) is an actual two-step bottom segment for
`B>=9`, equivalently `t>=8`.  No value of a completed endpoint determinant
is used below.

## 2. No proper coordinate-minor cluster

For a row Plucker vector, the exact adjoint compound entry from coordinate
`I` to coordinate `J` is

```text
det M_6[I,J].                                              (5)
```

The `45 by 45` zero pattern in (5) has 1897 nonzero entries.  Its directed
support graph is strongly connected: every one of the 45 vertices reaches
all 45 vertices.  More sharply, the union of the outgoing neighbours of
the 21 nonzero coordinates of (1) is already all 45 coordinates.

Diagonal colour conjugacy in (2) cannot alter this zero pattern.  Hence:

> Every coordinate Plucker cluster which contains the actual bottom
> cluster and is closed under the true last regular transfer has dimension
> 45.

This is an exact rational support theorem, not a rank observed for finitely
many `B`.  It rules out the proposed shortcut in which the 21-term bottom
minor cluster would close on a smaller selection of coordinate minors.
It does not rule out a non-coordinate moving subbundle or a nonlinear
cluster chart.

## 3. The actual two-slice adjoint state

The support theorem could in principle overestimate the orbit because
different terms in (5) can cancel.  Equations (3)--(4) were therefore
computed as actual two-covectors, before taking their minors.

Exactly 44 of the 45 coordinates of `wedge^2 C_1(t)` are nonzero.  The only
identical cancellation is coordinate `(0,1)`.  For every other coordinate,
clear its denominator and substitute `t=x+8`; all coefficients of the
resulting numerator have one strict sign.  Therefore all 44 coordinates
are nonzero for every real `t>=8`, in particular for every admissible
integer `B>=9`.

The second step opens the sole missing direction.  Its exact value is

```text
det C_2(t)[:,(0,1)]
= -32(86t+193) P(t)
  / [38919016528821 (t-2)^4 (t-1)^6],                       (6)

P(t)=62742735t^6+50497015662t^5+6712207378389t^4
     -37081477527006t^3+220021696659492t^2
     -639851067534296t+586915377936216.
```

Every coefficient of `-32(86t+193)P(t)` after `t=x+8` is strictly negative.
Thus (6) is negative for all `t>=8`.  The union of the supports of the two
actual adjoint slices is consequently all 45 coordinates uniformly on the
entire two-step domain.

## 4. Consequence for an Evans or scalar recurrence proof

The bottom endpoint no longer supplies a proper coordinate-minor state.
An exact Evans construction must use at least one of the following:

1. the complete 45-coordinate exterior state;
2. a parameter-dependent non-coordinate quotient or moving subbundle;
3. a nonlinear Plucker chart with proved denominator transversality.

In particular, a scalar recurrence obtained by retaining only the 21 bottom
minors is not closed under even the last true regular step.  Any claimed
order bound below 45 must exhibit and verify an additional relation; it
cannot follow from coordinate support or from the explicit bottom sparsity.

This audit does **not** prove that the final top-to-bottom Evans pairing is
nonzero for every `B`.  It also does not prove irreducibility of arbitrary
rational moving subbundles.  Its result is a rigorous narrowing of the
recurrence target and an exact two-step adjoint initialization for a later
full-state or moving-frame proof.

## 5. Reproducer

`computations/t2_endpoint_adjoint_cluster.py` verifies (1)--(6), the 1897
compound support entries, strong connectivity, one-step closure to all 45
coordinates, the 44 translated-sign certificates, and the translated-sign
certificate for (6).  It uses exact rational and polynomial arithmetic and
does not scan or interpolate values of `B`.
