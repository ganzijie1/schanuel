# The first divided Kummer Frobenius is a unitriangular residual coordinate

## Status

- **THEOREM:** the universal first divided Frobenius polynomial of the
  Kummer residual has linear coefficient one.
- **NO-GO:** near the residual locus `mu=0`, its Koszul cone is integrally
  isomorphic to the cone of `mu`; it supplies neither extra intersection
  multiplicity nor positive Smith length.
- **CONSEQUENCE:** the nonlinear option in Note 857 does not help on its
  first divided page.  The first still-unexcluded finite-place object is a
  genuinely coupled `d_2` class after this unit page is cancelled.

## 1. Universal divided polynomial

Put `z=1+mu`.  The cross terms in the `p`-th power map are measured by

\[
 C_p(\mu)
 =\frac{(1+\mu)^p-1-\mu^p}{p}
 =\sum_{k=1}^{p-1}\frac1p\binom pk\mu^k
 \in\mathbb Z[\mu].                                           \tag{1.1}
\]

The two extreme coefficients are

\[
 [\mu]C_p=1,
 \qquad [\mu^{p-1}]C_p=1.                                    \tag{1.2}
\]

In particular

\[
 C_p(0)=0,
 \qquad C_p'(0)=1.                                            \tag{1.3}
\]

Modulo `p`, the exact coefficient formula is

\[
 \frac1p\binom pk\equiv\frac{(-1)^{k-1}}k\pmod p
 \qquad(1\leq k<p).                                          \tag{1.4}
\]

Thus the divided polynomial is primitive at both ends and is not
`p`-divisible after natural normalization.

## 2. Integral local equivalence

Factor

\[
 C_p(\mu)=\mu U_p(\mu),
 \qquad U_p(0)=1.                                             \tag{2.1}
\]

Hence `U_p` is a unit in `Z_p[[mu]]`.  Multiplication by this unit gives an
isomorphism of two-term perfect complexes

\[
 [\mathbb Z_p[[\mu]]\xrightarrow{\ C_p(\mu)\ }
   \mathbb Z_p[[\mu]]]
 \simeq
 [\mathbb Z_p[[\mu]]\xrightarrow{\ \mu\ }
   \mathbb Z_p[[\mu]]].                                      \tag{2.2}
\]

Consequently

\[
 \operatorname{length}_{\mathbb Z_p[[\mu]]_{(p,\mu)}}
 \frac{\mathbb Z_p[[\mu]]}{(C_p(\mu),p)}
 =
 \operatorname{length}_{\mathbb Z_p[[\mu]]_{(p,\mu)}}
 \frac{\mathbb Z_p[[\mu]]}{(\mu,p)}=1.                       \tag{2.3}
\]

There is no new residual multiplicity hidden in the first division by
`p`.

## 3. Relation to the Padé--Airy cross symbol

Note 856 found the primitive coefficient `2 e_0 wedge e_1`; Note 857 found
that its standard Airy transverse pairing is the unit `-2/3`.  Replacing
`mu` by `C_p(mu)` does not change either conclusion: by (1.3), its tangent
coefficient is still a unit.  The complete first Cartier box therefore
contains a unit pivot after the divided Kummer coordinate is introduced.

This also identifies a common false gain.  The numerator in (1.1) is
visibly divisible by `p`, but division by the canonical Tate factor leaves
the unit coefficient (1.2).  Counting the numerator before this
normalization repeats the comparison-factor error of Notes 303--304 and
556.

## 4. The next exact target

Cancel the unit coordinate `C_p(mu)` and the unit cross pivot `-2/3` in the
filtered Frobenius complex.  A useful next differential must then be an
intrinsic map

\[
 d_2:E_2^{2,q}\longrightarrow E_2^{0,q+1}                     \tag{4.1}
\]

between surviving rank-one integral classes, with multiplier `eta_p`
satisfying

\[
 \eta_p\ne0,
 \qquad v_p(\eta_p)>0,                                        \tag{4.2}
\]

after all Tate factors and unit pivots are removed.  Moreover `eta_p` must
depend on the selected Padé residual; a pure Airy or pure Kummer extension
is only an external determinant factor by Note 556.

This is precisely the gauge-invariant length-three target of Note 451.
The present theorem rules out only its first unitriangular page; it neither
constructs nor disproves the required residual-coupled `d_2`.
