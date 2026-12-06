# The normalized return commutator is the framed basis invariant

## Status

- **THEOREM:** for a Frobenius extension with a declared retraction `ell` of
  the boundary subline, the normalized commutator
  `kappa_N=a^(-N) ell Phi^N-ell` vanishes on the subline and therefore
  descends canonically to the positive-slope quotient.
- **THEOREM:** consecutive commutators give the telescoping operator of Note
  800 in every splitting; the construction is invariant under basis change
  when the framing is transported.
- **AUDIT:** the unframed Frobenius extension can split integrally when the
  boundary has slope zero and the quotient has positive slopes.  The possible
  gain belongs to the framed pair `(P,ell)`, not to the bare extension matrix.
- **OPEN GATE:** prove that the marked relative Airy reduction functional is
  a canonical integral framing in the relative Dwork category and control its
  comparison under coordinate/phase normalization.

## 1. Framed Frobenius extension

Let `O` be a complete DVR and let

\[
 0\longrightarrow L\xrightarrow{i}P\xrightarrow{q}Q
 \longrightarrow0                                             \tag{1.1}
\]

be an exact sequence of finite free `O`-modules.  Let `Phi` be a Frobenius
operator preserving `L`, and suppose its action on `L` is the unit `a`.
Choose an `O`-linear retraction

\[
 \ell:P\longrightarrow L,\qquad\ell i=\operatorname{id}_L.  \tag{1.2}
\]

No Frobenius equivariance is assumed.  The datum (1.2) is the arithmetic
return framing.

For a linearized Frobenius iterate define

\[
 \kappa_N=a^{-N}\ell\Phi^N-\ell.                              \tag{1.3}
\]

On the boundary line,

\[
 \kappa_N i=a^{-N}\ell\Phi^N i-\ell i
 =a^{-N}a^N-1=0.                                              \tag{1.4}
\]

Hence there is a unique descended functional

\[
 \bar\kappa_N:Q\longrightarrow L,
 \qquad \kappa_N=\bar\kappa_N q.                              \tag{1.5}
\]

This definition does not choose a complement to `L`.

## 2. Consecutive framed commutator

Choose any splitting compatible with `i` and write

\[
 \Phi=\begin{pmatrix}a&c\\0&F\end{pmatrix},
 \qquad \ell=(1,0).                                          \tag{2.1}
\]

Then (1.5) is represented by the normalized return row `u_N` of Note 800,
and

\[
 \boxed{\bar\kappa_{N+1}-\bar\kappa_N
       =a^{-N-1}cF^N.}                                       \tag{2.2}
\]

Thus (2.2) is not merely a formula for the upper-right block of one chosen
matrix.  It represents the difference of two canonically descended framed
commutators.

The semilinear version replaces `a^N` by its sigma-norm and `Phi^N` by the
iterated semilinear operator.  Equation (1.4) remains literal after the
source and target twists are identified, so the descended map remains
canonical.

## 3. Gauge invariance and the apparent splitting paradox

Because the slopes of `Q` are positive and `a` is a unit, the Sylvester
operator

\[
 T(u)=au-uF                                                   \tag{3.1}
\]

is often invertible on the integral row lattice: formally

\[
 T^{-1}(c)=a^{-1}c\sum_{j\ge0}(a^{-1}F)^j.                    \tag{3.2}
\]

An upper-triangular gauge can then kill the block `c`.  This shows that the
bare extension of Frobenius modules may split integrally; slope separation by
itself does not create an invariant off-diagonal divisor.

There is no contradiction with (2.2).  The same gauge changes the coordinate
row representing `ell`.  If `c` becomes zero, `ell` acquires a quotient
component, and the abstract maps (1.3)--(1.5) are unchanged.  Conversely, if
one resets `ell` to `(1,0)` after the gauge, one has changed the framed
object, not simplified the original one.

Therefore the relevant object is

\[
 (P,\Phi,i,\ell),                                             \tag{3.3}
\]

not `(P,Phi,i)` alone.  Any Fitting determinant must include the declared
return map and must transform it together with the module basis.

## 4. The marked relative Airy framing

In Note 799, the relative complex has a phase-fixed polynomial reduction

\[
 H^1_{\rm rel}
 =\langle e_0=\varepsilon,e_1=dz,e_2=z,dz\rangle,            \tag{4.1}
\]

and the declared return is coefficient extraction

\[
 \ell(e_0)=1,\qquad\ell(e_1)=\ell(e_2)=0.                    \tag{4.2}
\]

The monic cubic phase, affine coordinate `z`, and marked point `z=1` make
(4.1) an algebraic normal form; its de Rham horizontality defect is the unit
row `(0,0,-1)dx`.  This is considerably more rigid than choosing an arbitrary
fibre covector.

What remains to be proved at a finite place is that Dwork reduction admits a
compatible integral version of (4.1)--(4.2), including the `pi` rescaling.
If changing from de Rham monomial reduction to a Frobenius-stable lattice
requires a nonunit matrix, its determinant and the transformed size of `ell`
must be charged.  Only after that audit can (2.2) be counted as net slope.

## 5. Minimal acceptance criterion

For one good prime and one stable integral relative lattice, prove:

1. `ell` is integral and primitive;
2. the boundary inclusion `i` is saturated;
3. the descended first commutator `bar kappa_1` is nonzero on the Airy
   isocrystal;
4. its projection to at least one positive-slope graded piece is nonzero,
   with lattice content bounded independently of the Frobenius level (Note
   804 shows that primitivity is stronger than the asymptotic argument
   needs); and
5. the determinant construction uses `bar kappa_(N+1)-bar kappa_N` as a
   declared map, so upper-triangular gauges transport rather than erase it.

Under these conditions the slope estimate of Note 800 is basis-invariant and
legitimate.  Without item 1 or 5, an apparent off-diagonal valuation can be a
coordinate artifact.

## 6. Verdict

`PROVED`: the multilevel return operator is a canonical invariant of a
framed Frobenius extension and descends to the Airy quotient.

`PROVED`: the bare slope-separated Frobenius extension is insufficient; it
may split integrally.

`OPEN`: integral geometric construction and primitivity of the marked return
framing in relative Dwork cohomology.
