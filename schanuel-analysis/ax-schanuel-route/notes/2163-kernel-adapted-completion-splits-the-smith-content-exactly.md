# Note 2163. Kernel-adapted completion splits the Smith content exactly

## 1. The global finite-place question

Notes 2136--2137 force a prescribed relation/Ferrers block into a global
conjugate-tuple interpolation minor and control the height of a saturated
kernel basis.  Notes 2154--2162 classify linear finite-place content in
the Cayley realization of that relation block.  The missing interface was
whether a kernel-adapted complement could introduce or hide an independent
linear Smith cost.

It cannot: the three contents lie in one exact sequence.

## 2. Cokernel splitting theorem

Let (R) be a DVR (or a PID localized at one prime), and let

\[
 A:V=R^n\longrightarrow U\oplus W,qquad
 \operatorname{rank}U=k,quad\operatorname{rank}W=m-k,       \tag{2.1}
\]

have full row rank (m).  Write (A_U=\operatorname{pr}_U A), assume it
has rank (k), and put

\[
 L=\ker A_U\subset V.                                      \tag{2.2}
\]

The lattice (L) is saturated because (V/L\simeq\operatorname{im}A_U)
is torsion free.  Projection to (U) induces the exact sequence

\[
 \boxed{
 0\longrightarrow W/A_W(L)
 \longrightarrow (U\oplus W)/A(V)
 \longrightarrow U/A_U(V)\longrightarrow0.}                \tag{2.3}
\]

Indeed, the final arrow is induced by projection.  A class in its kernel
has a representative ((u,w)) with (u=A_U(v)); subtracting (A(v))
leaves ((0,w-A_W(v))), and changing (v) changes this element by
(A_W(L)).

Taking module lengths gives

\[
 \boxed{
 \ell_R(\operatorname{coker}A)
 =\ell_R(\operatorname{coker}A_U)
 +\ell_R\bigl(W/A_W(L)\bigr).}                            \tag{2.4}
\]

## 3. Exact determinantal-divisor identity

Let (Delta_j(B)) denote the gcd ideal of the (j\times j) minors of a
rank-(j) matrix (B).  Equation (2.4) is equivalent, at every finite
place (v), to

\[
 \boxed{
 v\bigl(\Delta_m(A)\bigr)
 =v\bigl(\Delta_k(A_U)\bigr)
 +v\bigl(\Delta_{m-k}(A_W|_L)\bigr).}                       \tag{3.1}
\]

Over a PID this is the ideal identity

\[
 \boxed{
 \Delta_m(A)=\Delta_k(A_U)\,
 \Delta_{m-k}(A_W|_L)}                                    \tag{3.2}
\]

up to a unit.

One can also see (3.2) directly from Smith form.  After unimodular row and
column operations,

\[
 A_U=(D\;0),\qquad L=0\oplus R^{n-k}.                       \tag{3.3}
\]

Every nonzero maximal minor of (A) must use the (k) pivot columns of
(D), and its remaining factor is a maximal minor of (A_W|_L).

## 4. Consequence for the conjugate-tuple determinant

Take (U) to be the prescribed Ferrers/relation rows of Notes
2133--2136 and (W) the remaining conjugate-tuple rows.  Then:

1. the finite-place content of the complete global minor is exactly the
   content of the relation block plus the content of the saturated
   complement;
2. there is no independent cofactor-by-cofactor penalty;
3. if the ordinary conjugate-tuple quotient is primitive at a denominator
   prime, every linear extra valuation of the global determinant must
   already occur in the relation block;
4. Notes 2154--2162 then force such a linear relation-block valuation to
   produce a toric character collision or a smaller-support initial
   relation.

Thus finite-place IDD is compatible with kernel completion.  Importantly,
one does **not** need an upper bound or primitivity theorem for the quotient
content in order to obtain a valid product-formula lower bound: quotient
content is nonnegative and may simply be discarded.  What remains is the
archimedean comparison on the same determinant line.

## 5. Exact remaining ledger

For a denominator place (v), write

\[
 c_v^{\rm glob}=v(\Delta_m(A)),\quad
 c_v^{\rm rel}=v(\Delta_k(A_U)),\quad
 c_v^{\rm quot}=v(\Delta_{m-k}(A_W|_L)).                    \tag{5.1}
\]

The finite-place side of the final inequality is now canonically split:

\[
 \boxed{c_v^{\rm glob}=c_v^{\rm rel}+c_v^{\rm quot}.}       \tag{5.2}
\]

The relation term gives a clean dichotomy.  If, along an infinite scale
subsequence,

\[
 \sum_{v\mid\text{Cayley denominators}}c_v^{\rm rel}\log N(v)
 \geq\kappa M_N                                             \tag{5.3}
\]

for some \(\kappa>0\), Notes 2154--2162 give a toric/smaller-support
descent.  Otherwise \(c_v^{\rm rel}=o(M_N)\) on the chosen subsequence.
In that second branch, \(c_v^{\rm quot}\geq0\) can be dropped from the
arithmetic lower bound.  Therefore the remaining quantitative theorem is
only

\[
 \boxed{G_{\rm Ferrers}+G_{\rm collision}+G_{\rm Cayley\ tail}
 >C_{\rm Cayley\ clear}+C_{\rm lcm}+C_{\rm Pluecker}
   +C_{\rm label}+C_{\rm height}.}                         \tag{5.4}
\]

There is no additional unknown signed Smith term.  Extra quotient content,
if present, improves the lower bound and cannot invalidate the
contradiction.  Equation (5.4), evaluated with the actual parameters of
the conjugate-tuple determinant, is the precise all-place gate.

Run `python tools/check-note2163-cokernel-content-splitting.py`.
