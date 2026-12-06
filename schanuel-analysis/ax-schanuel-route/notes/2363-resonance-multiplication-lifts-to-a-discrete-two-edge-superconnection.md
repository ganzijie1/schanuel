# Resonance multiplication lifts to a discrete two-edge superconnection

The multiplier `W=XY-1` does not commute with the cubical evaluation
differential of Note 2362.  Its failure to commute is exactly the two-edge
and mixed-jet data needed by the Legendre/flattening comparison.

## 1. One-axis commutator

Let `Delta` be forward difference, `S` evaluation at the right endpoint,
and let `M_W` denote multiplication by a vertex weight.  On one axis,
\[
 \boxed{\Delta M_W-M_{W,\rm left}\Delta
 =M_{\Delta W}S.}                                   \tag{1}
\]
Thus multiplication by a nonconstant weight lifts to the difference complex
only after adjoining its first divided-difference column.

For `W_mn=2^m3^n-1`,
\[
 \Delta_mW=2^m3^n,qquad
 \Delta_nW=2\,2^m3^n.                              \tag{2}
\]

## 2. Mixed curvature

The two edge corrections have the same square boundary:
\[
 \Delta_n\Delta_mW=\Delta_m\Delta_nW
 =2\,2^m3^n.                                       \tag{3}
\]
For arbitrary multiplicative returns `x->qx`, `y->ry`, the exact formula is
\[
 \boxed{\Delta_q\Delta_r(xy-1)
 =(q-1)(r-1)xy.}                                    \tag{4}
\]
At `q=2^{ord_p(2)}` and `r=3^{ord_p(3)}`, equation (4) is precisely the
mixed Bockstein of Note 2354.

## 3. Correct filtered morphism

The resonance operator on the totalized cubical complex must therefore be
the discrete Taylor/Newton lift with four symbol levels
\[
 W,qquad \Delta_mW,qquad \Delta_nW,qquad
 \Delta_m\Delta_nW.                                \tag{5}
\]
In a filtration by cubical degree this is lower triangular:

- `W` acts on vertices;
- the two first differences map vertex data into the two edge types;
- the mixed difference maps into the cell/mixed-jet line;
- equation (3) is the compatibility condition at the square.

This is the sought chain-level version of the scalar comparison in Note
2342.  The single-edge symbols correspond to the two Legendre monodromy
columns, while the mixed symbol is compared with the cusp Tate square.

The next step is to write the finite block matrix of this filtered morphism
between the four evaluation lattices in Note 2362, totalize its mapping cone,
and compute its determinant line.  Unlike inserting `W` diagonally, the
four-level lift is compatible with the cubical differential and should
retain the second Bockstein while preserving bulk Vandermonde cancellation.

Checker: `tools/check-note2363-discrete-resonance-superconnection.py`.
