# The first elliptic Eisenstein cofactor is exactly 256

## The first cusp form above the target boundary

The modular curve with full level two is closely related to level four
after choosing the standard $q$-coordinate.  Its first one-dimensional
cuspidal eigenspace relevant to a nontrivial symmetric-power coefficient
system is represented by

\[
f(\tau)=\eta(2\tau)^{12}
=q\prod_{n\geq1}(1-q^{2n})^{12}
\in S_6(\Gamma_0(4)).
\]

Write

\[
f=\sum_{n\geq1}a_nq^n.
\]

It is the unique normalized Hecke eigenform of weight 6 and level 4.

## The odd Eisenstein stabilization

Put

\[
G_6(q)=\sum_{\substack{n\geq1\\n\text{ odd}}}\sigma_5(n)q^n.
\]

The local Euler-factor identity at 2 gives

\[
G_6(\tau)=
\frac{-E_6(\tau)+33E_6(2\tau)-32E_6(4\tau)}{504}.
\]

Indeed, if $n=2^rm$ with $m$ odd, then

\[
\sigma_5(2^rm)=
(1+32+\cdots+32^r)\sigma_5(m),
\]

and the operator $1-33V_2+32V_4$ kills every coefficient with
$r\geq1$.  The displayed Eisenstein combination has zero constant term
and integral Fourier coefficients.

## Exact congruence

Both $f$ and $G_6$ have weight 6 and level 4.  Since

\[
[\operatorname{SL}_2(\mathbb Z):\Gamma_0(4)]=6,
\]

their Sturm bound is

\[
\frac{6\cdot6}{12}=3.
\]

The coefficients through $q^3$ are

\[
f=q-12q^3+O(q^5),
\qquad
G_6=q+244q^3+O(q^5).
\]

Thus

\[
f-G_6=-256q^3+O(q^4)
\]

and all coefficients through the Sturm bound are divisible by 256.
Sturm's theorem proves

\[
\boxed{f\equiv G_6\pmod{256}}.
\]

The coefficient of $q^3$ shows that the modulus is exactly $256$, not
$512$.  In particular, for every odd prime $p$,

\[
a_p\equiv1+p^5\pmod{256}.
\]

The Fourier product, the first coefficients, the odd-index congruence, and
the exact gcd through the test range are checked by
`compute-x2-weight6-eisenstein-congruence.py`.

## Meaning for the ERH transfer

This is the first genuinely nonunit finite cofactor found in the modular
route.  It is not a tensor-power artifact: it measures an integral
congruence between a cuspidal elliptic eigensystem and the odd Eisenstein
eigensystem.  Rationally the two systems split; integrally their Hecke
eigencharacters meet modulo $2^8$.

This is structurally much closer to the recent ERH determinant method than
the pointwise Frobenius matrices of Note 366:

\[
\text{two rationally distinct period systems}
\quad+\quad
\text{a nontrivial integral congruence module}.
\]

## Why it does not yet prove the logarithm product

The target Kummer letters live in the scalar cusp-divisor constituent of
Note 372, where $T_p$ acts by $p+1$.  The new congruence lies in weight 6,
with Eisenstein eigenvalue $1+p^5$.  A proof still needs an arithmetic
weight-changing map

\[
\operatorname{Sym}^2(\text{target Kummer extension})
\longrightarrow
\text{weight-6 Eisenstein/cuspidal congruence line}
\]

whose archimedean regulator contains the symmetric product
$(\log2)(\log3)$.  Standard $K_2$ regulators are alternating and kill this
component (Note 347), while a mere tensor product leaves the cofactor
separate from the target (Note 362).

Moreover $2^8$ is fixed.  An asymptotic determinant proof requires a tower
in which the accumulated congruence length grows at the same leading rate
as the archimedean norm.  One isolated congruence cannot dominate the
height ledger.

**THEOREM.**  The first nontrivial elliptic/Eisenstein layer over the
level-two target carries an exact congruence cofactor $2^8$.

**LIVE TARGET.**  Determine the congruence lengths in the higher even
weights of level four and test whether their cumulative 2-adic valuation
has quadratic growth.  In parallel, search for an ordered Eisenstein-symbol
map from the two Kummer letters to this tower.  Both properties are needed:
growth without coupling is a spectator, while coupling without growing
cofactor returns to the critical determinant barrier.
