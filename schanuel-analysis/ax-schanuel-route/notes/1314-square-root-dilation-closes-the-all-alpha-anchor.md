# Square-root dilation closes the all-alpha anchor

## 1. Pass faithfully to a square-root Laurent ring

Put

\[
 R=\mathbf Q[\alpha,\alpha^{-1}],\qquad
 S=\mathbf Q[\beta,\beta^{-1}],\qquad \alpha=\beta^2. \tag{1.1}
\]

The ring `S` is finite free, hence faithfully flat, over `R`.  It is
therefore enough to prove that the augmented maximal-minor ideal becomes
the unit ideal over `S`.

This extension is a proof device; it does not assume that a preferred
square root of the hypothetical algebraic number has been chosen.

## 2. The exact radial dilation removes alpha from both exponentials

For a source column, Note 1284 gives the exact radial factors

\[
 X_1=s(1+w),\qquad X_2={\alpha(1+w)\over s},
 \tag{2.1}
\]

and

\[
 Y_1/2-1=e^{sw}-1,qquad
 Y_2/3-1=e^{\alpha w/s}-1.                       \tag{2.2}
\]

Make the invertible Laurent change

\[
                         s=\beta s',\qquad
                         w={w'\over\beta}.        \tag{2.3}
\]

Then

\[
 sw=s'w',\qquad {\alpha w\over s}={w'\over s'}, \tag{2.4}
\]

so both exponential Newton factors are independent of `alpha` and
`beta`.

Moreover

\[
 X_1=s'(\beta+w'),\qquad
 X_2={\beta+w'\over s'}.                         \tag{2.5}
\]

Thus both reflected orientations have the same amplitude coordinate

\[
                         \xi=\beta+w'.            \tag{2.6}
\]

On the three faces used by FACE-2, depth `d=0,1,2` contributes exactly
`xi^d`, times an invertible power of `s'` and the alpha-free exponential
factors in (2.4).

For packets with positive `r`, the centered factor is likewise

\[
 X_1X_2-\alpha=w'(2\beta+w'),                    \tag{2.7}

and its lowest `w'` coefficient is the unit `2beta`.  Hence the same
argument extends through the already proved amplitude-Newton triangular
changes; no new zero is introduced away from `beta=0`.

## 3. Jets and the anchor are two distinct amplitude nodes

The endpoint jets are taken at `w=0`, equivalently

\[
                         w'=0,\qquad \xi=\beta.   \tag{3.1}
\]

Translate the local coordinate by `eta=xi-beta=w'`.  On every finite
depth prefix,

\[
 \xi^d=(\beta+\eta)^d
       =\sum_{k=0}^d{d\choose k}\beta^{d-k}\eta^k. \tag{3.2}

The change from the depth basis `xi^d` to the centered monomial basis
`eta^k` is triangular with diagonal one.  The fixed-depth predecessor
property of Note 1297, the two boundary units of Note 1307, and the
Ferrers predecessor property of Note 1311 guarantee that (3.2) stays
inside every retained finite cap.  It is therefore a genuine unimodular
source change over `S`, not an infinite formal operation.

At the rational anchor `o=(0,0,1,1)`, both logarithmic coordinates vanish:

\[
                         X_1=X_2=0.               \tag{3.3}

On the radial blow-up chart (2.5), this is the exceptional divisor

\[
                         \xi=0,qquad \eta=-\beta. \tag{3.4}

Thus the jet rows are confluent coefficient functionals at `eta=0`, while
the extra anchor row is evaluation at the distinct point `eta=-beta`.

## 4. Pointed Ferrers interpolation contributes only a beta power

For any finite lower depth set, coefficient extraction at `eta=0` on the
monomials `1,eta,...` is triangular.  Replace one terminal coefficient
row by evaluation at `eta=-beta`.  Its Schur remainder is a nonzero
monomial

\[
                         (-\beta)^m               \tag{4.1}

\]

for the unique missing amplitude degree `m`.  Equivalently, this is the
two-node pointed confluent-Vandermonde factor between the nodes `0` and
`-beta`.

All other diagonal factors are precisely the already proved blocks:

* the rational and FACE-1 boundary comparisons are units (Note 1307);
* FACE-1 is nonzero in both signs (Notes 1304--1305);
* the ordinary FACE-2 body is nonzero in both signs (Note 1311);
* the exceptional `k=-1` exchange is `+/-1` (Note 1307);
* the higher tail packets are the unit triangular endpoint packets proved
  before Note 1297.

Consequently the augmented maximal-minor ideal over `S` contains a unit
times `beta^m`.  Since `beta` is invertible in `S`, that ideal is all of
`S`.

## 5. Reflection parity does not kill the pointed value

On the rational face, the two oriented anchor points in the exponential
Newton variables are

\[
                         x_0=-1/2,qquad y_0=-2/3. \tag{5.1}
\]

In the plus block the constant oriented pair has anchor value `2`, up to
the declared nonzero normalization.  In the minus block use one adjacent
oriented pair; its anchor value is proportional to

\[
                         x_0-y_0={1\over6}\ne0.  \tag{5.2}

\]

The rational lower set contains these predecessors, and the unit boundary
comparison preserves them.  Hence both parity blocks admit a pointed
minor with the nonzero factor (4.1).

In the original RREF basis this single pointed unit is spread among
several cofactors.  The exact coprime pairs in Note 1313 are the first
finite manifestations of the Bézout recombination induced by (3.2);
their individual positive roots are basis artifacts.

## 6. Descent and conclusion

Let `I` be the ideal in `R` generated by all augmented maximal minors.
Sections 2--5 prove

\[
                         IS=S.                    \tag{6.1}
\]

Faithful flatness gives `I=R`.  Therefore no nonzero specialization of
`alpha` can annihilate every anchor cofactor.  In particular this holds
for the hypothetical nonzero algebraic number
`alpha=log(2)log(3)`.

Thus

\[
 \boxed{\text{the ALPHA-UNIFORM ANCHOR COLOOP of Note 1296 holds.}} \tag{6.2}
\]

Together with Notes 1304--1311, this completes the local critical
FACE-1/FACE-2 normality and anchor separation theorem.  The next gate is
global: turn these local pointed minors into an auxiliary polynomial with
the required Jensen/height surplus, or into a stable exterior-power packet
meeting the Philippon threshold.

