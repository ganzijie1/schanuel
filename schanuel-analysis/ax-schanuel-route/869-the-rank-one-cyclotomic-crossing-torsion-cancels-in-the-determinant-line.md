# The rank-one cyclotomic crossing torsion cancels in the determinant line

## Status

- **THEOREM:** the rank-one crossing complex of Note 868 is the direct sum
  of two adjacent copies of the one-variable Koszul complex on `delta_j`.
- **NO-GO:** its two torsion groups have equal length and opposite
  determinant parity.  The ordinary determinant line and Euler torsion are
  trivial.
- **TARGET:** any useful cyclic-node construction must retain a nonsplit
  integral augmentation/perverse filtration which prevents this direct-sum
  cancellation.

## 1. Exact unimodular splitting

Write `delta=delta_j`.  The crossing complex is

\[
 K^\bullet:
 0\to O\xrightarrow{d_0}O^2\xrightarrow{d_1}O\to0,
\]

with

\[
 d_0=\binom\delta\delta,
 \qquad d_1=(-\delta,\delta).                              \tag{1.1}
\]

Change the middle basis by

\[
 P=\begin{pmatrix}1&0\\1&1\end{pmatrix},
 \qquad\det P=1.                                          \tag{1.2}
\]

Then

\[
 P^{-1}d_0=\binom\delta0,
 \qquad d_1P=(0,\delta).                                  \tag{1.3}
\]

Consequently

\[
 K^\bullet\simeq
 [O\xrightarrow\delta O]
 \oplus
 [O\xrightarrow\delta O][-1].                            \tag{1.4}
\]

This is an integral splitting; it does not divide by `2`, `p`, or
`zeta-1`.

## 2. Determinant cancellation

Equation (1.4) gives

\[
 H^1(K)=O/(\delta),
 \qquad H^2(K)=O/(\delta).                                \tag{2.1}
\]

The determinant-of-cohomology valuation is the alternating sum

\[
 -\operatorname {length}H^1+operatorname {length}H^2=0. \tag{2.2}
\]

Thus the two copies of the cyclotomic uniformizer do not give two units of
finite gain, or even one net unit.  Any scalar determinant which retains one
copy but omits the other is a truncation; its discarded dual term must be
charged in the comparison metric.

This is the derived form of determinant conservation in Note 556.

## 3. Why the rank-one character is still product-split

Although `s^p=a mu` is singular in total space, a fixed character line on
the complement has commuting scalar monodromies.  Its two-variable group
cohomology is therefore just the Koszul tensor product of the two scalar
monodromy maps.  Formula (1.4) shows that equal monodromy differences create
repeated adjacent torsion, not a nonsplit `d_2`.

Hence clause 3 of Note 868's acceptance criterion fails for an isolated
character line with its ordinary derived pushforward.

## 4. Remaining integral loophole

The full cyclic cover is naturally a module over `O[C_p]`.  Over the
fraction field it decomposes into character lines, but the corresponding
idempotents contain `1/p`; the integral augmentation filtration is not a
direct sum of those lines.  A possible nonsplit Bockstein can therefore
exist only before integral character diagonalization.

The next exact target is to compute the two-variable crossing complex of
the augmentation lattice

\[
 I=(\tau-1)\subset O[C_p]                                  \tag{4.1}
\]

and determine whether its filtered `d_2` retains one primitive
`O/(zeta-1)` class after the dual determinant contribution is included.  If
it again splits or its determinant is the source discriminant, the cyclic
node route closes completely.

