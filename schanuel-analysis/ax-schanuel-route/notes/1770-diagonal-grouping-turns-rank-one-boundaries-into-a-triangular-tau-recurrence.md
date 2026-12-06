# Note 1770. Diagonal grouping turns rank-one boundaries into a triangular tau recurrence

## 1. Result

Put every row variable on the actual exponential diagonal

\[
 U_j=\Theta^j.
\]

Then Note 1764 gives an exact univariate grouped-coefficient recurrence.
It is a rank-one nonlinear continuant (or tau recurrence), rather than a
sum over exponentially many allocations.  Exact calculation through four
real ordered layers gives primitive initial valuations

\[
 0,1,3,6=\binom{s}{2}\qquad(1\leq s\leq4),             \tag{1.1}
\]

and the corresponding leading coefficients have sign `(-1)^s` for every
`alpha>0,b>1` with irrational `alpha`.

The first genuine carry in layer two is the negative coefficient proved in
Note 1767.  The first grouped coefficients in layers three and four factor
completely into manifestly positive factors, up to the alternating sign.
Thus the actual evidence supports a **triangular leading-term theorem**, not
termwise same-signness.

This is still a four-layer theorem.  Formula (2.5) below is valid at every
depth, but the valuation law and leading-sign law have not yet been proved
for arbitrary depth.

## 2. Exact grouped generating-function recurrence

Use the positive normalization

\[
 S^{(0)}(t)=(b-1)S_1(t)
 =\begin{pmatrix}(b-1)t+1&-1\\ b&(b-1)t-b\end{pmatrix}. \tag{2.1}
\]

After rows `1,...,s-1` have been processed, set

\[
 \begin{aligned}
 p_{s,0}&=S^{(s-1)}(s\alpha)(1,\Theta^s)^t,\\
 p_{s,1}&=S^{(s-1)}(s\alpha+1)(1,b\Theta^s)^t,\\
 P_s&=(p_{s,0},p_{s,1}),\qquad
 \delta_s(\Theta)=\det P_s.                          \tag{2.2}
 \end{aligned}
\]

The fraction-free Darboux factor is

\[
 \widehat Q_s(t)=P_s
 \operatorname {diag}(t-s\alpha,t-s\alpha-1)
 \operatorname {adj}P_s.                             \tag{2.3}
\]

Let `m_s` be the common `Theta`-valuation of its four entries and use the
primitive positive gauge

\[
 \overline Q_s=\Theta^{-m_s}\widehat Q_s,qquad
 S^{(s)}=\overline Q_sS^{(s-1)}.                     \tag{2.4}
\]

For a future row `r>s`, let `H_{s,r}` be its adjacent determinant after
these `s` updates, and put `y=Theta^r`, `z=(r-s)alpha`.  Specializing the
rank-one identity (3.3) of Note 1764 gives the exact recurrence

\[
 \boxed{
 H_{s,r}=\Theta^{-2m_s}\delta_s
 \bigl(\delta_s z^2H_{s-1,r}+A_{s,r}B_{s,r}\bigr),}   \tag{2.5}
\]

where

\[
 \begin{aligned}
 A_{s,r}&=e_2^t\operatorname {adj}P_s
 S^{(s-1)}(r\alpha)(1,y)^t,\\
 B_{s,r}&=e_1^t\operatorname {adj}P_s
 S^{(s-1)}(r\alpha+1)(1,by)^t.                       \tag{2.6}
 \end{aligned}
\]

Also `delta_s=H_{s-1,s}`.  Equations (2.5)--(2.6) are the requested
grouped generating-function recurrence: every coefficient of a fixed
total scalar weight is collected before the next update, and the only new
source is the product of two scalar boundary series.

It is not yet a scalar three-term recurrence, because `A` and `B` must be
transported.  But it is a fixed rank-one augmented state.  In particular,
the carry state is not indexed by partitions of the weight.

## 3. The first four primitive leading terms

Write `q=b-1` and define

\[
 A=q(\alpha+1)^2+4\alpha,                             \tag{3.1}
\]

\[
 B=q(\alpha+1)^2(2\alpha+1)^2
   +12\alpha(2\alpha^2+1).                            \tag{3.2}
\]

Both are strictly positive for `alpha>0,q>0`.  Exact truncated polynomial
arithmetic gives `m_1,m_2,m_3=0,0,2` and

\[
 \begin{array}{c|c|l}
 s&\nu_\Theta(\delta_s)&[\Theta^{\nu_s}]\delta_s\\ \hline
 1&0&-bq,\\
 2&1&\alpha^2b^2q^4A,\\
 3&3&-\alpha^6b^7(\alpha-1)^2(\alpha+1)^2q^{12}A,\\
 4&6&4\alpha^{20}b^{20}(\alpha-1)^4(\alpha+1)^4
       q^{36}A^4B.
 \end{array}                                          \tag{3.3}
\]

The only apparent interior zero is `alpha=1`; it is unavailable in the
irrational-node regime.  Hence all four leading terms are nonzero and have
sign `(-1)^s` throughout the required positive chamber.

There is also a sharper tropical pattern behind (3.3).  If `v_Theta` is
applied entrywise to the primitive matrix after `s` updates, the observed
matrix is

\[
 \begin{pmatrix}
 \lfloor s^2/4\rfloor&\lfloor(s-1)^2/4\rfloor\\
 \lfloor(s+1)^2/4\rfloor&\lfloor s^2/4\rfloor
 \end{pmatrix}.                                      \tag{3.6}
\]

For the next pivot, its two entries are led by the first column.  Therefore
the predicted determinant valuation is

\[
 \lfloor(s-1)^2/4\rfloor+\lfloor s^2/4\rfloor
 =\binom{s}{2}.                                      \tag{3.7}
\]

The common monomial removed from the `s`th fraction-free Darboux factor is
predicted to have valuation

\[
 m_s=2\lfloor(s-1)^2/4\rfloor.                       \tag{3.8}
\]

Exact generic rational specialization verifies (3.6)--(3.8), the
triangular numbers, and alternating leading signs through layer nine.
This is strong evidence but not a proof over the whole positive parameter
chamber: an all-depth proof must show that the adjacent Casoratian of the
two leading first-column functions never cancels and has the required
orientation.  Once that scalar assertion is known, the valuation part of
the induction is forced by (3.6)--(3.8).

Layer two has a lower, allocation-unique coefficient at weight one.  Its
first tied carry is weight two.  In the present normalization it is

\[
 [\Theta^2]\delta_2=-\alpha^2bq^4P_\alpha(q),          \tag{3.4}
\]

where

\[
 \begin{aligned}
 P_\alpha(q)={}&\alpha^2(\alpha+1)^2q^3
 +2(2\alpha+1)((\alpha-1)^2+2)q^2\\
 &+6(-\alpha^2+4\alpha+1)q+16\alpha>0.               \tag{3.5}
 \end{aligned}
\]

This is exactly Note 1767 with the extra positive factor `q^4` caused by
normalizing (2.1).  At layer three the leading weight three is already a
carry (`U_3` ties `U_1U_2`); at layer four the first surviving weight is
six and its grouped coefficient is the last line of (3.3).  Thus both new
first carries survive with fixed sign although their individual
allocations need not.

## 4. Stieltjes/PF interpretation and the next lemma

Recurrence (2.5) has the shape of a Darboux tau/continuant recurrence:
an old term times a square plus one product of boundary functions.  The
positive factors `A,B` in (3.3) are compatible with positive Jacobi
parameters after the alternating sign and valuation are removed.

This does **not** yet prove that the whole coefficient sequence is PF or
that its generating function has a Stieltjes continued fraction.  Raw
coefficients are signed, and no all-order Hankel-minor identity has been
established.  Calling the sequence Stieltjes at this point would merely
rename the desired theorem.

The economical next target is the following weaker statement.

> **Primitive triangular carry lemma.**  After removing the common
> diagonal monomial at every rank-one Darboux update,
> `nu_Theta(delta_s)=binom(s,2)`, and
> `(-1)^s[Theta^binom(s,2)]delta_s>0` for all positive irrational
> `alpha` and `b>1`.

This lemma alone supplies one nonzero grouped coefficient per completed
row and is compatible with the `Theta(r^2)` pivot schedule of Note 1763.
It is strictly weaker than coefficientwise PF and avoids the false
termwise orientation statement refuted by Note 1767.

## 5. Checker

`tools/check-depth-four-grouped-carry.py` performs truncated exact
arithmetic over `QQ[alpha,b][Theta]`, constructs the literal pivot and
fraction-free Darboux factors, removes only their common diagonal monomial,
and verifies (3.3)--(3.5).  No numerical fitting is used.

`tools/explore-numeric-grouped-carry-valuations.py` gives the separate
depth-nine generic rational audit of (3.6)--(3.8); it is evidence for the
all-depth tropical induction, not its symbolic proof.
