# Note 1553. Arithmetic Forney spectra split at the Frobenius threshold \(pr=T\)

The rational Forney spectrum of the compatible prefix usually lies within a
few degrees of the top Ferrers degree \(\tau_D\).  This is useful geometric
information, but it is not the arithmetic theorem needed by the first
Bockstein argument: after reduction modulo a prime \(p>D\), every row with
\(pr<T\) vanishes on the high window and must first be divided by \(p\).

This note gives the exact Frobenius explanation and isolates the two blocks
which remain to be coupled.

## 1. Universal jets modulo \(p\)

Let \(U_r\) be the universal compatible polynomial whose ordinary derivative
of order \(r\) is one at every Hermite node and whose other prescribed jets
are zero.  Put

\[
 Q_p(K)=K^p-K.
\]

For every node \(k\in\{0,\ldots,D\}\subset\mathbf F_p\), writing \(K=k+z\)
gives

\[
 Q_p(k+z)=z^p-z\equiv-z\pmod {z^m},
 \qquad m\le D+1\le p.
\]

Consequently the two polynomials have identical triangular Hermite data and
hence are equal in the complete interpolation quotient:

\[
 \boxed{
 U_r\equiv {(-1)^r\over r!}Q_p(K)^r\pmod p.}          \tag{1.1}
\]

This is an all-parameter identity for \(p>D\) and \(r<p\).

## 2. The cutoff dichotomy

Let \(T=\tau_D-h\), and let \(\lambda_0\) be the width of the central
Newton layer.  If \(pr<T\), the right side of (1.1) has total degree below
the retained window.  Thus the entire high row is divisible by \(p\).  This
recovers the exact forced-content condition

\[
                         p r<T.                       \tag{2.1}
\]

If instead

\[
                  T\le pr<\lambda_0,                 \tag{2.2}
\]

no Newton reduction is needed.  Expansion of (1.1) gives a unit coefficient
at the distinct cell \((pr,0)\).  Hence every row in this range has an
explicit Frobenius pivot.  At equality \(pr=T\), that pivot can sit exactly
on the last permitted diagonal; this is a structural boundary case rather
than a rank accident.

The first block, \(pr<T\), consists after division by \(p\) of the Fermat
quotient/Krylov rows

\[
             r C_p(-Q_p)^{r-1},                       \tag{2.3}

as proved in Note 1514.  The second difficult range begins when
\(pr\ge\lambda_0\), where powers of \(Q_p\) cross the central fibre width
and the triangular \(G_v\)-reduction couples Newton layers.  Thus the
remaining theorem is precisely a coupling statement between (2.3), the
explicit pivots from (2.2), and the reduced high powers.

## 3. Arithmetic spectra are not the rational spectra

At \(D=21\), \(h=9\), \(T=123\), and \(R=5\), the rational prefix spectrum
is

\[
                  (131,131,131,132,132).
\]

After the required \(p^2\) lift and row division, selected arithmetic spectra
are

\[
\begin{array}{c|c|c}
p&\{r:pr<T\}&\text{saturated spectrum}\ \hline
31&1,2,3&(124,131,131,132,132)\\
41&1,2&(123,131,131,132,132)\\
43&1,2&(129,131,131,132,132)\\
73&1&(130,131,131,132,132).
\end{array}                                            \tag{3.1}
\]

The first three exceptional entries are the one-term Frobenius pivots
\(31\cdot4\), \(41\cdot3\), and \(43\cdot3\).  In particular the worst
case \(p=41\) is exactly the allowed boundary \(pr=T\).

The prime \(73\) is different: the degree-130 vector is a genuine
combination of rows 2 and 4.  It shows that the threshold pivots alone do
not triangularize the whole prefix; a coupled block argument is still
required.

Further exact boundary cases are

\[
 (D,p,r,T)=(14,19,3,57),(17,41,2,82),
             (18,23,4,92),(21,41,3,123).              \tag{3.2}
\]

The saturated spectra were exhaustively checked for every \(D<p<T\) through
\(D=22\); none falls below \(T\).  This is finite evidence, not the missing
all-degree theorem.

## 4. Revised algebraic target

The useful decomposition is now

\[
 \underbrace{\langle C_p,Q_pC_p,\ldots,Q_p^{m-1}C_p\rangle}_{pr<T}
 \quad\oplus\quad
 \underbrace{\langle Q_p^{m+1},Q_p^{m+2},\ldots\rangle}_{pr\ge T},
 \qquad m=\left\lfloor{T-1\over p}\right\rfloor,      \tag{4.1}
\]

followed by the complete Newton reduction.  A successful Popov/Schreyer
proof must show that the high projection of this mixed family is injective.
It may use the explicit distinct pivots in (2.2), but it must also control
the forced Krylov block and the reduced powers beyond \(\lambda_0\).

This is strictly narrower than the original arbitrary determinant problem,
but it is not yet a proof of the required all-\(D\) Fitting statement.

`tools/check-arithmetic-forney-frobenius-split.py` verifies the explicit
Frobenius rows, the saturated spectra, the equality cases (3.2), and the
coupled \((D,p)=(21,73)\) regression.
