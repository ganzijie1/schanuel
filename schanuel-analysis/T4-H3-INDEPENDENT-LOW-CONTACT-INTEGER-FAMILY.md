# Independent low-contact integral exponential-polynomial family

Date: 2026-11-28

## 0. Verdict

**Update.** Saturating the rational span of the `L` short vectors and then
using the successive-minima basis lemma produces a short basis of a
primitive rank-`L` sublattice with the same asymptotic height. Thus the gcd
of all maximal Pluecker minors can be forced to one. This still does not
force any individual minor to be `+/-1`; see
`T4-H3-ANCHORED-PLUCKER-NONDEGREE-INVARIANT.md`.

The parameter window

\[
 L=t,\qquad m=d=t^2,\qquad Q=md=t^4,
 \qquad N=t^3,qquad C=N/Q=t^{-1}                 \tag{0.1}
\]

does admit `L` linearly independent primitive integer exponential
polynomials, each vanishing to order at least `N`, with

\[
 \log H
 =O\!\left(\frac{N^2\log N}{Q}+\log Q\right)
 =O(t^2\log t)=o(N).                                \tag{0.2}
\]

Therefore the family satisfies the requested bound

\[
 \log H=O(N^2/Q)+o(N).                              \tag{0.3}
\]

The proof is an integer-kernel lattice argument using the exact confluent
jet matrix, its saturated kernel, the kernel covolume formula, Hadamard, and
Minkowski's second theorem.  It is an existence theorem; it does not provide
preassigned coefficient-one anchors.  It also does **not** prove the sharper
capacity-scale upper bound `O(N^2/Q)=O(t^2)`: the present construction loses
one factor `log N`.

```text
JET_MATRIX_ROW_RANK_N:                              PROVED
KERNEL_LATTICE_RANK_Q_MINUS_N_AND_SATURATED:       PROVED
L_INDEPENDENT_PRIMITIVE_INTEGER_OBJECTS:           PROVED
NONZERO_MARKED_L_BY_L_MINOR:                       PROVED_EXISTENTIAL
HEIGHT_O_N_IN_T_WINDOW:                            PROVED
REQUESTED_O_N2_OVER_Q_PLUS_o_N:                    PROVED
SHARP_HEIGHT_O_N2_OVER_Q:                          OPEN
PREASSIGNED_UNIT_ANCHOR_FOR_EACH_OBJECT:           NOT_PROVED
PRIMITIVE_RANK_L_SUBLATTICE:                       PROVED_BY_SATURATION_UPDATE
SCHANUEL_PROVED:                                   FALSE
```

## 1. Exact coefficient space and contact equations

Let

\[
 \mathcal E_{m,d}
 =\left\{\sum_{j=0}^{m-1}\sum_{r=0}^{d-1}
             x_{j,r}z^re^{jz}:x_{j,r}\in\mathbf Z\right\}. \tag{1.1}
\]

For `0<=h<N`, its `h`-th derivative at zero is

\[
 \sum_{j,r}A_{h;(j,r)}x_{j,r},\qquad
 A_{h;(j,r)}=
 \begin{cases}
 (h)_rj^{h-r},&h\ge r,\\
 0,&h<r.
 \end{cases}                                        \tag{1.2}
\]

Write `A=A(m,d,N)` for this `N` by `Q` integer matrix.  The `Q` functions
`z^r e^{jz}` form the standard fundamental system for

\[
 \prod_{j=0}^{m-1}(D-j)^d.                          \tag{1.3}
\]

Their first `Q` derivatives have a nonzero confluent Vandermonde
determinant.  Hence every prefix of at most `Q` rows has full row rank.  In
particular, when `N<Q`,

\[
 \operatorname{rank}_{\mathbf Q}A=N.                \tag{1.4}
\]

The contact lattice

\[
 \Lambda=\ker(A:\mathbf Z^Q\to\mathbf Z^N)         \tag{1.5}
\]

is saturated: if `kx` belongs to `Lambda` for a nonzero integer `k`, then
`kAx=0` in the torsion-free group `Z^N`, so `Ax=0`.  Thus

\[
 R:=\operatorname{rank}\Lambda=Q-N.                 \tag{1.6}

Every vector in `Lambda` gives an integer exponential polynomial of contact
at least `N`.

## 2. Kernel covolume

Let `Delta_N(A)` be the gcd of the nonzero maximal minors of `A`.  The exact
kernel-lattice covolume formula is

\[
 \det\Lambda
 =\frac{\sqrt{\det(AA^T)}}{\Delta_N(A)}
 \le\sqrt{\det(AA^T)}.                              \tag{2.1}
\]

For `0<=h<N`, `0<=j<m`, and `0<=r<d`, with `N>=m,d`,

\[
 |A_{h;(j,r)}|
 \le N^r m^{h-r}\le N^h\le N^{N-1}=:B.            \tag{2.2}
\]

Every row therefore has Euclidean norm at most `sqrt(Q)B`.  Hadamard gives

\[
 \log\det\Lambda
 \le N\left(\log B+\frac12\log Q\right).           \tag{2.3}

The divisor `Delta_N(A)` can only improve this estimate.  No unproved claim
about its size is used.

## 3. Simultaneously short independent vectors

Let `lambda_1<=...<=lambda_R` be the Euclidean successive minima of
`Lambda`.  Minkowski's second theorem gives

\[
 \prod_{i=1}^R\lambda_i
 \le\frac{2^R}{\operatorname{vol}B_2^R}\det\Lambda. \tag{3.1}

The cube `[-1/sqrt(R),1/sqrt(R)]^R` lies in the Euclidean unit ball, so

\[
 \frac{2^R}{\operatorname{vol}B_2^R}\le R^{R/2}.   \tag{3.2}

Every nonzero integer vector has Euclidean norm at least one.  Consequently,
for `1<=L<=R`,

\[
 \lambda_L^{R-L+1}
 \le\prod_{i=1}^R\lambda_i.                         \tag{3.3}

Equations (2.3)--(3.3) produce `L` independent vectors
`x_1,...,x_L in Lambda` with

\[
 \log\|x_l\|_\infty
 \le
 \frac{
  N(\log B+\tfrac12\log Q)+\tfrac12R\log R
 }{R-L+1}.                                          \tag{3.4}

Dividing each vector by the gcd of its coordinates preserves integrality,
contact, and linear independence, and can only decrease height.  Hence all
`x_l` may be chosen primitive.

Because the coefficient vectors have rank `L`, their `L` by `Q` matrix has
some nonzero `L` by `L` minor.  The corresponding distinct coefficient
coordinates `(j,r)` are existential marked coordinates certifying the
family's independence.  This is weaker than prescribing the marks in
advance or forcing the marked minor to be a unit.

Finally, linear independence of coefficient vectors equals linear
independence of the analytic functions because the basis in (1.1) is
linearly independent.

## 4. Specialize to the proposed window

Insert (0.1) into (3.4).  Since

\[
 R=t^4-t^3=t^3(t-1),\qquad L=t,qquad
 \log B\le(t^3-1)\log(t^3),                         \tag{4.1}

one obtains

\[
 \log H
 =O(t^2\log t)+O(\log t).                       \tag{4.2}

In particular,

\[
 \frac{\log H}{N}=O\left(\frac{\log t}{t}\right)
 \longrightarrow0.                                 \tag{4.3}

Since `N^2/Q=t^2`, equation (4.2) is exactly

\[
 \log H=O((N^2/Q)\log N)=O(N^2/Q)+o(N),            \tag{4.4}

where the logarithmic term is absorbed only by the explicitly allowed
`o(N)`.  It must not be silently called `O(N^2/Q)`.

For the cross-object Wronskian of the companion audit, `N=t^3>=L-1`, so the
contact tax is valid.  Summing (4.2) over `L=t` objects gives total input
height `O(t^3 log t)=o(t^4)=o(sum N_l)`.  The derivative Hadamard tax remains
`O(t^2 log t)`.  Thus this existence theorem supplies the previously
conditional height resource window at its stated `o(N)` precision.

## 5. What remains open

The theorem does not yet supply the arithmetic data needed for Schanuel:

1. a fixed coefficient equal to `1` in every vector;
2. a preassigned unimodular marked `L` by `L` minor;
3. a preassigned unit minor (rank-`L` primitivity gives only gcd one);
4. compatibility with distinct endpoint anchors or product-formula phases;
5. the determinant-native arithmetic zero estimate isolated previously;
6. removal of the logarithmic loss to reach the sharp capacity scale.

Primitivity means only that each row has coordinate gcd one.  It does not
imply that any chosen coordinate is `+/-1`, nor that the family spans a
primitive rank-`L` sublattice.  Those stronger conditions require a
Pluecker/Fitting or inhomogeneous lattice argument.

## 6. Reproduction

Run

```powershell
python computations/check_t4_h3_independent_low_contact_integer_family.py
```

The checker verifies exact row rank and HNF kernel vectors for `t=2,3`,
primitive independent rows, nonzero contact, and the asymptotic bound through
`t=512`.  The proof for all `t` is the lattice argument above; no large
matrices are constructed.
