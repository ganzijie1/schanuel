# Intrinsic curve quotient: two-direction recurrence audit

Date: 2026-11-28

## 0. Verdict

The corrected Roy grid has exact integer recurrences in both the jet index
`k` and the node index `m`.  They survive reduction modulo every fixed curve
`G`.  If either grid direction crossed the recurrence order, these relations
would give an exact Smith-preserving compression whose adjacent metric cost
is only a condition number.

They do not compress the active Roy box.  For bidegree `(A,B)` the generic
minimal order in either direction is

\[
R=(A+1)(B+1).
\]

At the declared scale

\[
A=N^{1.2+o(1)},\quad B=N^{0.5+o(1)},\quad
K=N^{1.25+o(1)},\quad M=N^{0.7+o(1)},
\]

one has `K,M=o(R)` because `R=N^(1.7+o(1))`.  Thus the natural
exponential-polynomial recurrences produce no nonzero column relation wholly
inside the available rectangle.  They cannot supply the missing intrinsic
primitive adjacent-Pluecker upper bound.

```text
CORRECT_DZW_BEFORE_SPECIALIZATION:                 YES
EXACT_K_DIRECTION_INTEGER_RECURRENCE:              PROVED
EXACT_M_DIRECTION_INTEGER_RECURRENCE:              PROVED
RECURRENCES_SURVIVE_CURVE_QUOTIENT:                YES
GENERIC_RECURRENCE_ORDER:                          (A+1)(B+1)
RECURRENCE_ORDER_REACHED_IN_ROY_BOX:               NO
INTRINSIC_QUOTIENT_BOUND_FROM_RECURRENCE:          NO
SCHANUEL_PROVED:                                   FALSE
```

## 1. Corrected jet formula

Write

\[
P(Z,W)=\sum_{i=0}^A\sum_{j=0}^B p_{ij}Z^iW^j,
\qquad D=\partial_Z+W\partial_W.
\]

The actual grid is

\[
q_{m,k}(U,V)=(D^kP)(mU+V,3\,2^m).                \tag{1.1}
\]

The derivation is applied before specialization.  On a monomial,

\[
D^k(Z^iW^j)
=W^j\sum_{s=0}^{\min(i,k)}
 \binom{k}{s}j^{k-s}(i)_s Z^{i-s}.               \tag{1.2}
\]

Consequently

\[
q_{m,k}=\sum_{i,j,s}p_{ij}3^j2^{mj}
 \binom{k}{s}j^{k-s}(i)_s(mU+V)^{i-s}.           \tag{1.3}
\]

This formula is the source of both recurrences below.  It also shows why the
previously rejected post-specialization operator `U partial_U+partial_V`
cannot be used.

## 2. Jet-index recurrence

For fixed `m`, every summand in (1.3), as a sequence in `k`, is a generalized
exponential with base `j` and polynomial degree at most `A`.  Therefore

\[
\chi_k(T)=\prod_{j=0}^B(T-j)^{A+1}               \tag{2.1}
\]

annihilates the sequence:

\[
\sum_{t=0}^R [T^t]\chi_k(T)\ q_{m,k+t}=0.        \tag{2.2}
\]

All coefficients are integers.  For generic `P`, every `W^j` block has a
nonzero top `Z` coefficient.  The generalized eigensequences for the
distinct bases `0,1,...,B` then have their full Jordan length `A+1`, so (2.1)
is the generic minimal characteristic polynomial.

## 3. Node-index recurrence

For fixed `k`, (1.3) is a sum of `2^(jm)` times polynomials in `m` of degree
at most `A`.  Hence

\[
\chi_m(T)=\prod_{j=0}^B(T-2^j)^{A+1}             \tag{3.1}
\]

gives

\[
\sum_{t=0}^R [T^t]\chi_m(T)\ q_{m+t,k}=0.        \tag{3.2}
\]

Again the coefficients are integers and the order is generically `R`.
For the test quotient `V^2-U-1=0`, the leading polynomial in `m` remains
nonzero because `U=V^2-1` is nonzero in the integral domain `Z[V]`.
Thus curve reduction does not generically shorten (3.1).

Since reduction modulo `G` is linear, (2.2) and (3.2) remain exact after
passing to `Z[U,V]/(G)`.  Evaluation at a hypothetical relation point also
commutes with them, so they are compatible with the Roy smallness
functional, not merely formal coefficient identities.

## 4. What recurrence compression would give

Suppose a one-dimensional packet did extend beyond order `R`.  Retain its
first `R` columns in `Q_0`; the recurrence writes the full matrix as

\[
Q_{\rm full}=Q_0T,                                \tag{4.1}
\]

where `T` is integral and contains an identity block.  Therefore adding the
later columns does not change any maximal-minor ideal: each full minor is an
integer combination of seed minors, and every seed minor still occurs.
Both the full and deleted-row Smith divisors are unchanged.

For the archimedean part, the full adjacent quotient is exactly the seed
adjacent quotient in column metric `TT^t`.  The distance-to-row-span lemma
then bounds the distortion by

\[
\sqrt{\kappa(TT^t)}.                              \tag{4.2}
\]

This is the same adjacent cancellation principle as the monic-cone Schur
bound: a total determinant would pay rank times height, whereas the adjacent
quotient pays only a condition number.

This compression lemma is usable in a different parameter regime, but its
hypothesis fails here because neither available direction reaches `R`.

## 5. Roy-smallness interface and remaining gate

Let `e_(x,y)` be the normal-form evaluation vector under the hypothetical
relation `G(x,y)=0`.  Then

\[
Q^te_{(x,y)}=(q_{m,k}(x,y))_{m,k}.                \tag{5.1}
\]

Roy smallness makes the right side exponentially small.  As already known,
this forces a **lower** bound on the intrinsic adjacent quotient.  To obtain
the contradiction one still needs a subcritical upper bound on that same
quotient.

Equations (2.2)--(3.2) would have supplied structured syzygies compatible
with (5.1), but there is no complete recurrence stencil inside the Roy box.
Any use of them would require separating the `B+1` spectral blocks first;
the interpolation/projector height then reintroduces the missing cost and
has not produced an intrinsic quotient bound.

The remaining target is therefore sharper than "exploit the Krylov
recurrence": one needs a short-window theorem using the common-source
coefficients across spectral blocks, or a new primitive-content inequality
which works before the full characteristic order is reached.

## 6. Reproduction

Run

```text
python computations/check_t4_h3_intrinsic_two_direction_recurrence.py
```

The checker applies `D` before specialization and verifies both integer
recurrences, before and after curve reduction, for exact small examples.
