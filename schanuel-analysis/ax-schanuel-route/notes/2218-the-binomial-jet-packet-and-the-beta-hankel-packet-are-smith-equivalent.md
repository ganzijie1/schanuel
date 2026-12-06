# Note 2218. The binomial jet packet and the beta Hankel packet are Smith equivalent

## 1. The actual additive-coordinate block

Put \(R=\mathbf Q[S]\).  For \(K=2m\), define

\[
 B_{m,K}(S)_{i,j}=[u^i](S+u)^j
 =\binom ji S^{j-i},\qquad 0\le i<m,\ 0\le j<K.       \tag{1.1}
\]

This is exactly the one-coordinate factor occurring in the reference
entry (11.2) of arXiv:2611.39117 and (6.2) of arXiv:2611.30820.  The
first \(m\) columns form an upper-triangular matrix with diagonal one.
Consequently

\[
 \Delta_m(B_{m,2m})=1,                               \tag{1.2}
\]

and over \(R\) the matrix is left-right equivalent to \([I_m\ 0]\).

## 2. The redundant beta block has the same Smith class

Let \(C_n(S)=A_nS+B_n\) be the symmetric beta moments and put

\[
 Z_{i,j}(S)=D_{n+m-1+j}C_{n+i+j}(S),
 \qquad0\le i<m,\ 0\le j<2m.                         \tag{2.1}
\]

Note 2211 proves that the gcd in \(\mathbf Q[S]\) of the maximal minors
of \(Z\) is one.  Since \(R\) is a PID, write the Smith invariant
factors as \(d_1\mid\cdots\mid d_m\).  Their product is the gcd of the
maximal minors.  Hence every \(d_i\) is a unit and \(Z\) is also
left-right equivalent to \([I_m\ 0]\).

It follows that there exist

\[
 L_m(S)\in\operatorname {GL}_m(R),\qquad
 U_m(S)\in\operatorname {GL}_{2m}(R)                 \tag{2.2}
\]

such that

\[
 \boxed{L_m(S)B_{m,2m}(S)U_m(S)=Z_{m,2m}(S).}        \tag{2.3}
\]

The determinants of \(L_m,U_m\) are nonzero rational constants.  Thus
there is no horizontal period divisor and no intrinsic polynomial
determinant loss in passing from the reference jet module to the true
beta Hankel module.  The integral determinant-line discrepancy is only
the vertical content dividing \(2^m\), already bounded in Notes
2204 and 2210.

## 3. Why this is stronger than row packing, and weaker than BPP

Equation (2.3) solves the abstract row-module identification over the
period polynomial ring.  It also explains why a column-only attempt is
too restrictive.  For a fixed polynomial column \(p\), its jet functions

\[
 f_i(S)=[u^i]p(S+u)
\]

satisfy the Appell compatibility \(f_i'=(i+1)f_{i+1}\).  The beta
moments do not satisfy this relation entry by entry.  A two-sided module
change is therefore genuinely necessary.

However, Smith equivalence alone does not yet prove BPP.  An arbitrary
Bezout/Smith certificate may have excessive degree and height.  The
remaining effective statement is:

> **Effective beta Smith lift (EBSL).** Choose the matrices in (2.2), or
> an equivalent complete-support realization, so that their total degree,
> all-embedding height, and denominator ideal are \(o(m^2)\), and lift
> multiplication by \(S\) to the permitted Cayley/Ferrers shift operators
> without deleting boundary support or the \(r+1\) theta border rows.

Notes 2199 and 2213 show that a prescribed complete-support operator of
sublinear cutoff has enough simplex room and subquadratic exterior
height.  EBSL is the missing assertion that the particular equivalence
(2.3) admits such a prescribed operator.  Thus the former vague
``row-disjoint embedding'' gate has been replaced by a precise effective
Smith-completion problem.

## 4. Consequence if EBSL holds

Under EBSL, Note 2217 transfers the reference estimate uniformly to all
bordered Pluecker coordinates; Note 2212 supplies the strict all-place
beta margin; and Note 2215 forces the fixed relation vector into every
exact logarithmic border.  Note 2216 then gives the monodromy
contradiction.  No additional labelled-collision estimate is needed.

This implication remains conditional on EBSL; (2.3) by itself is not a
proof of Schanuel's conjecture or of the algebraic-logarithm subcase.

## 5. Verification

Run

```text
python tools/check-note2218-binomial-beta-smith-equivalence.py
```

The checker verifies the unit minor of the binomial jet packet, the
Appell identity, and constant maximal-minor gcds and unit Smith class for
representative redundant beta packets.

