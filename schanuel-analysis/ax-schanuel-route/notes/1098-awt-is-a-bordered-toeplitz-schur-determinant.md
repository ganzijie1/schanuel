# AWT is a bordered Toeplitz Schur determinant

Status: the wall evaluation matrix of Note 1094 is converted exactly into
bordered Toeplitz determinants.  A Gram/Cauchy--Binet form removes
cancellation between different Pluecker coordinates.  The confluent-
Vandermonde theorem proves that every fixed Ferrers matching contributes a
nonzero factor.  It does not prevent cancellation between equal-weight
matchings inside one bordered minor.  The explicit `A_d/B_d` competitors of
Note 1073 show that such multiplicity is present on every page.  Thus the
reduction is exact, but the presently known 1066 cofactor theorem does not
prove `AWT(s)`.

## 1. Old Toeplitz block and wall border

Let `P` be the lower rectangular Toeplitz matrix of Note 1094, after
discarding dependent rows, so

\[
 P\in k^{r\times N},
 \qquad r=BR-F_s,
 \qquad N=BR.                                    \tag{1}
\]

Its entries are

\[
 P_{(q,d),(u,c)}=[t^{q-u}]G_{d,c}(t).           \tag{2}
\]

Let `E` be any ordered family of `m` wall rows.  For `AWT`, these are the
rows selected by the `Q,P,rho` wall order.  Choose a pivot-column set `I`,
`|I|=r`, with `P_I` invertible, and write `J` for the complementary columns.

The canonical right-kernel chart is

\[
 Z=\begin{pmatrix}-P_I^{-1}P_J\\I_J\end{pmatrix}.               \tag{3}
\]

Hence the wall map modulo the old rows is the Schur matrix

\[
 \boxed{S=EZ=E_J-E_IP_I^{-1}P_J.}               \tag{4}
\]

For a set `K subset J`, `|K|=m`, define the bordered Toeplitz determinant

\[
 D_{I,K}=det
 \begin{pmatrix}
 P_I&P_K\\E_I&E_K
 \end{pmatrix},                                  \tag{5}
\]

where columns are kept in the displayed `(I,K)` order.  Schur complementation
gives the exact identity

\[
 \boxed{D_{I,K}=\det(P_I)\det(S_K).}             \tag{6}
\]

Restoring natural increasing column order multiplies (6) by
`(-1)^nu(I,K)`, with `nu(I,K)` as in Note 1069.  There is no further hidden
sign.

## 2. Insert the inverse-system probes

Let `X` be the matrix whose columns are any chosen principal parts

\[
 X_{i,k}=\pi_B(t^{B+k}G(t)^{-1}e_i)             \tag{7}
\]

from Note 1094.  Since `PX=0`, there is a unique coordinate matrix `C` with

\[
 X=ZC.                                          \tag{8}
\]

The wall evaluation matrix is therefore

\[
 \boxed{\Lambda=EX=SC.}                         \tag{9}
\]

For `m` selected probes `A`, Cauchy--Binet and (6) give

\[
 \boxed{
 \det\Lambda_A
 ={1\over\det P_I}
 \sum_{\substack{K\subset J\\|K|=m}}
 D_{I,K}\det C_{K,A}.}                         \tag{10}
\]

Equation (10) is the requested bordered Toeplitz form of `AWT`.  The
adjugate formula of Note 1094 makes every entry of `C` explicit; no abstract
kernel basis remains.

It also separates two possible cancellations:

1. cancellation between different quotient-column sets `K` in (10);
2. cancellation between Ferrers matchings inside a single `D_(I,K)`.

## 3. Basis-free Gram form

The first cancellation can be removed completely if only rank, rather than
one signed `AWT` minor, is needed.  Put

\[
 \Pi=I-P^T(PP^T)^{-1}P.                         \tag{11}
\]

Then

\[
 \Gamma=E\Pi E^T                               \tag{12}
\]

is the Gram matrix of the wall rows in the old quotient.  Schur
complementation followed by Cauchy--Binet yields

\[
 \boxed{
 \det\Gamma=
 {\displaystyle
  \sum_{|L|=r+m}
  \det\left(\begin{bmatrix}P\\E\end{bmatrix}_{L}\right)^2
  \over
  \displaystyle\sum_{|I'|=r}\det(P_{I'})^2}.}                  \tag{13}
\]

The denominator is positive.  Distinct bordered Pluecker coordinates in
the numerator cannot cancel.  If a Rees parameter `lambda` is retained,
the highest coefficient of the numerator is

\[
 \sum_{L:\,e_L=e_{max}}c_L^2>0                 \tag{14}
\]

as soon as one highest-degree bordered coordinate has `c_L != 0`.

Thus a proof of one nonzero leading bordered minor suffices.  Formula (13)
does not require its sign.

## 4. What the confluent Vandermonde proves

Apply the Rees/Taylor transformation and fix one Ferrers multiplicity
vector

\[
 \mu=(\mu_0,\ldots,\mu_s).                     \tag{15}
\]

The Hermite part of the corresponding matching is, up to the already
declared row and column signs,

\[
 V_\mu=
 {\prod_v\prod_{j=0}^{\mu_v-1}j!
  \over\prod_{h=0}^{m-1}h!}
 \prod_{v<v'}(v'-v)^{\mu_v\mu_{v'}}.           \tag{16}
\]

It is strictly positive in the ordered nodes `0<1<...<s`.  This is the
confluent-Vandermonde input used in the 1066 PHF cofactor proof.

For a bordered coordinate `L`, however, its top Rees coefficient has the
form

\[
 c_L=sum_{M\in\mathcal M_L^{max}}
 \epsilon(M)a(M)V_{\mu(M)},                    \tag{17}
\]

where `M_L^max` is the set of maximal-weight source/Ferrers matchings,
`a(M)` is the nonzero chart and Toeplitz coefficient, and `epsilon(M)`
contains the matching and column-sort signs.  Formula (16) proves every
summand in (17) is nonzero.  It proves `c_L != 0` only if one additionally
knows that:

* `M_L^max` is a singleton; or
* all summands in (17) have the same sign; or
* their signed sum has another closed nonzero determinant factorization.

The scalar PHF cofactor has the first property.  The stable bordered
determinants do not.

## 5. Explicit equal-weight competitors

For every current deficit `2<=d<=D`, the honest source contains

\[
 A_d=(d,0,0),
 \qquad B_d=(d-2,0,1),                          \tag{18}
\]

with leading series

\[
 g_{A_d}=w^d+O(t),
 \qquad g_{B_d}=tw^d+O(t^2).                   \tag{19}
\]

Therefore the shifted source columns

\[
 (u,A_d),qquad(u-1,B_d)                        \tag{20}
\]

reach the same radial/deficit slot with the same total Rees weight.  They
give two maximal paths in (17).  At leading order their two column vectors
are proportional, so the two permutation terms of the corresponding
two-column leading determinant cancel.

This is the smallest local obstruction: it is already a `2 x 2` equal-
weight block.  The nonzero stable quotient found on finite pages comes from
subleading cross-depth corrections, not from selecting one of the two
leading paths.  Across `2s` current deficits these competitors occur
simultaneously, so uniqueness of the PHF cofactor cannot be iterated.

The Gram square (13) does not repair this internal cancellation.  It squares
`c_L` only after the sum (17) has been formed.  If that sum is zero, its
square is zero.

## 6. Exact remaining determinant target

Equations (10) and (13) reduce `AWT(s)` to either of the following concrete
statements.

### Signed probe form

For the probes ordered by the wall monomials, prove

\[
 \sum_K D_{I,K}\det C_{K,A}\ne0,              \tag{21}
\]

with its initial matrix triangular in the `Q,P,rho` order.

### Gram/Pluecker form

Exhibit one column set `L` for which the internal matching sum (17) is
nonzero:

\[
 \boxed{c_L\ne0.}                               \tag{22}
\]

Then (13)--(14) prove wall rank without controlling the sign of the final
determinant.

The confluent-Vandermonde theorem supplies all nonzero factors `V_mu` in
(17), but the required source matching sum remains.  A viable next step is
to identify that sum with a Schur polynomial or an LGV determinant **after**
the `A_d/B_d` pairs have been combined into their exact Cauchy correction.
Applying the 1066 cofactor formula before that combination leaves the
equal-weight cancellation unresolved.

## 7. Conclusion

The wall evaluation matrix is now an explicit bordered Toeplitz Schur
determinant, and its rank has the positive Gram expansion (13).  This is a
strict reduction: cancellation between different maximal minors has been
eliminated.  But the available confluent-Vandermonde theorem controls only
one matching at a time.  The first nonzero coefficient of a bordered minor
contains several equal-weight matchings, beginning with (20), so its
nonvanishing does not follow from PHF.

Accordingly, `AWT(s)` remains open at the internal source-matching sum
(17), not at the Schur-complement or Vandermonde factors.
