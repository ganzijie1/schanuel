# Note 1998. A Hermitian scalar compresses the global Hermite--Chow exactification

## 1. Audit of the Chow/height branch

The notes from 1844 through 1902 now separate into four exact interfaces.

1. **Algebraic entrance.**  Note 1844 proves G4 from bounded degree plus a
   one-dimensional Chow orbit, and proves product rigidity from bounded
   total degree.  Note 1847 gives the exact degree-growth/coset dichotomy.
   Neither result manufactures its bounded-Chow input from a simple
   standard-exponential zero.
2. **Natural-scale opposition.**  Note 1864 proves unconditionally on the
   no-ACE branch that

   \[
   {h([r]B)\over r\deg([r]B)}\longrightarrow c_B>0.       \tag{1.1}
   \]

   Thus the lower height side is closed.  A proof of
   `h([r]B)=o(r deg([r]B))` on any unbounded subsequence would force the
   torsion-coset conclusion.
3. **Exact upper-height criterion.**  Note 1866 reduces that upper bound to
   algebraic exactification of enough quotient coordinates plus an
   efficient proper intersection.  Notes 1899--1902 show that finite toric
   kernels, transported shears, and genuine pulled-back support dilation do
   not provide free normalized-height gain.  Under exact component
   isolation and no boundary excess, the sharp ledger is the mixed-volume
   ledger of Note 1902.
4. **Missing standard-exponential bridge.**  Notes 1858, 1871, 1872, 1876,
   1879, 1882, 1884, and 1887 rule out successively one-point evaluation,
   free-line equations, orbit interpolation, structured Vandermonde frames,
   residue frames, high-degree algebraic specialization, and capacity
   manufactured from one point.  Note 1898 closes the degenerate Smith
   endpoint but leaves homotopy transport of the excess-two finite-place
   packet open.  Notes 1848, 1851, and 1855 identify compatible algebraic
   norms or dilation resultants as sufficient, not automatically available.

Consequently the current closure condition is precise:

\[
\boxed{
 \begin{array}{c}
 \text{algebraic Chow envelope/direction}\cr
 +\ \text{exact all-place equations for }[r]B\cr
 +\ \text{proper boundary-clean mixed intersection}\cr
 +\ \sum_i H_{r,i}/\delta^{\rm mix}_{r,i}=o(r)
 \end{array}
 \Longrightarrow \mathrm{ACE}.}                         \tag{1.2}
\]

The first two lines remain standard-exponential arithmetic inputs.  Pure
Chow or toric geometry does not supply them.

## 2. One unconditional compression inside the exactification step

Note 1866 uses `M=dim Q_(r,D)` algebraic linear coordinates

\[
                     \eta=(\eta_1,\ldots,\eta_M)\in L^M \tag{2.1}
\]

of a quotient remainder.  Its statement correctly observes that fewer than
`M` *linear* scalar functionals cannot be injective.  There is nevertheless
a nonlinear one-scalar compression once the coordinates really lie in a
number field.

Embed `L` in `C`, replace it by `K=L\overline L`, and let `c` be ordinary
complex conjugation on `K`.  Define

\[
                         S(\eta)=\sum_{i=1}^M\eta_i c(\eta_i). \tag{2.2}
\]

Then `S(eta)` lies in the fixed field `K^c`.  At the distinguished embedding
`v_0`,

\[
                  v_0(S(\eta))=\sum_i|v_0(\eta_i)|^2.   \tag{2.3}
\]

Therefore

\[
                         S(\eta)=0\quad\Longleftrightarrowquad
                         \eta_1=\cdots=\eta_M=0.        \tag{2.4}
\]

The reverse implication in (2.4) uses only (2.3), so it is unaffected by
possible cancellation at the other embeddings.

## 3. Exact all-place loss bound

Choose absolute values and local weights `n_v` satisfying the product
formula.  Let `c(v)` be the place obtained by conjugation and put

\[
 H_v(\eta)=\max_i\log^+|\eta_i|_v,qquad
 A(\eta)=\sum_{v\ne v_0}n_vH_v(\eta).                  \tag{3.1}
\]

At an archimedean place, the ordinary triangle inequality gives

\[
 \log^+|S(\eta)|_v
 \le\log M+H_v(\eta)+H_{c(v)}(\eta),                   \tag{3.2}
\]

while at a finite place ultrametricity removes the `log M` term:

\[
 \log^+|S(\eta)|_v
 \le H_v(\eta)+H_{c(v)}(\eta).                         \tag{3.3}
\]

Conjugation fixes `v_0` as an archimedean place and permutes its complement.
If

\[
 C_\infty=\sum_{\substack{v\ne v_0\\v\mid\infty}}n_v,
\]

then the complete loss of the single scalar satisfies

\[
 A(S):=\sum_{v\ne v_0}n_v\log^+|S|_v
 \le2A(\eta)+C_\infty\log M.                           \tag{3.4}
\]

Suppose the selected embedding has the aggregate estimate

\[
 \left(\sum_i|v_0(\eta_i)|^2\right)^{1/2}\le e^{-G_2}. \tag{3.5}
\]

If `S` were nonzero, the product formula and (3.4) would imply

\[
                 2n_{v_0}G_2\le2A(\eta)+C_\infty\log M. \tag{3.6}
\]

Hence the strict reverse inequality forces `S=0`, and (2.4) forces the
whole quotient remainder to vanish.  A coordinatewise estimate
`max_i|eta_i|_(v_0)<=e^-G` gives `G_2>=G-(log M)/2`, so the explicit
sufficient condition becomes

\[
 n_{v_0}(2G-\log M)>2A(\eta)+C_\infty\log M.           \tag{3.7}
\]

This is the **Hermitian global exactification lemma**.  It is unconditional
number-field algebra plus the ordinary product formula.

## 4. What this improves in Note 1866

The global Hermite--Chow frame may now be organized as follows.

1. Choose one algebraic basis of the truncated quotient `Q_(r,D)` and write
   the proposed remainder as its coordinate vector `eta`.
2. Bound one aggregate selected norm as in (3.5), and bound the maximum
   coordinate size at all other places as in (3.1).
3. Apply one product formula to `S(eta)`, rather than `M` separate product
   formulas.

Only `log M`, not `M`, enters the scalar compression cost.  In the usual
fixed-dimensional polynomial support boxes, `M` is polynomial in the
degree, so `log M=o(r)` throughout the natural linear height scale.  This
can be useful when a Hermite determinant controls an aggregate norm more
naturally than every quotient coordinate separately.

The lemma does not create extra selected-place gain: both the gain and the
other-place losses are essentially doubled.  Its advance is exact global
compression and a clean quadratic positivity anchor, not a new asymptotic
inequality.

## 5. Sharp limitation

The construction starts only after the coordinates `eta_i` are algebraic
and their selected values are controlled.  It does not turn evaluations at
the transcendental standard-exponential point into quotient coordinates.
In particular it does not supply:

1. the comparison map from the present Padé/Ferrers residuals to
   `Q_(r,D)`;
2. the all-place bounds in (3.1) and the aggregate gain (3.5);
3. exact equations isolating `[r]B` with no toric-boundary excess;
4. the G4 algebraic entrance or the open finite-place homotopy theorem.

Thus this lemma genuinely strengthens the global Hermite--Chow interface,
but it does not prove Target B, ACE, or Schanuel's conjecture.  The remaining
construction problem can now be phrased as producing one algebraic quotient
coordinate vector satisfying (3.5)--(3.7) for every equation in a
boundary-clean efficient mixed packet.

Run

    python tools/check-note1998-hermitian-chow-compression.py
