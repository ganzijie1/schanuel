# The two Katz matrices and the holomorphic Frobenius index trap

## Status

`CORRECTION / FINITE ALGORITHM / OPEN IMPLEMENTATION`.  There are two
natural Katz matrices at `Q=7,p=59`, and they must not be identified before
depletion.  The standard first-variable weight matrix has a Frobenius error
multiplied by `59^(w-1)` and can be computed to the precision of Note 524 on
one fibre.  The holomorphic matrix which directly contains the project
polynomials `P_w` has Sprang indices `(k,r)=(0,w-1)` and its Frobenius error
has coefficient one.  It requires the canonical 59-isogenous fibre.

The finite Fourier identity relates the two *undepleted* families.  No cited
theorem says that it converts their two depletion operators by an integral
unit gauge.  Treating the first family as the second is precisely the index
trap.

## 1. The index audit

Sprang normalizes

\[
 \widetilde e_{k,r+1}(s,t)
 =\frac{(-1)^{k+r}r!}{A^k}e^*_{k,r+1}(s,t),\qquad
 \operatorname {wt}=k+r+1,                                  \tag{1.1}
\]

and Corollary 8.2 gives the moments

\[
 {}_D\mathcal E^{k,r+1}_{(a,b)}
 =\int_{\mathbf Z_{59}^2}x^k y^r\,d\mu^{\rm Eis}_{D,(a,b)}. \tag{1.2}
\]

The project normalization is

\[
 P_w(X(P))=\frac{\wp^{(w-2)}(P)}{(w-1)!}
 \quad\text{and hence}\quad
 P_w\ \text{is proportional to}\ \widetilde e_{0,w}(P,0). \tag{1.3}
\]

Therefore the direct holomorphic moment has

\[
 \boxed{(k,r)=(0,w-1)},\qquad
 H_w(a,b):={}_D\mathcal E^{0,w}_{(a,b)}.                     \tag{1.4}
\]

By contrast, the usual first-variable weight moment is

\[
 \boxed{(k,r)=(w-1,0)},\qquad
 S_w(a,b):={}_D\mathcal E^{w-1,1}_{(a,b)}.                  \tag{1.5}
\]

Katz's identity `phi_(k,r,f)=phi_(r,k,hat f)` relates (1.4) and
(1.5) through the full symplectic Fourier transform on `(Z/14Z)^2`, with
powers of 14 fixed by the convention.  This identity is the reason the two
families can look interchangeable over the complex numbers.  Their
depletion factors show that they are not interchangeable integrally without
an additional Frobenius--Fourier comparison.

## 2. The two regularizers are also different

Take an auxiliary `D` prime to `14*59`, for example `D=3`.  Sprang
Proposition 7.2 says

\[
 {}_D\mathcal E^{k,r+1}_{(a,b)}
 =2\,14^{-k}\left[D^{k-r+1}\Phi_{r,k,\delta_{(a,b)}}
 -\Phi_{r,k,\delta_{(Da,Db)}}\right].                       \tag{2.1}
\]

Thus

\[
 H_w=2\left[3^{2-w}\Phi_{w-1,0,\delta_{(a,b)}}
 -\Phi_{w-1,0,\delta_{(3a,3b)}}\right],                    \tag{2.2}
\]

whereas

\[
 S_w=2\,14^{-(w-1)}\left[3^w\Phi_{0,w-1,\delta_{(a,b)}}
 -\Phi_{0,w-1,\delta_{(3a,3b)}}\right].                    \tag{2.3}
\]

Both are honest bounded-measure values; neither may be replaced silently by
an unregularized point value.  On a multiplication-by-3 character mode the
holomorphic regularizer has eigenvalue `3^(2-w)-chi(3)`.  Since 3 has order
29 modulo 59, even its constant mode vanishes modulo 59 at
`(K_0,i,w)=(4,19,118)` and `(32,24,176)`.  The regularizer must be retained
as part of the matrix or as a cone; it is not a uniform unit.

## 3. The Frobenius factor settles which fibre is needed

Sprang Theorem 11.1 states

\[
 \int_{\mathbf Z_{59}^{\times}\times\mathbf Z_{59}}f(x,y)d\mu
 =\int f(x,y)d\mu
 -\operatorname {Frob}\int f(59x,y)d\mu.                   \tag{3.1}
\]

For the standard family `f=x^(w-1)`, this gives

\[
 S_w^{(59)}(E)=S_w(E)
 -59^{w-1}\operatorname {Frob}S_w(E').                     \tag{3.2}
\]

Since all packet weights satisfy `w>=4`, the second term is zero modulo
`59^3`; after one divided weight difference it is zero modulo `59^2`.
This observation is valid, but only for `S_w`.

For the holomorphic project family, `f=y^(w-1)` and `k=0`.  Restriction of
the first variable gives instead

\[
 \boxed{H_w^{(59)}(E)=H_w(E)-\operatorname {Frob}H_w(E')}.  \tag{3.3}
\]

There is no power of 59.  This is the same index behavior as the
holomorphic depletion `1-phi^*` in Bannai--Kings Lemma 5.7.  Consequently
the canonical quotient cannot be discarded at any of the precisions in
Note 524 when the desired columns are the `P_w` columns.

The tempting argument

```text
Fourier transform H_w to S_w
drop the p^(w-1) Frobenius term
Fourier transform back
```

is invalid.  Frobenius changes the level structure and acts semilinearly on
the Fourier kernel.  A legal version would require an integral commutative
diagram intertwining Fourier with Frobenius and with the two opposite
Poincare directions, including every power of 59 and 14.  Such a diagram
cannot be the naive commuting square, because (3.2) and (3.3) have different
Frobenius slopes.

## 4. The exact matrices required for the holomorphic packet

Put `w_i=K_0+6i`, `0<=i<48`.  After fixing the full finite Fourier and
packet projector `Pi`, the direct holomorphic matrices are

\[
 B_0(i,-)=\Pi\left(H_{w_i}(E)-\operatorname {Frob}H_{w_i}(E')\right)
 \pmod {59^3},                                               \tag{4.1}
\]

\[
 C_1(i,-)=\Pi\frac{
 H_{w_i+58}(E)-H_{w_i}(E)
 -\operatorname {Frob}\left(H_{w_i+58}(E')-H_{w_i}(E')\right)}{59}
 \pmod {59^2}.                                               \tag{4.2}
\]

Formula (4.2) also makes the required working precision explicit: all four
terms in its numerator must be known modulo `59^3`.  Integrality of the
divided difference must come from a declared bounded weight measure or an
equivalent Kummer congruence.  It must not be inferred from numerical
division after evaluation.

The fixed curve may be written

\[
 E:y^2=x^3-\frac7{12}x-\frac5{54}.
\]

Modulo 59 this is `y^2=x^3+24x+1`, with `#E(F_59)=64` and trace
`a_59=-4`; hence it is ordinary.  Let `C` be its canonical subgroup,
`phi:E->E'=E/C`, and transport the full level structure by

\[
 \alpha'_{14}=\phi\circ\alpha_{14}.                         \tag{4.3}
\]

On the dual Poincare factor one uses the dual isogeny.  The coefficient
Frobenius sends `zeta_14` to `zeta_14^59=zeta_14^3`.  These transports are
part of the value denoted by `Frob` in (4.1)--(4.2), not optional basis
changes.

## 5. A finite Poincare-theta algorithm

Work in a finite extension `O/Z_59` containing the full level structure,
the fourteenth roots of unity, and the chosen Igusa coordinates, to
precision `59^3`.

1. Construct an oriented symplectic basis
   `alpha_14:(Z/14Z)^2 -> E[14]`.  The existing `x`-coordinate sheets are
   insufficient because they omit signs, `y`-coordinates, and the Weil
   pairing orientation.
2. Compute the canonical factor of the formal `[59]` series, or the
   canonical factor of the 59-division polynomial, and construct `E'` and
   `phi` by Velu formulas.  Transport `alpha_14`, the formal
   trivialization, and the Poincare rigidification as in (4.3).
3. On both `E` and `E'`, construct Sprang's algebraic `D=3` Kronecker
   section, translate it by every required level-14 section, and trivialize
   it on the two formal groups to obtain `{}_3 vartheta_(a,b)`.
4. Theorem 8.1 identifies `H_w` with
   `partial_Ehat^(w-1) {}_3 vartheta_(a,b)` at the identity, with no
   derivative in the dual direction.  Compute these derivatives for
   `w=w_i,w_i+58`.  The maximum order is 343 for `K_0=4` and 371 for
   `K_0=32`, so this is a finite calculation modulo `59^3`.
5. Apply coefficient Frobenius and the torsion transports, form
   (4.1)--(4.2), and only then perform the full symplectic Fourier transform
   and the exact-order-14, sign-even, and declared two-sheet projectors.
   Fourier reduction to the 48 stored columns before this step is not
   justified.
6. Apply the ledger of Note 523: the finite powers of 14, the algebraic
   differential/Igusa period, and the noninvertible factorial elementary
   modification.  Do not count the analytic uniformization factorial a
   second time.
7. Feed the resulting matrices to
   `check-q7-p59-analytic-determinant-certificate.py`.

For implementation, the interfaces are:

| stage | exact input | output | precision/check |
|---|---|---|---|
| level | the displayed Weierstrass model and a chosen symplectic basis mod 14 | `alpha_14(a,b)=(x_(a,b),y_(a,b))` and Weil-pairing table | group law, exact orders, pairing orientation |
| ordinary lift | `E/O`, its formal parameter, and `[59]` | canonical kernel polynomial, `E'`, `phi`, `beta'` | modulo `59^3`; verify `phi^* omega_(E')` in the declared Igusa gauge |
| transport | `phi,alpha_14,beta,zeta_14` | `alpha'_14`, dual transport, coefficient Frobenius | verify group law and `zeta_14 -> zeta_14^3` |
| theta | each transported level point and `D=3` | translated formal theta series on both fibres | enough jet order for invariant derivatives through 371 |
| moments | theta jets and (2.2) | the four arrays `H_w(E),H_(w+58)(E),H_w(E'),H_(w+58)(E')` | all modulo `59^3`; retain the regularizer |
| depletion | the four arrays and semilinear Frobenius | numerator arrays in (4.1)--(4.2) | entrywise divisibility of the (4.2) numerator by 59 |
| packet | full level arrays, Weil-pairing Fourier matrix, sheet labels | projected `48 x 48` matrices | projector idempotence and all denominators 59-adic units |
| normalization | Note 523 ledger and Igusa differential comparison | integer representatives for `B_0 mod 59^3`, `C_1 mod 59^2` | reproduce every declared row factor independently |
| certificate | the two matrices and fixed 47-minor indices | `d_0,eta`, residual root, minor determinant | Note 524 checker passes without synthetic input |

The first implementation should serialize the intermediate four moment
arrays, not only the final matrices.  This makes the Frobenius subtraction,
Fourier convention, and normalization independently auditable.  A failure
of divisibility in the depletion row is a convention/provenance failure; it
must not be repaired by rounded division.

All stages are finite.  The hard step is not an infinite Frobenius orbit for
this one certificate: it is one canonical quotient together with exact
semilinear transport and the full level Fourier comparison.  An infinite
orbit reappears when one asks for the exact Iwasawa object rather than the
two finite coefficients.

## 6. What is still missing

No numerical implementation in the repository currently supplies:

1. an oriented full `Gamma(14)` basis on the 59-adic lift;
2. the canonical 59-isogeny and transported level/Igusa data modulo `59^3`;
3. translated algebraic Kronecker theta derivatives through order 371;
4. the full symplectic Fourier matrix followed by a proved identification
   of the three project sheets and the selected two-sheet projector; or
5. the exact period and factorial comparison from `H_w` to `P_w`.

These are the exact missing quantities.  Computing only the standard matrix
`S_w` on the original fibre would be useful as a consistency test and is
enough for a Katz--Mahler determinant of that Fourier-dual family.  It would
not yet be the Note 524 certificate for the project `P_w` packet.

There is one further logical condition.  The finite quotient in (4.2) is
not by itself the all-order Mahler provenance required by Note 524.  The
implementation must cite the bounded holomorphic pushforward (or prove the
corresponding Kummer congruences) with the same regularizer, depletion, and
projector.  Values at the two weights alone certify only the displayed
finite difference.

## References used

- Johannes Sprang, *Eisenstein--Kronecker series via the Poincare bundle*,
  Proposition 7.2, Theorem 8.1, Corollary 8.2, and Theorem 11.1,
  arXiv:1801.05677.
- Nicholas Katz, *The Eisenstein measure and p-adic interpolation* (1976),
  for the finite Fourier identity quoted in Sprang Proposition 7.2.
