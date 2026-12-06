# The adelic etale grid can be pinned to the good Airy residue disk at fixed cost

## Status

- **THEOREM:** the simultaneous Minkowski grid of Note 773 may be required
  to lie in any fixed finite-place congruence class without changing its
  `O(log Q)` height or `O(1/Q)` archimedean approximation rates.
- **THEOREM:** both adjacent centres can be kept in the same prescribed Airy
  residue disk; the cofactor separation acquires only a fixed local factor.
- **REDUCTION:** on the moving-additive branch, the algebraic interpolation
  centres can therefore use the good local Airy fibre of Note 804.  No
  leading `N`, `T`, or `log Q` charge is introduced.
- **OPEN:** identify the Airy framed commutator with an actual row of the
  global algebraic Hermite/Fitting complex.

## 1. Congruence-constrained Minkowski approximation

Enlarge the number field `L` so that it contains the chosen Teichmueller
parameter of Note 804, and fix a prime `v|p`.  Let `m` be a fixed positive
integer.  In the cofactor-adapted etale chart of Note 773 prescribe a residue
class

\[
 r\in (O_L/\mathfrak p_v^m)^d.                              \tag{1.1}
\]

Choose denominators `Q` prime to `p` in one fixed arithmetic progression.
Instead of the full Minkowski lattice `O_L^d`, use the affine lattice coset

\[
 Qr+\mathfrak p_v^mO_L^d.                                  \tag{1.2}
\]

The sublattice `mathfrak p_v^m O_L^d` has fixed finite index.  Hence it has
a bounded archimedean fundamental parallelepiped whose diameter depends on
`L,v,m` but not on `Q`.  Nearest-lattice approximation in (1.2) gives

\[
 a_Q\equiv Qr\pmod{\mathfrak p_v^m},
 \qquad
 \|a_Q-Q\xi\|_\sigma\le C_{L,v,m}                          \tag{1.3}
\]

at every archimedean embedding.  Thus `b_Q=a_Q/Q` satisfies

\[
 b_Q\equiv r\pmod{\mathfrak p_v^m},
 \qquad b_Q-\xi=O(1/Q),
 \qquad h(b_Q)=O(\log Q).                                  \tag{1.4}
\]

The implied constants change, but none of the leading coefficients in Note
773's height ledger changes.

## 2. Keeping both centres in one Airy disk

Let the first etale coordinate be the additive phase parameter `a=-x_j` on
the moving branch of Note 784.  Take `r_1=a_0`, where `a_0` is the good
Teichmueller parameter of Note 804.  Define the adjacent centre by

\[
 b_Q^+=b_Q^-+(\eta/Q,0,\ldots,0),                           \tag{2.1}
\]

with one fixed nonzero

\[
 \eta\in\mathfrak p_v^m.                                   \tag{2.2}
\]

Then both centres reduce to `a_0` modulo `mathfrak p_v^m`, while the exact
cofactor determinant remains

\[
 \Delta_Q=-\eta/Q.                                         \tag{2.3}
\]

Compared with Note 773, (2.3) adds the fixed valuation `v(eta)` and the
fixed archimedean height `h(eta)`.  It does not add a term proportional to
the Hermite order or Frobenius level.

Choose `m` once so that the analytic return row does not vanish anywhere in
this residue disk and its content is bounded by one fixed constant.  This is
possible because `c(a_0)!=0` and `c` is overconvergent.  Shrinking the disk
also preserves the positive-slope Newton stratum.  Thus every centre in the
grid uses the same bounded local framed-Airy data as (4.1) of Note 804.

## 3. Scope: the radial-bit test remains necessary

This construction applies only when the additive phase parameter moves on
the circuit chart.  In the notation of Note 784, this is the branch
`sigma=1`.  Then `dx_j` is nonzero in the selected direction and, after
shrinking, it may be included in an etale coordinate system.

If `sigma=0`, the Airy parameter pulls back constantly.  A congruence grid
cannot create the missing additive variation, so the theta/Kummer branch of
the proof remains necessary there.  Note 805 does not erase that dichotomy.

## 4. The exact comparison square still required

The congruence refinement aligns the local parameter but does not by itself
put the local row into the global determinant.  The remaining square is

\[
\begin{array}{ccc}
 Q_O & \xrightarrow{\;\bar\kappa_{N+1}-\bar\kappa_N\;} & L_O\\
 \downarrow\mathrm{Comp}_{\rm Airy} &&
 \downarrow\mathrm{Comp}_{\rm boundary}\\
 J^{<T}_{\rm Hermite} & \xrightarrow{\;R_{N,T}\;} &
 I_{\rm circ}/I_{\rm circ}^2 .
\end{array}                                                 \tag{4.1}
\]

To be useful, both vertical maps must have kernel and cokernel killed by a
fixed ideal independent of `N,T,Q`, the square must commute on the selected
residual line, and the lower row must occur as a genuine row/minor of the
algebraic Hermite complex.  The congruence argument proves that imposing the
finite-place neighbourhood needed for (4.1) costs only a fixed ideal.

## 5. Verdict

`PROVED`: the good local Airy fibre and the global bounded-conjugate etale
grid are arithmetically compatible at fixed cost.

`OPEN`: the fixed-kernel/cokernel comparison square (4.1).  This, rather
than parameter selection, is now the first unresolved same-circuit descent.
