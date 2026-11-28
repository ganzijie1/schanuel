# Monic marked PM-Basis recursion audit

Date: 2026-11-28

## 0. Verdict

Put \(t=y\) and \(L(t)=\log(1+t)=z\).  The monic formal-group contact
problem is the order-basis problem for

\[
 f_s=(1,L,\ldots,L^{s-1},-t^s)^T
\]

with shift \(\sigma=(0,\ldots,0,s-1)\).  There is an exact marked block
version of the PM-Basis recursion.  If its two rational factors have the
form

\[
 P_i=\begin{pmatrix}K_i&0\\ b_i&1\end{pmatrix},
\]

then

\[
 P_2P_1=
 \begin{pmatrix}K_2K_1&0\\ b_2K_1+b_1&1\end{pmatrix}.       \tag{0.1}
\]

Thus a marked rational divide-and-conquer can preserve the literal monic
marker at every split, provided the factors are chosen in the marked direct
sum described below.  This is stronger than merely recovering monicity at
the end.
It still does not prove the required integer height inequality: separately
clearing and primitively normalizing the rows of the two rational factors
replaces their lower-right entries by grades \(g_1,g_2\), and the raw
product marker is \(g_1g_2\), not one.  Saturating only after the product
can reduce this number, but no standard PM-Basis theorem bounds the
Archimedean norm of the required cross-row cancellation.

```text
RATIONAL_MARKED_BLOCK_RECURSION:                    PROVED
MONICITY_UNDER_RATIONAL_PM_PRODUCTS:                PROVED
FACTORWISE_INTEGER_ROW_CLEARING_PRESERVES_GRADE_ONE: FALSE
SUBQUADRATIC_GLOBAL_HEIGHT_BOUND:                   OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Exact identification of the approximant problem

Write

\[
 F(z,y)=y^s+\sum_{k<s}\sum_{r<s}b_{k,r}z^r y^k.
\]

Grouping by powers of \(z=L(t)\) gives

\[
 F(L(t),t)=t^s+\sum_{r<s}D_r(t)L(t)^r,
 \qquad D_r(t)=\sum_{k<s}b_{k,r}t^k.                \tag{1.1}
\]

Hence a row \(p=(D_0,\ldots,D_{s-1},d)\) is an order-\(N\)
approximant of \(f_s\) exactly when

\[
 \sum_{r<s}D_rL^r-dt^s=0\pmod {t^N}.                \tag{1.2}
\]

The shifted bound \(\operatorname{rdeg}_\sigma p<s\) is precisely
\(\deg D_r<s\) and \(\deg d\le0\).  The desired affine slice is \(d=1\).

## 2. The marked split recurrence

Let \(N=m+n\).  Suppose \(P_1\) is a shifted order basis of \(f_s\) to
order \(m\), and form its residual column

\[
 R_1=t^{-m}P_1f_s\pmod {t^n}.                       \tag{2.1}
\]

If \(P_2\) is an order-\(n\) basis of \(R_1\), using as its shift the
shifted row degrees of \(P_1\), then \(P_2P_1\) is an order-\(N\) basis.
This is the usual PM-Basis split, but (0.1) records additional marked
information that the usual determinant-degree statement omits.

There are two separate reasons that marked factors are available.  First,
the known integral solvability of the full contact equations supplies a
row \(p_*\) with last coordinate one; the same row is an approximant at
every shorter prefix.  Over \(\mathbf Q[t]\), if \(M_m\) is the order-\(m\)
approximant module and \(M_m^0\) is the kernel of its last-coordinate map,
then

\[
 M_m=M_m^0\oplus\mathbf Q[t]p_*.                    \tag{2.2}
\]

Indeed, \(p-p_s p_*\in M_m^0\) for every \(p\in M_m\).  Choosing a basis
of (2.2) produces a marked \(P_1\).  The usual order-basis factorization,
applied with marked bases at both orders, gives a marked residual factor
\(P_2=P_NP_1^{-1}\), since marked block matrices and their inverses form a
subgroup.  This proves existence of the all-order marked rational split;
it does not assert that an arbitrary PM-Basis implementation selects it.

Second, in the exact scalar M-Basis implementation used by the checker,
the balanced pivot staircase increments only the first \(s\) rows throughout
the audited ranges.  The last row is never used as a discrepancy pivot.
Starting from the identity, this has two consequences at every audited
prefix:

1. the first \(s\) rows keep zero in the marked column;
2. the last row changes only by combinations of those rows, so its marked
   entry remains the constant one.

The same statement holds in the audited residual problems with the inherited
shift.  Equation (0.1) then proves exact preservation through their recursive
products.  The checker verifies this directly at the half split for
\(4\le s\le8\), including every order condition and the coefficientwise
formula for the last row.

The pivot-staircase assertion is independently audited for all tested
prefixes in the shifted-Popov report (through \(s=10\)); it is not promoted
here to an all-\(s\) theorem.  What is new here is the marked block law under
the actual residual split and the direct-sum existence argument (2.2).

There is an equivalent exact coefficient-lattice recurrence.  Let \(A_m\)
be the first \(m\) contact rows, \(c_m\) the endpoint column, and

\[
 \mathcal L_m=\{x:A_mx=-c_m\},\qquad
 \mathcal K_m=\ker A_m.
\]

For \(x\in\mathcal L_m\), let \(r_{m,n}(x)\) be its next \(n\) residual
coordinates and let \(\rho_{m,n}\) be the restriction of the same tail rows
to \(\mathcal K_m\).  Then exactly

\[
 \mathcal L_{m+n}
 =\{x+u:u\in\mathcal K_m,
              \ \rho_{m,n}(u)=-r_{m,n}(x)\}.        \tag{2.3}
\]

Because the full system is solvable, the right side is nonempty for every
\(x\in\mathcal L_m\): subtract \(x\) from any full solution.  But computing
that correction requires the whole kernel \(\mathcal K_m\) and its tail
map.  Therefore a recursion that retains only one short partial monic row
and discards the kernel directions is not exact; the full kernel/coset data,
or an equivalent marked order basis, must be retained.

## 3. Why the natural integral recursion fails

Over \(\mathbf Q[t]\), the bottom-right one in (0.1) is literal.  Let
rowwise denominator clearing followed by primitive normalization turn the
marked rows of \(P_1,P_2\) into integral rows with endpoint grades
\(g_1,g_2\).  Because all unmarked rows have zero marked coordinate, the
bottom-right entry of the product of these separately normalized integral
matrices is exactly

\[
 g_2g_1.                                             \tag{3.1}
\]

Whenever either grade is greater than one, factorwise fraction-free
normalization has left the grade-one affine slice.  Dividing the final row
by its total content is legitimate only when that content contains the full
product in (3.1); in general it need not.  Recovering grade one instead
requires saturation using combinations of several rows.  Such combinations
are controlled by local Fitting ideals, not by rational shifted degrees.

At the half splits checked exactly, the second-factor grades for
\(s=4,5,6,7,8\) are respectively

\[
 1,\ 8,\ 16,\ 36,\ 729.
\]

After multiplying the separately primitive factors and primitively reducing
the resulting marked row, the grades are \(1,8,16,36,729\).  By contrast,
primitive reduction of the rational product gives \(1,1,2,1,81\).  The
drop at \(s=5,7\) proves that factor grades are not multiplicative after
global cancellation; the remaining grades at \(s=6,8\) prove that primitive
normalization of a single product row still need not recover the known
grade-one affine element in the whole module.

This pinpoints the needed arithmetic state at a PM split:

\[
 (P_i,\ I_i^{\rm mark},\ \operatorname{Sat}_{\mathbf Z}M_i,
 \ \|\cdot\|_\infty),                               \tag{3.2}
\]

where \(I_i^{\rm mark}\) is the image ideal of the endpoint coordinate.
The recurrence must prove that cross-factor saturation restores
\(I^{\rm mark}=\mathbf Z\) while producing a representative of norm
\(\exp(o(s^2))\).  Standard PM-Basis multiplication proves neither part of
that metric assertion.

## 4. Consequence for the main strategy

The natural rational scheme does **not** fail: it gives a clean exact
carrier for monicity and isolates the affine update \(b_2K_1+b_1\).  The
natural *integer row-clearing* scheme fails.  Therefore the next useful
object is not another field-valued Popov normalization, but a marked
saturated PM tree whose internal nodes perform cross-row Smith/Fitting
cancellation before measuring height.

The exact recurrence (0.1) also shows where a prospective subquadratic
estimate must enter.  It is enough to bound the primitive saturated version
of the affine convolution \(b_2K_1+b_1\); bounds for the entire order basis
are stronger than necessary.

## 5. Reproduction

Run

```powershell
python computations/check_t4_h3_monic_marked_pm_basis.py
```

The checker uses exact rational arithmetic, stores only truncated scalar
series and small polynomial matrices, verifies the two-stage residual
factorization for \(4\le s\le8\), checks the marked block identity, and
exhibits nontrivial factor grades after rowwise primitive clearing.
