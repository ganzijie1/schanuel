# Note 1846. The prefix Pluecker bound is quadratic-logarithmic unconditionally and quadratic only conditionally

## 1. Verdict

Put

\[
 U=e^{2t}-1,\qquad V=-\log(1-t),
\]

and let \(C=C_{D,T}\) be the \(T\times D^2\) integer matrix

\[
 C_{n,(i,j)}=D^n\left({U^i\over i!}{V^j\over j!}\right)(0),
 \quad 0\le n<T,\quad 0\le i,j<D.                 \tag{1.1}
\]

For a \(T\)-set \(S\) of columns write

\[
 \Delta_T(C)=\gcd_{|S|=T}\det C_S,
 \qquad p_S={\det C_S\over\Delta_T(C)}.             \tag{1.2}
\]

The proposed uniform estimate

\[
                         \max_S|p_S|\le \exp(O(T^2))              \tag{1.3}
\]

in the mesoscopic range

\[
                   D\log D=o(T),\qquad T=o(D^2)                   \tag{1.4}
\]

is **not proved by the present determinant technology**.  The unconditional
bound obtained below is

\[
             \boxed{\log\max_S|p_S|=O(T^2\log D)}.                \tag{1.5}
\]

Exact data and the confluent rectangular model both put the natural scale at
\(T^2\log D\), so (1.3) is doubtful.  However, a raw determinant of that
size is not an asymptotic counterexample to (1.3): its common determinantal
divisor may contain the same leading mass.  A proof that (1.3) is false still
requires one primitive lower bound, equivalently an upper bound for
\(\Delta_T(C)\) along a family with a \(T^2\log D\) minor.  This distinction
is essential and is not replaced by finite computation.

## 2. Exact positive Stirling formula

Let \(S(r,i)\) be a Stirling number of the second kind and \(c(m,j)\) an
unsigned Stirling number of the first kind.  The exponential generating
functions give

\[
 D^r{U^i\over i!}(0)=2^rS(r,i),\qquad
 D^m{V^j\over j!}(0)=c(m,j).                         \tag{2.1}
\]

Leibniz therefore gives the entry formula

\[
 \boxed{C_{n,(i,j)}=
 \sum_{r=0}^n {n\choose r}2^rS(r,i)c(n-r,j).}        \tag{2.2}
\]

In particular every entry is a nonnegative integer.  Since

\[
 i!S(r,i)\le i^r,\qquad c(m,j)\le m!,                \tag{2.3}
\]

we obtain, with the usual \(0^0=1\) convention,

\[
\begin{aligned}
 C_{n,(i,j)}
 &\le {n!\over i!}\sum_{r=0}^n{(2i)^r\over r!}\\
 &\le n!e^{2i}\le n!e^{2D}.                         \tag{2.4}
\end{aligned}
\]

This estimate is crude but uniform in the column.

## 3. An unconditional primitive-minor bound

Hadamard's inequality applied row by row to any \(T\times T\) minor gives

\[
 |\det C_S|
 \le \prod_{n=0}^{T-1}\left(\sqrt T\,n!e^{2D}\right).            \tag{3.1}
\]

Because \(\Delta_T(C)\ge1\), the same upper bound holds for every primitive
coordinate.  Thus

\[
 \boxed{
 \log\max_S|p_S|
 \le {T\over2}\log T+\sum_{n=0}^{T-1}\log(n!)+2DT.}              \tag{3.2}
\]

Barnes--Stirling summation yields

\[
 \sum_{n<T}\log(n!)={1\over2}T^2\log T-{3\over4}T^2
 +O(T\log T),                                                   \tag{3.3}
\]

so

\[
 \log\max_S|p_S|\le {1\over2}T^2\log T+O(T^2+DT).               \tag{3.4}
\]

Under (1.4), \(DT=o(T^2)\), and \(T<D^2\) gives

\[
                       \log\max_S|p_S|=O(T^2\log D),              \tag{3.5}
\]

which proves (1.5).  Notice that this theorem already concerns the
primitive minors; no saturation assumption is hidden in it.

## 4. Why the extra logarithm is structurally plausible

For the tangent confluent family

\[
             { (e^{2t}-1)^i\over i!}{t^j\over j!},
 \qquad 0\le i<I,\quad 0\le j<J,\quad T=IJ,          \tag{4.1}
\]

the first \(T\) ordinary derivatives have the exact determinant

\[
 \boxed{
 |M^{\rm tan}_{I,J}|=
 2^{J^2\binom I2}
 \left(\prod_{h=1}^{I-1}h!\right)^{J^2-J}.}           \tag{4.2}
\]

Indeed, the change from \(U^i/i!\) to \(e^{2it}\) is triangular with
diagonal \(1/i!\), while the confluent Vandermonde contributes

\[
 \left(\prod_i\prod_{j<J}j!\right)
 \prod_{k<\ell}(2\ell-2k)^{J^2};                     \tag{4.3}
\]

the \(j!\)'s are cancelled by the divided \(t^j/j!\) columns.  Consequently,

\[
 \log |M^{\rm tan}_{I,J}|
 ={1\over2}(1-J^{-1})T^2\log I+O(T^2).               \tag{4.4}
\]

Thus a \(T^2\log I\) term is already present in the linearized mixed curve.
For the true logarithmic columns \(V^j/j!\), exact determinants through the
checked range are at least the tangent values, but the all-\((I,J)\) inequality
is recorded only as a conjectural total-positivity statement here.  More
importantly, even an all-order raw lower bound would still not imply a
primitive lower bound without controlling (1.2).

A particularly relevant anisotropic choice is

\[
 I=D,\qquad J=\lceil(\log D)^2\rceil,
 \qquad T=IJ.                                         \tag{4.5}
\]

It obeys (1.4), and (4.4) has size \(\frac12T^2\log D+O(T^2)\).
This is the clean candidate family for refuting (1.3).  The missing theorem
is not nonvanishing or sign; it is the primitive-content estimate

\[
                  \log\Delta_T(C)=o(T^2\log D)                    \tag{4.6}
\]

for this family, together with transfer of (4.2) from \(t\) to \(V\).

## 5. Exact primitive data

Complete enumeration gives the following normalized maxima.

\[
\begin{array}{c|c|c|c|c}
D&T&\Delta_T(C)&\max_S|p_S|&\log(\max|p_S|)/T^2\\ \hline
3&4&2&48&0.242\\
3&5&4&576&0.254\\
3&6&8&14400&0.266\\
3&7&32&270000&0.255\\
3&8&1024&531672&0.206\\
4&6&4&71680&0.311\\
4&7&8&13608960&0.335\\
4&8&16&5122252800&0.349
\end{array}                                                        \tag{5.1}
\]

These values show that primitive normalization does not erase the rapid
growth in small degrees.  They do not decide a big-\(O\) asymptotic.
Likewise, the Gram-volume proxy of Note 1842 has

\[
 {\log\det L\over T^2}=0.381,0.449,\ldots,0.838
 \quad(D=4,5,\ldots,14,\ T=\lfloor D^{3/2}\rfloor),               \tag{5.2}
\]

and its quotient by \(\log D\) is already near \(0.3\).  This is evidence
for a quadratic-logarithmic scale, not a theorem, because the proxy uses
numerical lattice reduction in its larger cases.

## 6. Exact implication for Note 1842

Note 1842's balanced-basis estimate reads

\[
 \max_k\log\|b_k\|_\infty
 \le {\log\det L\over q}+{\eta\over q}+\sigma,
 \qquad q=D^2-T.                                     \tag{6.1}
\]

The Cauchy--Binet identity is exact:

\[
 \det L=\left(\sum_{|S|=T}p_S^2\right)^{1/2}.        \tag{6.2}
\]

Using only (3.5) gives

\[
 {\log\det L\over q}
 =O\left({T^2\log D\over D^2}
          +{T\log D\over D^2}\right).               \tag{6.3}
\]

This is \(o(T)\) precisely because \(T=o(D^2/\log D)\), a smaller window
than the requested \(T=o(D^2)\).  To cover the entire mesoscopic window by
this route one needs either

\[
 \max_S|p_S|\le\exp(O(T^2))                          \tag{6.4}
\]

or another argument that averages Pluecker mass more efficiently.  Hence
(6.4) remains a **downstream condition**, not a completed lemma.

## 7. What has and has not been closed

The following statements are now rigorous.

1. Every normalized entry has the positive formula (2.2).
2. Every primitive maximal minor satisfies the explicit bound (3.2).
3. In the mesoscopic range this gives \(\exp(O(T^2\log D))\).
4. The tangent rectangular model has the exact \(T^2\log I\) determinant
   (4.2).

The following statements remain open and must not be quoted as proved.

1. Uniform \(\exp(O(T^2))\) control of all primitive minors.
2. Its asymptotic negation for the true \(U,V\) endpoint matrix.
3. The total-positivity transfer from the tangent determinant to all true
   logarithmic rectangles.
4. A sub-\(T^2\log D\) bound for their common determinantal divisor.

Thus the present answer is not “quadratic bound proved” and not “quadratic
bound disproved.”  It is a proved quadratic-logarithmic theorem plus a
single explicit primitive-content gate separating the two outcomes.

## 8. Verification

Run

```text
python tools/check-note1846-prefix-pluecker-scale.py
python tools/check-note1846-prefix-pluecker-scale.py --extended
```

The default checker verifies (2.2), integrality and the entry bound, the
exact tangent determinant (4.2), the true-versus-tangent finite comparisons,
and the \(D=3\) rows of (5.1).  The extended mode additionally enumerates
the slower \(D=4\) rows.
