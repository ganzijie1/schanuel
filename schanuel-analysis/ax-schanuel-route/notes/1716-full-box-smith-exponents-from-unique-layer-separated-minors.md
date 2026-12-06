# Note 1716. Full-box Smith exponents from unique layer-separated minors

## 1. Exact theorem

For \(S=2\), take \(T\) jets at each node and all \(r^2\) columns
\((i,j)\), \(0\le i,j<r\).  Over the \(\Theta\)-DVR the evaluation
matrix is
\[
 M=\begin{pmatrix}
  (\beta_{ij}^t)\\
  (b^i\beta_{ij}^t\Theta^j)
 \end{pmatrix}_{0\le t<T},\qquad\beta_{ij}=i+\alpha j.        \tag{1.1}
\]
Assume all \(\beta_{ij}\) are distinct, \(b\ne0\), and
\[
 r\left(r-1-\left\lfloor{T-1\over r}\right\rfloor\right)
 \ge T.                                                       \tag{1.2}
\]

Let \(a_1\le\cdots\le a_{2T}\) be the Smith exponents of the full box
map.  If \(j_{(1)}\le\cdots\) is the list of all box levels, each level
repeated \(r\) times, then
\[
 \boxed{a_1=\cdots=a_T=0,\qquad
 a_{T+\ell}=j_{(\ell)}
 =\left\lfloor{\ell-1\over r}\right\rfloor.}                 \tag{1.3}
\]
In particular
\[
 a_{\max}=\left\lfloor{T-1\over r}\right\rfloor
 =O(T/r).                                                     \tag{1.4}
\]
There is no genericity or leading-coefficient assumption beyond
distinct frequencies.

## 2. Lower determinantal-divisor bound

Let \(d_k\) be the least valuation of a nonzero \(k\)-minor.  Pure
node-zero Vandermonde minors give \(d_k=0\) for \(k\le T\).

Every \((T+\ell)\)-minor uses at least \(\ell\) node-one rows.  In every
determinant term these rows meet distinct columns and contribute the sum
of their \(j\)-levels.  Therefore
\[
 d_{T+\ell}\ge\sum_{\nu=1}^{\ell}j_{(\nu)}.                  \tag{2.1}
\]

## 3. A minor with a unique lowest Laplace term

Let \(L_\ell\) be any \(\ell\) globally lowest-level columns and put
\[
 q_\ell=\max_{c\in L_\ell}j_c
 =\left\lfloor{\ell-1\over r}\right\rfloor.
\]
Choose \(T\) columns \(H_\ell\) with \(j>q_\ell\).  Condition (1.2)
guarantees this simultaneously for every \(\ell\le T\), since the worst
case is \(\ell=T\).

Use all \(T\) node-zero rows and the first \(\ell\) node-one rows, on
columns \(L_\ell\cup H_\ell\).  Laplace-expand by the lower rows.  The
unique column subset of minimum \(\Theta\)-valuation is \(L_\ell\):
every replacement by an \(H_\ell\) column strictly raises the valuation.
Its coefficient is
\[
 \pm
 \left(\prod_{(i,j)\in L_\ell}b^i\right)
 \Delta(\beta_{L_\ell})\Delta(\beta_{H_\ell}),                \tag{3.1}
\]
which is nonzero.  Hence equality holds in (2.1).  Taking successive
differences \(a_k=d_k-d_{k-1}\) proves (1.3).

This also handles the case where \(\ell\) cuts through a repeated
\(j\)-layer: unused columns in that layer are deliberately excluded
from \(H_\ell\), so they cannot create tied Laplace terms.

## 4. Exact slack boundary

For \(\ell=T\), write \(q=\lfloor(T-1)/r\rfloor\).  The number of columns
strictly above the cutoff layer is
\[
 r(r-q-1).
\]
Thus (1.2) is exactly the availability condition for this construction.
The weaker inequality \(r^2>2T\) does not imply it: \(r=5,T=12\) has
\(25>24\), but only \(10<12\) columns lie above the cutoff.

If \(r^2\ge(2+\delta)T\) for fixed \(\delta>0\), then (1.2) holds for
all sufficiently large \(T\).  Hence it covers the positive-proportion
slack regime used for a nontrivial kernel.  At near-minimal slack,
(1.3) may still be true, but the unique-lowest-subset proof does not
establish it; tied-layer cancellation must then be analyzed.

## 5. Consequence

In the covered regime, Laurent saturation of each invariant direction
needs width at most
\[
 \lfloor(T-1)/r\rfloor=O(\sqrt T)
\]
when \(r\asymp\sqrt T\).  Together with the rank-one direct CRT power
generation of Note 1715, the \(\Theta\)-local normalization itself fits
comfortably inside the \(O(T\log T)\) ledger.  Remaining issues are
global coefficient heights and the near-minimal-slack tied-layer case,
not a hidden \(T^{3/2}\) individual Smith exponent.

The checker verifies the availability boundary, exhaustive tropical
matching, the uniqueness of the lowest Laplace subset, and formula
(3.1) in exact finite examples.
