# Note 1516. CRT glues local Krylov states only modulo the global content

## 1. Setup

Work over \(A_D=\mathbf Z[1/D!]\).  For the \(r\)-th normal layer put

\[
 P_r=\{p:D<p, pr<T\},\qquad M_r=\prod_{p\in P_r}p.         \tag{1.1}
\]

Note 1514 gives, for every \(p\in P_r\), a local Bockstein--Krylov state

\[
 h_{r,p}=r^{-1}C_p(-Q_p)^{r-1}\pmod p,                     \tag{1.2}
\]

in the complete high-Hermite-tail Hom complex.  The inverse of \(r\)
exists because \(r\leq R\leq D<p\).  Note 1515 shows why (1.2) must live
in the complete tail: its projection to the first leaf shell has a
nonunit determinant-line index already in the computed degrees.

CRT always glues the local states to one operator modulo \(M_r\).  Lifting
that operator to an exact integral chain homotopy has a further
cohomological obstruction, and naive CRT has height \(\log M_r\).

## 2. Explicit CRT operator

Let \(\mathcal H_r\) be the finite free filtered \(A_D\)-lattice of the
required Hom degree, including all high Hermite shells.  Choose integral
representatives \(\widetilde h_{r,p}\in\mathcal H_r\).  Define

\[
 e_{r,p}={M_r\over p}
 \left({M_r\over p}\right)^{-1}\!\pmod p.                  \tag{2.1}
\]

Then

\[
 \widehat H_r=\sum_{p\in P_r}e_{r,p}\widetilde h_{r,p}
                  \pmod {M_r\mathcal H_r}                  \tag{2.2}
\]

is the unique CRT class satisfying

\[
                         \widehat H_r\equiv h_{r,p}\pmod p
                         \quad(p\in P_r).                   \tag{2.3}
\]

This is coordinate-free under
\(A_D/M_r\simeq\prod_{p\in P_r}\mathbf F_p\).  It preserves the
filtration only because every local state is taken in the same filtered
complete-tail lattice.  It does not yet produce an exact chain homotopy.

## 3. The exact compatibility obstruction

Let \((\mathcal K^\bullet,d)\) be the filtered Hom complex controlling the
comparison, and let \(s_r\in Z^0(\mathcal K)\) be the fixed chain-map
difference to be null-homotoped.  Suppose

\[
                        d h_{r,p}=s_r\pmod p                \tag{3.1}
\]

for every \(p\in P_r\).  Choose a balanced lift \(H_r^{(0)}\) of (2.2).
Then

\[
 dH_r^{(0)}-s_r=M_rE_r,\qquad E_r\in Z^0(\mathcal K).       \tag{3.2}
\]

Changing the CRT lift by \(M_rZ\) changes \(E_r\) by \(dZ\).  Hence

\[
                     \omega_r=[E_r]\in H^0(\mathcal K)     \tag{3.3}
\]

is well defined.  An exact integral homotopy with the prescribed residues
exists if and only if \(\omega_r=0\).  If \(E_r=dK_r\), then

\[
                         H_r=H_r^{(0)}-M_rK_r               \tag{3.4}
\]

satisfies \(dH_r=s_r\).

Local Krylov units alone do not force (3.3) to vanish.  The elementary
complex \(d:\mathbf Z\xrightarrow{7}\mathbf Z\), with \(M=3\cdot5\) and
\(s=1\), has solutions modulo both \(3\) and \(5\), but no integral
solution.  Its balanced CRT lift gives a nonzero class in
\(H^0\simeq\mathbf Z/7\mathbf Z\).

Thus the missing theorem is either vanishing of this filtered Hom class,
or a single rational Krylov homotopy whose denominators are supported on
primes at most \(D\), so all local states reduce from one global formula.

## 4. Height of direct CRT

In a fixed integral basis choose the balanced representative of (2.2).
Coordinatewise,

\[
 \lVert H_r^{(0)}\rVert_\infty\leq {M_r\over2},\qquad
 h(H_r^{(0)})\leq\log M_r+O(\log\operatorname {rank}\mathcal H_r). \tag{4.1}
\]

If (3.3) vanishes through a right inverse of height (B_r), (3.4) gives
only

\[
                         h(H_r)\leq\log M_r+B_r+O(1).        \tag{4.2}
\]

Special compatible residues can have a common small global formula, so
(log M_r) is not a universal lower bound.  But CRT alone guarantees no
such compatibility; generic residue vectors have balanced representatives
of size comparable with (M_r).

Across the first (R) lines,

\[
 \sum_{r=1}^R\log M_r
 =\sum_{r=1}^R\bigl(\vartheta((T-1)/r)-\vartheta(D)\bigr)_+
 =\log\mathcal N_{D,T}.                                    \tag{4.3}
\]

This is exactly the logarithm of the forced finite content.  For
(R\asymp D, T\asymp D^2),

\[
                         \log\mathcal N_{D,T}\sim TH_R
                         \sim T\log D\sim {1\over2}T\log T. \tag{4.4}
\]

Therefore a direct principal CRT lift is product-formula neutral.  The
correction height (B_r) can only worsen this ledger.

## 5. Precise synchronized-Rees target

The useful theorem must construct (H_r) satisfying all four conditions:

1. (H_r\bmod p=r^{-1}C_p(-Q_p)^{r-1}) for every (p\in P_r);
2. (dH_r=s_r) exactly, equivalently (omega_r=0);
3. (H_r) uses the complete high-Hermite-tail filtration and specializes
   to the unit primitive quotient of Note 1515;
4. the total height is (o(\sum_r\log M_r)), or its metric is controlled
   before the ideal (prod_rM_r) is principalized.

Coordinatewise CRT proves Item 1 and filtration compatibility, but not
Items 2 or 4.  Over the PID (A_D), replacing ideal-valued data by the
scalar generator (prod_rM_r) incurs (4.3).  A positive slope requires a
uniform operator identity, a nonprincipal geometric base, or an adelic
determinant metric which never chooses that generator.

The checker `tools/check-krylov-crt-rees-obstruction.py` verifies the CRT
idempotents, the lift-independent obstruction class in a toy Hom complex,
and the exact total-content ledger.
