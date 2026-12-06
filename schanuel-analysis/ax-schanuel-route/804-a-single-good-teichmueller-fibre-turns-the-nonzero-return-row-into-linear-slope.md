# A single good Teichmueller fibre turns the nonzero return row into linear slope

## Status

- **THEOREM:** the nonzero overconvergent return row of Note 803 is nonzero
  at some Teichmueller parameter of finite degree.
- **THEOREM:** at that fixed fibre there is a Frobenius-stable framed lattice
  with saturated boundary line, primitive return functional, and integral
  nonzero Frobenius return row.
- **THEOREM:** nonprimitivity of that row contributes only a fixed content;
  consecutive normalized levels still acquire linear valuation from the
  positive Airy slopes.
- **REDUCTION:** the local Airy `F`-isocrystal gate is closed at the
  asymptotic level needed by the determinant method.  The next gate is the
  strict global comparison from this fixed local framed row to the circuit
  Hermite/Fitting complex.

## 1. Choosing a good arithmetic fibre

Let

\[
 c(a)=(c_1(a),c_2(a))                                      \tag{1.1}
\]

be the overconvergent row constructed in Note 802.  Note 803 proves that it
is not identically zero.  Hence at least one component belongs nontrivially
to a dagger algebra: it converges on a disk of radius strictly greater than
one.

A nonzero one-variable analytic function on such a disk has only finitely
many zeros in the closed unit disk.  There are infinitely many
Teichmueller points when finite residue extensions are allowed.  Therefore
one may choose a finite-degree Teichmueller point `a_0` such that

\[
 c(a_0)\ne0.                                                \tag{1.2}
\]

After taking the residue-degree iterate, Frobenius is linear over a finite
extension `K/Q_p(pi)`.  Denote the resulting framed fibre by

\[
 0\longrightarrow L\longrightarrow P\longrightarrow Q
 \longrightarrow0,
 \qquad
 \Phi=\begin{pmatrix}u&c\\0&F\end{pmatrix},                \tag{1.3}
\]

where `u` is a unit and `Q` is the rank-two cubic Airy isocrystal.  Haessig's
fibre calculation gives two strictly positive slopes; for `p=1 mod 3` they
are `1/3` and `2/3`, and in the other congruence class they are still
strictly between zero and one.

## 2. A framed stable lattice always exists at the fixed fibre

Choose the fraction-field splitting singled out by the marked return
functional `ell`, so `ell=(1,0)` in (1.3).  Since all slopes of `F` are
nonnegative, choose an `F`-stable lattice `Q_0` in `Q`.  The row

\[
 c:Q_0\longrightarrow K
\]

has a finite denominator.  If `varpi` is a uniformizer, choose one integer
`k>=0` such that

\[
 c(\varpi^kQ_0)\subset O_K.                                 \tag{2.1}
\]

Set

\[
 P_O=O_K e_0\oplus\varpi^kQ_0.                              \tag{2.2}
\]

Then:

1. `P_O` is Frobenius-stable;
2. `O_K e_0` is saturated in `P_O`;
3. `ell:P_O->O_K` is integral and primitive; and
4. `c` is integral and nonzero on the quotient lattice.

This construction is not claimed to be the canonical geometric Dwork
lattice.  Its comparison index with any fixed geometric lattice is a
constant depending on the chosen fibre, not on the later Frobenius level.
That is exactly the amount the asymptotic ledger may charge.

## 3. Fixed content is not a slope obstruction

Write the integral row as

\[
 c=\varpi^r c_0,                                           \tag{3.1}
\]

where `c_0` is primitive and `r>=0` is fixed.  There is no need to divide
the construction by `varpi^r`.  Note 800 gives the exact consecutive
framed commutator

\[
 \bar\kappa_{N+1}-\bar\kappa_N
 =u^{-N-1}cF^N.                                             \tag{3.2}
\]

Let `lambda_min>0` be the smallest Airy slope.  By the
Dieudonne--Manin slope decomposition, after one fixed finite extension and
one fixed change of lattice there is a constant `C` such that

\[
 F^N(Q_O)\subset
 \varpi^{\lfloor N\lambda_{\min}/v_p(\varpi)\rfloor-C}Q_O.
                                                                    \tag{3.3}
\]

Consequently every entry of (3.2) has valuation at least

\[
 N\lambda_{\min}+r\,v_p(\varpi)-O(1).                      \tag{3.4}
\]

The row (3.2) is never the zero map: `F` is invertible on the isocrystal and
`c` is nonzero.  Thus the fixed content in (3.1) changes only the constant
term in the valuation ledger.  It cannot cancel the linear gain.

This supersedes the unnecessarily strong demand in Note 801 that the first
row already be primitive on the slope-`1/3` line.  If its first nonzero
slope component has slope `2/3`, the gain is stronger, not weaker.  What is
essential is nonvanishing and a level-independent comparison index.

## 4. Exact local output

For one good prime and one finite-degree Teichmueller fibre we now have:

\[
 \boxed{
 (P_O,\Phi,i,\ell),\qquad
 \bar\kappa_{N+1}-\bar\kappa_N\ne0,\qquad
 v_p(\bar\kappa_{N+1}-\bar\kappa_N)
 \ge N\lambda_{\min}-O(1).
 }                                                           \tag{4.1}
\]

Every term hidden by `O(1)` is fixed before `N` grows: residue degree,
ramification, lattice comparison, and the content of `c`.

## 5. Remaining comparison gate

Formula (4.1) is not yet a Schanuel contradiction.  It is a local framed
linear map on a chosen Airy fibre.  The global determinant argument still
must prove all of the following:

1. the circuit phase and marked point specialize compatibly to this fibre;
2. the framed row maps to the same selected residual/Hermite line, rather
   than to an auxiliary coefficient line;
3. the comparison index is fixed uniformly in Hermite order;
4. the resulting nonzero row survives the Ferrers/Hermite determinant and
   Fitting descent; and
5. its linear finite-place gain exceeds the archimedean and height charges.

The first target is now an explicit comparison square, not another search
for a finite-place cohomology object.

## 6. Verdict

`PROVED`: one arithmetic Airy fibre supplies a nonzero integral framed row
with positive linear Frobenius slope and only fixed lattice/content loss.

`OPEN`: strict same-circuit global comparison and the final Fitting/height
inequality.
