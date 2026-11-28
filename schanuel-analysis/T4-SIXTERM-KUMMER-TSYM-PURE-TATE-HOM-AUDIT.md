# T4 six-term Kummer-to-eta pure-Tate Hom audit

## 0. Scope and verdict

Let `K=M(3)` be the non-split Kummer mixed Tate object attached to the unit
`3`, with convention

\[
  0\longrightarrow \mathbf Q(1)\longrightarrow K
   \longrightarrow\mathbf Q(0)\longrightarrow0,
\]

and period matrix, up to the usual normalization,

\[
  \begin{pmatrix}1&\log 3\\0&2\pi i\end{pmatrix}.
\]

For the eta determinant put

\[
  H=h+1,\qquad m_h=\frac{3h(h+1)}2,
  \qquad\Lambda_h=\mathbf Q(m_h).
\]

The complete Kummer tensor category does contain pure Tate quotients of
tensor powers.  They arise from alternating determinant directions.  The
polynomial coordinate `q(log 3)^H`, however, lies in the commutative,
fully symmetric Veronese direction.  Every positive Tate projection obtained
from determinant contractions vanishes on that direction.  Thus the
Wronskian orientation does **not** automatically land in `Lambda_h`.

This conclusion is stronger than the observation that the determinant of a
Kummer period matrix forgets `log 3`: it computes all relevant pure
Hodge/Galois/mixed-Tate Hom spaces and identifies the exact representation
component that is missing.

## 1. Weight filtration of one Kummer object

Choose graded symbols `e_0,e_1` with

\[
  \operatorname{gr}_0^W K=\mathbf Q(0)e_0,
  \qquad
  \operatorname{gr}_{-2}^W K=\mathbf Q(1)e_1.
\]

The Kummer unipotent operator has the form

\[
  N(e_0)=e_1,\qquad N(e_1)=0.
\]

The nonzero class of `3` means that this extension is non-split.  The
off-diagonal period `log 3` is extension data; it is not a period of an
independent pure line.

## 2. Symmetric and tensor powers

### 2.1 Symmetric powers

For `n>=0`,

\[
 \operatorname{gr}_{-2k}^W\operatorname{Sym}^nK
 \simeq\mathbf Q(k),\qquad 0\leq k\leq n,
\]

with multiplicity one.  In the monomial basis

\[
 u_k=e_0^{n-k}e_1^k,
\]

the unipotent operator is

\[
 N(u_k)=(n-k)u_{k+1}.
\]

Consequently all `Q(k)` occur as **graded subquotients**, but they are not
all quotients of the mixed object.  There is a canonical top-weight quotient

\[
 \operatorname{Sym}^nK\twoheadrightarrow\mathbf Q(0),
\]

and a deepest subobject `Q(n)`, but for the non-split Kummer object

\[
 \operatorname{Hom}_{MT}(\operatorname{Sym}^nK,\mathbf Q(k))
 =\begin{cases}
   \mathbf Q,&k=0,\\
   0,&1\leq k\leq n.
  \end{cases}                                      \tag{2.1}
\]

Indeed, a weight-compatible functional to `Q(k)` can see only `u_k`, while
unipotent invariance forces it to vanish on `N(u_{k-1})`, a nonzero multiple
of `u_k`.

At the associated-graded level the answer is different:

\[
 \operatorname{Hom}_{\rm pure}
   (\operatorname{gr}_{-2r}^W\operatorname{Sym}^nK,\mathbf Q(k))
 =\begin{cases}\mathbf Q,&r=k,\\0,&r\ne k.\end{cases} \tag{2.2}
\]

Equation (2.2) is a map from a graded subquotient, not a splitting or
projection of the original mixed object.

### 2.2 Full tensor powers

For a full tensor power,

\[
 \operatorname{gr}_{-2k}^W K^{\otimes n}
 \simeq\mathbf Q(k)^{\binom nk}.
\]

The diagonal unipotent operator is the Boolean-lattice up operator.  Its map
from degree `k-1` to degree `k` has maximal rank.  Therefore

\[
 \dim\operatorname{Hom}_{MT}(K^{\otimes n},\mathbf Q(k))
 =\max\left\{\binom nk-\binom n{k-1},0\right\},       \tag{2.3}
\]

where `binom(n,-1)=0`.  In particular a positive pure Tate quotient exists
exactly when

\[
 0<k\leq\lfloor n/2\rfloor.
\]

Representation-theoretically,

\[
 K^{\otimes n}
 =\bigoplus_{j=0}^{\lfloor n/2\rfloor}
   \left(\operatorname{Sym}^{n-2j}K\otimes(\det K)^j\right)
   \otimes [n-j,j],                                  \tag{2.4}
\]

over `Q`, with

\[
 det K=\mathbf Q(1),
 \qquad
 \dim[n-j,j]=\binom nj-\binom n{j-1}.
\]

Projection of the symmetric factor to `Q(0)` then gives the Tate quotient
`Q(j)`.  Thus every positive Tate map in (2.3) contains `j` alternating
pairings.  When `n=2j`, these are the familiar complete determinant
contractions; their dimension is the Catalan number.

The same formulas hold for rational pure Hodge structures and for the
associated graded of the l-adic Galois realization:

\[
 \operatorname{Hom}(\mathbf Q(r),\mathbf Q(k))=0
 \quad(r\ne k).
\]

For the actual mixed Galois representation, invariance under its Kummer
unipotent radical imposes exactly the kernel/cokernel condition in (2.3).
Over `G_Q`, unequal Tate characters do not create additional maps.

## 3. The finite polynomial owner

To carry every polynomial of degree at most `A`, it is enough to use

\[
 \mathcal P_A(K)=\bigoplus_{r=0}^A\operatorname{Sym}^rK.
\]

The period coefficient of the Veronese vector

\[
 v_L=e_0+L e_1,\qquad L=\log3,
\]

in `Sym^r K` contains `L^r`.  Hence

\[
 q(L)=\sum_{r=0}^A a_rL^r
\]

is a matrix coefficient of `P_A(K)`.  Its `H`-th power is carried by

\[
 \mathcal P_A(K)^{\otimes H},
\]

or, after commutative multiplication, by

\[
 \mathcal P_{AH}(K).
\]

Write `d=deg(q)` and

\[
 q(V)^H=\sum_{n=0}^{dH}b_nV^n,
 \qquad
 b_n=\sum_{r_1+\cdots+r_H=n}a_{r_1}\cdots a_{r_H}.   \tag{3.1}
\]

The formal Kummer-weight components are

\[
 \operatorname{gr}_{-2n}^W(q(L)^H)=b_n\,\xi^n,
 \qquad0\leq n\leq dH,                              \tag{3.2}
\]

where `xi` denotes the degree-one extension coordinate.  The maximal
Kummer-degree, hence lowest-weight, coefficient is

\[
 b_{dH}=a_d^H.                                       \tag{3.3}
\]

If `s=min{r:a_r!=0}`, the highest-weight nonzero component has weight
`-2sH` and coefficient `a_s^H`.  This wording avoids the common ambiguity:
"top polynomial degree" means (3.3), whereas the top of the increasing
weight filtration is the least nonzero degree.

These components exist canonically only in the associated graded.  A
numerical sum of periods from different weights is not automatically a
vector in one of them.

## 4. Comparison with the eta Tate exponent

The target is `Q(m_h)`.  Pure Hodge or pure Galois weight compatibility can
select only the component

\[
 n=m_h=\frac{3hH}{2}.                                \tag{4.1}
\]

Thus the associated-graded polynomial has a candidate `Q(m_h)` component
only if

\[
 dH\geq m_h\quad\Longleftrightarrow\quad d\geq3h/2. \tag{4.2}
\]

But (4.2) merely identifies a graded subquotient.  A genuine mixed-Tate map
from the full symmetric polynomial owner to `Q(m_h)` is zero for `h>0` by
(2.1).

If one refuses commutative multiplication and keeps the complete tensor
owner, a nonzero pure-Tate map to `Q(m_h)` requires at least

\[
 n\geq2m_h=3hH.                                      \tag{4.3}
\]

Since the available tensor degree is at most `AH`, a necessary ambient-size
condition is

\[
 A\geq3h.                                            \tag{4.4}
\]

Even when (4.4) holds, the maps in question are alternating determinant
contractions, not evaluation of the symmetric polynomial component selected
in (4.1).

## 5. Why the Wronskian orientation is not pure Tate

The Roy/Rees determinant supplies

\[
 \det(G_{\rm Rees})\left(\prod_{j=0}^{H-1}j!\right)
 q(\log3)^H.
\]

The Kummer-dependent factor repeats the same Veronese vector `v_L` in every
slot.  Every positive Tate quotient in (2.3) contains at least one
alternating contraction, but

\[
 v_L\wedge v_L=0.                                    \tag{5.1}
\]

More generally all transvectants between powers of the same rank-one binary
form vanish.  Hence every positive pure-Tate projection of the complete
tensor owner annihilates the symmetric Kummer orientation of
`q(L)^H`.

This is not repaired by the fact that the outer Roy construction is called
a Wronskian.  Its column determinant is taken in the coefficient/jet module;
the residual Kummer factor is the scalar `q(L)^H`, with the **same** Kummer
orientation in all `H` columns.  No Kummer alternating determinant is
created.

Conversely, inserting `m_h` copies of `det K=Q(1)` would create the correct
Tate twist, but its period is a power of `2 pi i` and its triangular
determinant discards `log3`.  It does not send the actual Wronskian scalar to
the eta determinant.

Therefore:

```text
KUMMER_POLYNOMIAL_OWNER_THROUGH_DEGREE_A:       P_A(K)
Q_LOG3_POWER_H_MAX_KUMMER_DEGREE:               A*H
ASSOCIATED_GRADED_Q(m_h)_COMPONENT_REQUIRES:    A >= 3*h/2
FULL_TENSOR_PURE_Q(m_h)_QUOTIENT_REQUIRES:      A >= 3*h
SYMMETRIC_POWER_HOM_TO_Q(m_h), h>0:             ZERO
FULL_TENSOR_POSITIVE_TATE_MAPS:                 ALTERNATING_DETERMINANT_TYPE
WRONSKIAN_KUMMER_ORIENTATION:                    FULLY_SYMMETRIC_VERONESE
POSITIVE_TATE_PROJECTION_OF_WRONSKIAN_FACTOR:    ZERO
AUTOMATIC_DESCENT_TO_ETA_DETERMINANT:            FALSE
ROY_KUMMER_ETA_ADELIC_COMPARISON:                OPEN
SCHANUEL_PROVED:                                 FALSE
```

## 6. Exact missing datum

A successful construction cannot be only a pure projection of the present
Kummer tensor.  It must add a geometric map that couples the Roy jet
orientation to `m_h` genuine alternating/Tate directions while preserving
the numerical `q(log3)^H` coefficient, and it must do so in all realizations
with the same rational section and finite lattices.  Without such a map,
taking the associated-graded `Q(m_h)` component either keeps only one
homogeneous coefficient `b_{m_h}` or annihilates the symmetric orientation;
neither operation reproduces the full small value `q(log3)^H`.

The attached checker verifies (2.3), the symmetric-power no-projection
statement, the coefficient formula and extremal weights in (3.1)--(3.3),
the eta degree thresholds, and the alternating annihilation (5.1).

