# The complete Katz ordering is a binomial-moment Gram factorization

Status: THEOREM for the exact all-page factorization and its depth;
CORRECTION for the Pade/Katz rank conversion; TARGET for nonvanishing of the
specialized Katz Gram determinant and its global chain-map realization.

## 1. Exact complete ordering

Write

    Y=x^6=1+7q(x),  q(x)=(x^6-1)/7 in Z_7

on one Teichmuller component, and let

    u_m=integral Y^m d mu.

For `i>=0` define the monic Newton polynomial at the standard 7-ordering

    P_i(Y)=product_(a=0)^(i-1)(Y-(1+7a))
          =7^i i! binom(q,i).                         (1.1)

Let `N_r` be the lower-unitriangular coefficient matrix expressing
`P_0,...,P_(r-1)` in the monomial basis `1,Y,...,Y^(r-1)`, and put

    d_i=7^i i!,
    D_r=diag(d_0,...,d_(r-1)),
    G_r=( integral binom(q,i)binom(q,j) d mu )_(i,j). (1.2)

For the raw Hankel moment matrix `H_r=(u_(i+j))`, direct multiplication gives

    N_r H_r N_r^t = D_r G_r D_r.                      (1.3)

This is the complete all-page Bockstein factorization.  It retains every
higher page at once; no separate saturation of graded pieces is involved.

Taking determinants in (1.3) yields

    v_7(det H_r)
      = 2 sum_(i=0)^(r-1)(i+v_7(i!)) + v_7(det G_r)
      = k_r+v_7(det G_r),                             (1.4)

whenever the determinant is nonzero, where

    k_r=r(r-1)+2v_7(product_(i=1)^(r-1)i!).           (1.5)

Thus Note 955's complete-ordering depth is the determinant of the two
explicit diagonal factors in the binomial-moment Gram presentation.

## 2. What the seven-point first page means

Modulo 7, `q` has only seven residue values, so `G_r mod 7` has rank at most
seven.  For `r>7`, this says `v_7(det G_r)>0` if `det G_r` is nonzero.  It
does not invalidate (1.3), and it does not make `G_r` invertible.  In
particular one may not discard `G_r` and insert `D_r^2` as an independent
quotient map: doing so would turn the forced divisor into an external split
factor.

The exact remaining local arithmetic condition is

    det G_r != 0                                      (2.1)

for the specialized Katz measure (or a replacement primitive packet), with
controlled residual valuation.  General existence of the Katz measure does
not prove (2.1).

## 3. A canonical spectrally matched double

Let

    K_r=N_r H_r N_r^t=D_r G_r D_r.

Whenever `det K_r` is nonzero, the flag-preserving block

    M_r=[ K_r 0 ; I_r K_r ]                           (3.1)

is residually spectrally matched.  Its cross-class is represented by `I_r`
in

    coker(X |-> K_r X-X K_r).                         (3.2)

It is not only nonzero over `Q_7`; it is primitive modulo 7 uniformly in
`r`.  Indeed

    bar(D_r)=diag(1,0,...,0),

so `bar(K_r)` is supported only in its `(0,0)` entry.  Every commutator
`bar(K_r)X-X bar(K_r)` has zero diagonal, whereas `I_r` has every diagonal
entry equal to one.  Hence `I_r` is not in the residual Sylvester image.
Because the cross-map is the identity, its restriction to every direct
summand is again the identity; no direct summand of the matched double is an
external split Katz factor.

The full presentation (3.1) is block-unimodularly equivalent to

    diag(I_r,-K_r^2),                                  (3.3)

while the flagged paired determinant of Note 956 sees one copy
`det(E)=det(K_r)`.  Thus the local double couples the entire quotient
determinant rather than merely a selected scalar Smith coordinate.

Determinant-functor warning (Note 966): the last sentence is only a filtered
local statement.  The ordinary scalar determinant still factors as
`det(K_r)` times the base Pade determinant and is independent of the
cross-block.  The nonsplit class is visible in cross-Fitting minors, not in
the full determinant.  A global cross-Fitting metric morphism is still
required before the `p=7` depth can be counted as nonseparable surplus.

Conjugating (3.1) by the explicit flag completion `S_(2r)` of Note 957 gives
a local flag-preserving relative map, and the identity `B W=K_r B` is
formal.  What is not yet supplied is a single global algebraic realization
of the specialized Katz entries in the same circuit/Padé coefficient ring.

## 4. Rank conversion in the paired Pade determinant

The paired determinant in Notes 951 and 958 has total rank

    N=2s,

while the quotient block `E` in Note 956 has rank `s`.  The natural Katz
block inserted there is therefore `K_s`, with

    k_s=(7/6)s^2+O(s log s)
       =(7/24)N^2+O(N log N).                         (4.1)

Consequently the Airy high-minus-complex contribution supplied by this
natural block is

    (k_s/2)log 7
       =(7 log 7/48)N^2+O(N log N),                  (4.2)

not `(7 log 7/12)N^2` when the latter `N` denotes total Pade rank.  The
correction is a factor of four.  The term remains a positive quadratic
surplus after the exact `N^2 log N` cancellation of Note 958, but all other
quadratic constants must be compared against (4.2), not the earlier value.

The checkers `tools/check_complete_katz_binomial_gram.py` and
`tools/check_katz_matched_double_primitivity.py` verify (1.1)--(1.5), the
residual Sylvester obstruction, the block equivalence (3.3), the flag
identity, and the corrected rank conversion.
