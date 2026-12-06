# The formal Ferrers boundary packet is unconditionally a mod-two unit

## 1. Result

Put (g=1-e^{-V}) and (f=(e^{2g}-1)/2). In the divided-power basis
(g^{[r]}=g^r/r!), the exact expansions are

\[
f=\sum_{r\ge1}c_rg^{[r]},\qquad
{f^2\over2}=\sum_{r\ge2}d_rg^{[r]},                     \tag{1.1}
\]

with

\[
c_r=2^{r-1},\qquad d_r=2^{r-2}(2^{r-1}-1).              \tag{1.2}
\]

Consequently

\[
v_2(c_r)=r-1,qquad v_2(d_r)=r-2.                       \tag{1.3}
\]

For the (j)-th column of the three-layer rectangle, (0\le j<D), the
first square-layer packet beyond the upper Ferrers boundary is

\[
r_j=D+1-j.                                               \tag{1.4}
\]

Its coefficient divided by Note 1875's staircase weight is

\[
{d_{r_j}\over2^{D-1-j}}=2^{r_j-1}-1\equiv1\pmod2.      \tag{1.5}
\]

Moreover every higher packet (r>r_j), after the same normalization, is
divisible by (2^{r-r_j}). Therefore the associated-graded map on the
formal Ferrers boundary quotient is unit triangular over (mathbf F_2):

\[
\boxed{\det \operatorname {gr}(\partial_D)=1\in\mathbf F_2}.
                                                                    \tag{1.6}
\]

This is an unconditional all-(D) theorem and supplies the explicit
Ferrers determinant requested after Note 1875. It is not yet a proof of
PL1 for the actual jet-Schur tail. The remaining issue is a strictness
statement: the analytic jet projection and Schur elimination must induce
the formal boundary filtration without allowing a lower packet to re-enter
at the same associated-graded degree.

## 2. Proof of the coefficient formula

Since (1+2f=e^{2g}),

\[
f={e^{2g}-1\over2}
=\sum_{r\ge1}2^{r-1}g^{[r]},                            \tag{2.1}
\]

which gives (c_r). Also

\[
{f^2\over2}={e^{4g}-2e^{2g}+1\over8}.
\]

For (r\ge2), its (g^{[r]})-coefficient is

\[
{4^r-2\cdot2^r\over8}
=2^{r-2}(2^{r-1}-1),                                    \tag{2.2}
\]

giving (d_r). The parenthesis is odd, so (1.3) is exact.

The inverse coordinate is integral as well:

\[
g={1\over2}\log(1+2f)
=\sum_{r\ge1}(-1)^{r-1}2^{r-1}(r-1)!f^{[r]}.            \tag{2.3}
\]

Thus the complete divided-power coordinate change is a triangular
automorphism over (mathbf Z_2). Only truncation at the rectangular
Ferrers boundary can create a Smith cost.

## 3. The explicit boundary matrix

Order the boundary columns so that their first escaping layers
(r_j=D+1-j) are increasing. For two boundary indices (i,j), define

\[
H_{ij}=\begin{cases}
d_{r_i}/2^{r_j-2},&r_i\ge r_j,\\
0,&r_i<r_j.
\end{cases}                                             \tag{3.1}
\]

This is the coefficient matrix obtained by retaining a packet when it is
on or above the boundary depth of the source column. It is triangular, and

\[
v_2(H_{ij})=r_i-r_j\quad(r_i\ge r_j).                   \tag{3.2}
\]

Hence its diagonal entries are odd and all strict triangular entries are
even. Reduction modulo two gives

\[
H_D\equiv I_D\pmod2,qquad\det H_D\equiv1\pmod2.        \tag{3.3}
\]

This is simultaneously a Ferrers determinant evaluation and a one-family
LGV evaluation: modulo two, the only weight-zero nonintersecting path
family is the collection of (D) diagonal boundary paths. Every path
which rises to a strictly higher layer pays at least one factor of two.

## 4. Stirling form in ordinary jets

The same packet can be seen before taking the Schur quotient. Since

\[
(g^{[r]})^{(n)}(0)=(-1)^{n+r}S(n,r),                    \tag{4.1}
\]

where (S(n,r)) is a Stirling number of the second kind, one has the
all-order formulas

\[
\begin{aligned}
f^{(n)}(0)&=\sum_{r=1}^n2^{r-1}(-1)^{n+r}S(n,r),\\
({f^2\over2})^{(n)}(0)
 &=\sum_{r=2}^n2^{r-2}(2^{r-1}-1)(-1)^{n+r}S(n,r).
                                                               \tag{4.2}
\end{aligned}
\]

Thus the formal boundary grading is compatible with an explicit
Stirling--Pascal transform. The transform is integral, but strictness on
the finite rectangular quotient is not automatic: the Schur solve uses a
window of ordinary jets rather than projection by (g)-layer.

## 5. Mixed tau form of every leading packet

For (0\le k\le D), let (K_{D,k}(f_x)) be the first (2D+k) jets of

\[
{V^j\over j!}\ (j<D),\qquad
f_x{V^j\over j!}\ (j<D),\qquad
{f_x^2\over2}{V^j\over j!}\ (j<k).                     \tag{5.1}
\]

Eliminating the first layer and then the leading (D\times D) first-layer
tail block gives the exact identity

\[
\boxed{\det K_{D,k}(f_2)=\det A_D\det T_D[k].}           \tag{5.2}
\]

Since (det A_D) is odd, the leading-minor assertion of Note 1875 is
equivalent to

\[
v_2(\det K_{D,k}(f_2))=k(D-1).                          \tag{5.3}
\]

There is a mixed version (\tau_{D,D,k}) of Note 1874's three-node tau
polynomial. Its three collision divisors have exponents (D,k,k): the
first two blocks have (D) matched columns, while either comparison with
the last block has (k). The Newton transform at nodes (0,x,2x) cancels
these factors exactly and gives

\[
\det K_{D,k}(f_x)=\tau_{D,D,k}(0,x,2x).                 \tag{5.4}
\]

At (x=0), the confluent exponential basis has multiplicities
((D,D,k)). The same three-node calculation as Note 1863 gives

\[
v_2(\tau_{D,D,k}(0,0,0))=k(D-1).                        \tag{5.5}
\]

Here the coincident-node value means the regular Newton/confluent
specialization, not the unreduced alternant before its collision factors
are removed. Thus PL1 is equivalently the assertion that the normalized
mixed tau packet remains a two-adic unit from (x=0) to (x=2).

This formulation exactly matches the formal boundary unit (1.6): the
constant confluent packet is its Ferrers diagonal term, while positive
excess packets are the possible sources of cancellation. Equation (5.5)
solves the constant packet; it does not prove that their sum at (x=2)
is still odd.

## 6. Exact remaining lemma

Let (Z_D=T_DC_D^{-1}) be Note 1875's staircase-normalized actual tail.
The missing bridge is:

> **Strict boundary lemma.** The jet-window Schur quotient defining
> (Z_D) is strict for the (g)-layer valuation filtration, and its
> associated-graded map is the formal boundary map (H_D).

If this lemma holds, (3.3) proves the leading-unit noncancellation in the
Desnanot--Jacobi induction. With the bordered lower bounds of Note 1875 it
would establish the integral LDU and hence (q_D\le2D-2).

The lemma is not proved here. In particular, the fact that the full formal
coordinate change is integral does not alone imply strictness after the
rectangular jet projection; this is exactly the boundary-leakage issue.

## 7. Reproducibility

Run `python tools/check-note1878-formal-ferrers-boundary.py`. The checker
verifies the coefficient identities, Stirling jet formulas, exact
valuations, and the symbolic unit-triangular Ferrers packet. These checks
audit the proved formal theorem, not the unproved strict boundary lemma.
