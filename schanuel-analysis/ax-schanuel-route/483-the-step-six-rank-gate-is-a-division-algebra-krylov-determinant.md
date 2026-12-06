# The step-six rank gate is a division-algebra Krylov determinant

## Status

`THEOREM` for the polynomial recurrence and the division-algebra rank
criterion.  `EXACT FINITE CERTIFICATES` at prime levels `Q=3,5`, and for
one two-sheet block at `Q=7`.
`TARGET` for uniform nonvanishing as `Q` grows.

## 1. The target curve and derivative polynomials

At `lambda=-1/2`, translating the Legendre coordinate by
`x_L=X+1/6` gives

\[
 y^2=X^3-\frac7{12}X-\frac5{54}.                                  \tag{1.1}
\]

With `X=wp(z)` and `wp'(z)=2y`, its invariants are

\[
 g_2=\frac73,\qquad g_3=\frac{10}{27},\qquad
 j=\frac{21952}{9}.                                                 \tag{1.2}
\]

For even `k>=4`, the completed Eisenstein--Kronecker coefficient is, up to
an explicit nonzero normalization,

\[
 E_k(w)=\frac{\wp^{(k-2)}(w)}{(k-1)!}=:P_k(X(w)).                  \tag{1.3}
\]

Starting with `P_2=X`, differentiation of the Weierstrass equation gives
the exact recurrence

\[
 P_{k+2}=\frac1{k(k+1)}\left[
 (4X^3-g_2X-g_3)P_k''+(6X^2-g_2/2)P_k'\right].                    \tag{1.4}
\]

Equivalently, remove the harmless factorial scalars and put

\[
 R_0=X,\qquad
 R_{m+1}=\mathcal L R_m,
\quad
 \mathcal L=(4X^3-g_2X-g_3)\partial_X^2
 +(6X^2-g_2/2)\partial_X.                                         \tag{1.5}
\]

Then weight `K+6i` corresponds to `R_{K/2-1+3i}`.  The step-six problem is
therefore a step-three differential Krylov problem in one polynomial
coordinate.

## 2. Parity sheets from division polynomials

The three rational two-torsion `X`-coordinates are

\[
 T\in\{-1/6,5/6,-2/3\}.                                           \tag{2.1}
\]

Write the multiplication formula as

\[
 X([Q]P)=\frac{\phi_Q(X(P))}{\psi_Q(X(P))^2}.                      \tag{2.2}
\]

For odd prime `Q`, division-polynomial identities give

\[
 \phi_Q(X)-T\psi_Q(X)^2
 =c_{Q,T}(X-T)F_{Q,T}(X)^2,                                       \tag{2.3}
\]

where

\[
 \deg F_{Q,T}=(Q^2-1)/2.                                         \tag{2.4}
\]

Its roots are the nontrivial `+-` orbits mapping to `T` under `[Q]`;
for prime `Q` they form one exact-order parity sheet.  For composite `Q`,
(2.3) also contains lower exact orders and a Moebius/exact-order quotient is
required before calling the sheet primitive.

Choose two of the three sheets and put

\[
 F=F_{Q,T_1}F_{Q,T_2},\qquad
 A_Q=\mathbf Q[X]/(F),\qquad n=Q^2-1.                              \tag{2.5}
\]

This has exactly the two-sheet dimension required at prime level.

## 3. Exact rank equivalences

Let

\[
 p_i=P_{K+6i}\bmod F\in A_Q,qquad 0\leq i<n,                     \tag{3.1}
\]

and let `C_(Q,K)` be their coefficient matrix in
`1,X,...,X^(n-1)`.  The following are equivalent:

1. the two-sheet evaluation determinant
   `det(E_(K+6i)(w_j))` is nonzero;
2. `p_0,...,p_(n-1)` form a `Q`-basis of `A_Q`;
3. `det C_(Q,K)` is nonzero;
4. the trace Gram matrix
   `G_ij=Tr_(A_Q/Q)(p_i p_j)` is nonsingular.

If `F` is monic, these satisfy

\[
 \det G=\operatorname{disc}(F)\det(C_{Q,K})^2;                    \tag{3.2}
\]

for a nonmonic normalization there is only the explicit corresponding power
of the leading coefficient.  This turns the elliptic Schur factor into a
finite rational subresultant/norm certificate.

One must not regard `L` in (1.5) as an endomorphism of `A_Q`: differentiation
does not preserve the ideal `(F)`.  Each iterate must be formed in `Q[X]`
and only then reduced modulo `F`.  Hence ordinary cyclic-vector theorems for
a fixed linear operator do not prove uniform rank.

## 4. Exact level-three certificate

At `Q=3`, integer primitive normalizations of the three sheet quartics are

\[
\begin{aligned}
F_0={}&1296X^4+864X^3+4104X^2+24X-1079,\\
F_1={}&1296X^4-4320X^3-6264X^2-3000X-23,\\
F_2={}&1296X^4+3456X^3-2376X^2+1536X+661.
\end{aligned}                                                       \tag{4.1}
\]

For each of the three pairs, `n=8`.  Exact rational arithmetic gives

\[
 \det C_{3,6}\neq0,
 \qquad
 \det C_{3,18}\neq0                                               \tag{4.2}
\]

for all three pairs.  This upgrades the numerical evidence of Note 480 to
an exact certificate at level three.

## 5. Exact level-five modular certificates

At `Q=5`, every sheet polynomial has degree twelve and a pair has dimension
twenty-four.  Reducing exact rational coefficient matrices modulo `101`
gives

\[
\begin{array}{c|cc}
\text{sheet pair}&K=6&K=48\\ \hline
(F_0,F_1)&27&17\\
(F_0,F_2)&86&21\\
(F_1,F_2)&89&3
\end{array}                                                         \tag{5.1}
\]

All entries are nonzero modulo `101`; therefore all six characteristic-zero
determinants are nonzero.  The unnormalized `R_m` determinants vanish modulo
`103` and `109` in these tests, while they are nonzero modulo `107` and
`113`.  This vanishing is **not** a Smith certificate: the checker uses
`R_m=wp^(2m)`, which differs from the divided coefficient `P_k` by a
weight-dependent factorial scalar, and the largest tested weight is `144`.
Primes below that weight can therefore divide row scalars before saturation.
Only the nonzero modular residues are used in this note as characteristic-
zero rank certificates.  Note 486 subsequently computes the correct first
Hasse/Bockstein comparison at `103,109`: their raw content is exactly the
expected Kummer volume and has zero additional residual loss.

The common zeros at `103` and `109` are not caused by supersingular
reduction.  Direct point counts give

\[
 a_{103}=12,\qquad a_{109}=-14.                                  \tag{5.2}
\]

They are also not sheet-specific: both starting weights and all three sheet
pairs vanish simultaneously.  There is a visible global recurrence
mechanism.  If `c_m` is the leading coefficient of `R_m`, then

\[
 c_m=(2m+1)!,\qquad
 \operatorname{lc}(\mathcal L X^d)=2d(2d+1).                     \tag{5.3}
\]

For `p=103,109`, both `p=1 mod 6`; hence the critical degree
`d=(p-1)/2` is `0 mod 3`, exactly the degree class met by the step-three
subsequence.  This identifies a global row-recurrence vulnerability rather
than a special packet.  By itself it is only a diagnostic; the saturated
interpretation is the Hasse/Bockstein calculation in Note 486.

## 6. A clean level-seven certificate

For `Q=7`, every sheet packet has degree twenty-four and a pair has dimension
forty-eight.  For sheets `(F_0,F_1)` and `K=6`, the largest weight is

\[
 6+6(48-1)=288.
\]

Forming the packet square factors and the complete coefficient matrix over
`GF(293)` gives

\[
 \det C_{7,6}\equiv108\pmod {293}.                               \tag{6.1}
\]

Thus the characteristic-zero determinant is nonzero.  Since `293>288`,
every factorial row scalar relating `R_m` to `P_k` is a unit, so this
certificate is free of the row-normalization contamination at `103,109`.
It covers one sheet pair and one starting weight, not all level-seven blocks.

## 7. What remains

At the fixed algebraic test point `lambda=-1/2`, the exact uniform target is

\[
 \det C_{Q,K}\neq0                                                 \tag{7.1}
\]

for an unbounded admissible sequence of prime `Q`, at the weight range used
by the Ax ledger.  Note 485 proves that the corresponding modular section is
not identically zero for every prime `Q>3`, and hence is nonzero at the
transcendental selected cofactor coordinate.  That theorem does not exclude
the algebraic point `lambda=-1/2` from the section's horizontal zero divisor.
A fixed-target division-polynomial argument is still required for (7.1).

Even (7.1) would settle only spectral rank.  The bad-prime content must be
computed on the divided/Hasse-normalized saturated primitive lattice, not on
the unnormalized derivative polynomials, and the resulting block is still
externally tensorial to the selected logarithmic residual.
