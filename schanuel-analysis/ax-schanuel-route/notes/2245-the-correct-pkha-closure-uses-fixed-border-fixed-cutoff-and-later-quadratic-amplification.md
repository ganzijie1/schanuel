# Note 2245. The correct PKHA closure uses fixed border, fixed cutoff, and later quadratic amplification

## 1. Why the limits must be nested

Let \(P(L)=0\), and let \(r\ge1\) be the first nonzero Taylor order of
\(P\) at \(L\). Choose an integral direction \(v\) with

\[
 \varepsilon_r=\frac1{r!}D_v^rP(L)\ne0.           \tag{1.1}
\]

Trying to make one scalar algebraic approximation to \(P(L)\) small at
the same scale as the global determinant loses a factor of the
interpolation height, as shown in Note 2242. The correct order of choices
is instead:

1. fix \(r\) and a finite shifted-Ferrers border size \(k\);
2. choose a finite, independently chosen algebraic logarithm cutoff
   \(\mathbf N\) from a cofinal family on which the relation--Hankel
   branch has positive net surplus;
3. choose the Catalan/Hankel amplification order \(m\) after
   \((r,k,\mathbf N)\), with \(m\to\infty\);
4. after obtaining a local equation independent of \(m\), let the
   anisotropic cutoffs \(\mathbf N\to\infty\).

Thus every cutoff and border cost is \(o(m^2)\), while the amplifier has
a quadratic margin.

## 2. The algebraic finite-cutoff statement to force

For such a fixed \((r,k,\mathbf N)\), form the algebraic Pluecker--Kummer
truncation coordinates of Notes 2231--2235 and attach the \(k\) shifted-
Ferrers border rows. Let \(\Pi_{m,\mathbf N,J}\) range over every complete
bordered top Pluecker coordinate, including every allowed selection \(J\)
of the redundant Hankel columns.

The required PKHA estimate is strong enough to imply, after the declared
algebraic-integer clearing,

\[
 |N_{E/\mathbf Q}(\Pi_{m,\mathbf N,J})|<1           \tag{2.1}
\]

for all sufficiently large \(m=m(r,k,\mathbf N)\). Hence

\[
 \boxed{\Pi_{m,\mathbf N,J}=0\quad\text{for every }J.} \tag{2.2}
\]

The estimate must be uniform in \(J\), exactly as Lemma 12.2 and
Proposition 12.3 of arXiv:2611.39117 are uniform in the selected minor.
The generalized Kummer Hankel core of Note 2243 supplies nonzero/sign
control internally, but Note 2244 shows that the strict inequality in
(2.1) must come from the *combined* labelled-collision, relation border
and shared pivot ledger.

## 3. Remove the growing amplifier before taking the analytic limit

Complete bordered Pluecker vanishing (2.2), together with the nonzero
base rank, implies that the fixed finite border lies in the fixed row
span. Unlike the invalid application in Note 2215, we do not claim that
the coefficient vector of \(P\) is killed by all derivative rows. We only
extract the finite local Pluecker equations belonging to the declared
shifted-Ferrers border.

After this extraction, the equations depend on \((P,r,k,\mathbf N)\) but
not on \(m\) or on a moving complementary basis. The Hankel amplifier has
served only to force exact algebraic zeros and can be discarded.

## 4. Anisotropic tail rigidity and the exact border

Let the independent cutoffs tend to infinity along generic rational
slopes, as in Note 2214. Every fixed local Pluecker equation is a fixed
polynomial in finitely many Cayley/logarithm tails. A unique least
exponential weight prevents cancellation. If the algebraic truncation
equation vanishes for every sufficiently large anisotropic cutoff, its
constant term must vanish. That constant term is the same local
Pluecker coordinate with the exact logarithm operators inserted.

Therefore PKHA yields

\[
 \Pi_{\log,J}=0                                    \tag{4.1}
\]

for every exact shifted-Ferrers border coordinate required below.

## 5. The corrected contradiction

On the exact directional germ,

\[
 P(L+zv)=\varepsilon_rz^r+\sum_{q>r}\varepsilon_qz^q.
\]

Use columns \(z^jP(L+zv)\), \(0\le j<k\), and coefficient rows
\([z^{r+i}]\), \(0\le i<k\). Their matrix is lower triangular with
diagonal \(\varepsilon_r\), so

\[
 \boxed{\det F_k^{(r)}=\varepsilon_r^k\ne0.}       \tag{5.1}
\]

Equation (4.1) says this same declared exact-border coordinate vanishes,
contradicting (5.1). This uses the first nonzero Taylor factor, not the
false fixed-kernel assertion of Note 2215.

Consequently, once PKHA proves (2.1) for every fixed border and a
cofinal family of sufficiently large anisotropic cutoffs,
ALS follows.

## 6. Remaining quantitative theorem

The sole arithmetic theorem left in this closure is now sharply stated:

> **Uniform fixed-border PKHA.** For every fixed \((P,r,k)\) there is a
> cofinal family of anisotropic cutoffs \(\mathbf N\) such that the
> conjugate-tuple interpolation determinant
> admits arbitrarily large algebraic Kummer--Hankel amplifiers whose
> complete bordered Pluecker coordinates have a strict all-place
> quadratic surplus, uniformly in every column selection.

It must include the generalized Hilbert cost of Note 2244, the reference
labelled collision, edge-union matching, lcm/Smith content, and pivot
reservoir sharing.  The cofinal cutoff qualification is essential:
Proposition 12.3 has a maximum of two negative branches, so an arbitrarily
large labelled-collision constant cannot compensate a non-positive
relation--Hankel branch at a small fixed cutoff.  No moving-cutoff
determinant is passed directly to a limit.

## 7. Verification

Run `python tools/check-note2245-three-scale-closure.py`.
