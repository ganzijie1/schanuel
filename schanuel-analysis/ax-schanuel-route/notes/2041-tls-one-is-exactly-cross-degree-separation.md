# Note 2041. TLS one is exactly cross-degree separation

## 1. The first Tate--log case

Let

\[
 \tau=2\pi i,\qquad b=\log\alpha,qquad
 \alpha\in\overline{\mathbf Q}^{*}\text{ non-torsion}. \tag{1.1}
\]

Then \(b,\tau\) are linearly independent over \(\mathbf Q\), and
\(\mathrm {TLS}_1\) is the assertion

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(b,\tau)=2.                         \tag{1.2}
\]

For \(\alpha=2\), this is the algebraic independence of \(\log2\) and
\(\pi\).  Note 2037 shows that uniform TLS is equivalent to the full
algebraic-logarithm Schanuel statement.  This note identifies the exact
additional difficulty already at \(m=1\): it is not a relation inside one
homogeneous degree, but cancellation between different degrees.

## 2. Fixed-degree independence is already known

Gel'fond--Schneider gives

\[
 z={b\over\tau}\quad\text{transcendental}.              \tag{2.1}
\]

Indeed, if \(z\) were algebraic, it would be irrational because \(\alpha\)
is non-torsion, and the algebraic irrational power of \(-1\), using
\(\log(-1)=\pi i\), would give the algebraic number \(\alpha\), contrary to
Gel'fond--Schneider.

For every \(d\ge0\), consider the homogeneous period layer

\[
 V_d=\operatorname {span}_{\overline{\mathbf Q}}
 \{\tau^{d-j}b^j:0\le j\le d\}.                          \tag{2.2}
\]

If

\[
 \sum_{j=0}^d c_j\tau^{d-j}b^j=0,                       \tag{2.3}
\]

division by \(\tau^d\) gives \(\sum_jc_jz^j=0\).  By (2.1), every
\(c_j=0\).  Hence

\[
 \boxed{\dim_{\overline{\mathbf Q}}V_d=d+1}             \tag{2.4}
\]

unconditionally.  In particular all homogeneous polynomial relations,
of every degree and with algebraic coefficients, are already excluded.

## 3. Cross-degree separation

Define **WDS\(_D(\alpha)\)**, weight/degree separation through degree
\(D\), by

\[
 V_0\oplus V_1\oplus\cdots\oplus V_D
 \longrightarrow \mathbf C                              \tag{3.1}
\]

being an injective sum map.  Equivalently, whenever homogeneous forms
\(H_d\in\overline{\mathbf Q}[X,Y]\) of degree \(d\) satisfy

\[
 \sum_{d=0}^D H_d(\tau,b)=0,                             \tag{3.2}
\]

every \(H_d\) is zero.

Because (2.4) already gives injectivity inside each summand, WDS asks only
that different total degrees not cancel numerically.

The finite-degree equivalence is exact:

\[
 \boxed{\text{no nonzero }F\in\overline{\mathbf Q}[X,Y]
 \text{ of degree }\le D\text{ vanishes at }(\tau,b)}
 \Longleftrightarrow
 \boxed{\mathrm {WDS}_D(\alpha)}.                        \tag{3.3}
\]

Taking all \(D\),

\[
 \boxed{\mathrm {TLS}_1(\alpha)}
 \Longleftrightarrow
 \boxed{\mathrm {WDS}_D(\alpha)\text{ for every }D}.    \tag{3.4}
\]

## 4. The first genuinely open layer

The degree-one statement

\[
 c_0+c_1\tau+c_2b=0                                     \tag{4.1}
\]

is excluded by the inhomogeneous form of Baker's theorem.  Thus
\(\mathrm {WDS}_1\) is known.

At degree two, the within-layer relation

\[
 c_{20}\tau^2+c_{11}\tau b+c_{02}b^2=0                 \tag{4.2}
\]

is already excluded by (2.4).  The new problem is a cancellation

\[
 H_2(\tau,b)+H_1(\tau,b)+H_0=0,                         \tag{4.3}
\]

with at least two nonzero homogeneous pieces.  Neither Gel'fond--Schneider
nor the linear period theorem separates those pieces.  This is the first
cross-degree tensor-period obstruction.

The Roy--Waldschmidt homogeneous-quadratic boundary is consistent with this
ledger but does not settle (4.3): the difficult term is the inhomogeneous
mixing, not the pure quadratic layer.

## 5. Motivic interpretation and the exact missing symmetry

The monomials in \(V_d\) occur in tensor degree \(d\) of the Kummer/Tate
period matrix.  An algebraic \(\mathbf G_m\)-weight action on the *numerical
period ideal* would split (3.2) into its homogeneous components.  If that
ideal were stable under the scaling

\[
 (\tau,b)\longmapsto(\lambda\tau,\lambda b),             \tag{5.1}
\]

then a polynomial relation would imply all of its homogeneous components,
and (2.4) would finish TLS\(_1\).

The abstract motivic Galois group has such a weight grading, but invariance
of the ideal of the selected numerical comparison point is not automatic.
As Notes 2024 and 2033 emphasize, promoting the numerical ideal to a
motivic/torsor-stable ideal is a period-conjecture input.  Huber--Wüstholz
controls the original linear period space; it does not make relations among
all tensor powers homogeneous.

Thus the exact geometric target for TLS\(_1\) is:

> **Numerical weight descent.**  Every algebraic relation among
> \(1,\tau,b,\tau^2,\tau b,b^2,\ldots\) generates a relation ideal stable
> under the Tate weight action (5.1).

Together with Gel'fond--Schneider, numerical weight descent proves
TLS\(_1\).  In full strength over every tensor degree it is still
conjectural; stated as stability of all numerical period relations, it is a
special period-torsor assertion rather than a consequence of functional
Ax--Schanuel.

## 6. Consequences for auxiliary functions

Any Padé, Hermite, Catalan, or interpolation construction aimed at
\(\pi,\log2\) should be audited degree by degree:

1. improving a determinant entirely inside one \(V_d\) cannot address the
   remaining problem, because that layer is already independent;
2. the auxiliary packet must compare at least two total degrees;
3. after integerization, its small nonzero value must certify that a
   cross-degree cancellation such as (4.3) is impossible;
4. a common scalar normalization that preserves each \(V_d\) separately
   does not create weight descent.

This explains why separate irrationality measures for \(\pi\) and
\(\log2\) are insufficient for algebraic independence: they control
degree-one approximations, while TLS\(_1\) asks for uniform separation of
all cross-degree tensor layers.

