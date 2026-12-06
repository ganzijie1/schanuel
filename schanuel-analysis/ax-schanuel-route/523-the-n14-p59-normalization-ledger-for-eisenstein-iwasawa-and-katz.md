# The `N=14`, `p=59` normalization ledger for Eisenstein--Iwasawa and Katz

## Status

`PRIMARY-SOURCE AUDIT / EXACT UNIT TEST / BARRIER`.  Write the modular weight as

\[
 w=K_0+58s+6i,\quad K_0\in\{4,32\},\quad 0\le i<48,            \tag{0.1}
\]

and put `r=w-2`.  This shift is essential: Kings's interpolation factor is
`N^r`, not `N^w`, while Bannai--Kings Equation (18) contains
`2/(N^(r+1) r!)`.  For `N=14` their powers of `N` cancel to the fixed unit
`2/N=1/7`; the divided-power factorial does not cancel.

Three nonunit operations remain before the fixed-fibre recurrence matrix can
be recovered: the factorial lattice change, the Katz/Kings auxiliary
regularization, and Frobenius depletion `1-phi^*`.  The last is not a scalar
Euler factor: at `lambda=-1/2`, Frobenius evaluation leaves the fixed elliptic
fibre.  A valid construction must enlarge to a Frobenius-orbit complex or
retain the Frobenius mapping cone.

## 1. Notation alignment

Bannai--Kings write

\[
 \operatorname{Eis}^{r+2}(\varphi)
 \in H^1(\operatorname{Sym}^r\mathscr H(1)),                  \tag{1.1}
\]

so their superscript is the holomorphic weight `w=r+2`.  Kings writes

\[
 {}_\alpha\operatorname{Eis}^{r}_{\mathbf Q_p}(t)
 \in H^1(\operatorname{Sym}^r\mathscr H_{\mathbf Q_p}(1)).    \tag{1.2}
\]

For `[7]P=T`, with nonzero `T in E[2]` and `P != T`, the point `P` has exact
order `N=14`.  Hence

\[
 N=14,\qquad r=K_0-2+58s+6i.                                 \tag{1.3}
\]

The auxiliary data are not automatically identical.  Kings uses
`alpha in Z_59[E[c]]^0`; Bannai--Kings uses a torsion function `varphi`, and
Katz's bounded two-variable measure uses a regularizing pair `(a,b)`.  A
comparison must declare

\[
 (\alpha,t)\longleftrightarrow(\varphi;a,b).                  \tag{1.4}
\]

## 2. Kings's moment factor is a `Lambda`-unit

Kings Theorem 6.3.3 states

\[
 \operatorname{mom}^{r}({}_\alpha\operatorname{EI}(t)_{N})
 =N^r{}_\alpha\operatorname{Eis}^{r}_{\mathbf Q_p}(t).        \tag{2.1}
\]

For `N=14`,

\[
 14^r=14^{K_0-2+6i}(14^{58})^s,qquad
 14^{58}\in1+59\mathbf Z_{59}.                               \tag{2.2}
\]

Thus (2.2) is a unit of `Lambda=O[[1+59 Z_59]]`; it is an invertible analytic
row operation and cannot create a `59`-primary Smith block.  The class still
depends on the declared `N` (Kings Remark 5.4.2), so all columns must use the
same `N=14` convention.  Finite Fourier, sign, and sheet changes have orders
dividing `2`, `7`, and `48`, hence are also units at `59`.

## 3. Bannai--Kings Equation (18) leaves a factorial

Bannai--Kings Proposition 3.8, Equation (18), gives

\[
 \operatorname{Eis}^{r+2}_{\mathrm{dR}}(\varphi)
 =\frac{2}{N^{r+1}r!}E_{r+2,0,\varphi}
   \frac{dq}{q}\wedge dz_1\wedge\cdots\wedge dz_r.            \tag{3.1}
\]

After aligning the rational motivic conventions of (2.1) and (3.1),

\[
 N^r\frac{2}{N^{r+1}r!}=\frac{2}{Nr!}=\frac{1}{7r!}.          \tag{3.2}
\]

The fixed `1/7` is a unit.  The factor `1/r!` is not integral once `r>=59`.
This is where the integral divided-power target `Gamma_r(H)` and the rational
target `Sym^r(H_Qp)` must not be conflated.

At `s=0`, Legendre's formula gives

\[
 \sum_{i=0}^{47}v_{59}((2+6i)!)=93\quad(K_0=4),               \tag{3.3}
\]

\[
 \sum_{i=0}^{47}v_{59}((30+6i)!)=115\quad(K_0=32).            \tag{3.4}
\]

These are forced normalization volumes, not primitive defects.  As `s`
varies, `v_59(r!)` jumps and eventually gains `floor(r/59^2)` terms.  No
invertible diagonal matrix over `Lambda` specializes to these factorials.
The divided-power-to-symmetric-power passage is a genuine noninvertible
elementary modification.

The independent checker
`check-q7-p59-katz-normalization-ledger.py` verifies (3.3)--(3.4), the
corresponding totals after the first weight shift by `58`, and the unit
status of all finite packet denominators.  It deliberately does not treat
`1-phi^*` as a scalar unit.

## 4. The project recurrence has a second factorial modification

The project normalization is

\[
 P_w(X(t))=\frac{\wp^{(w-2)}(t)}{(w-1)!}.                     \tag{4.1}
\]

For the unnormalized recurrence polynomials of Note 483,

\[
 R_{w/2-1}(X(t))=(w-1)!P_w(X(t)).                             \tag{4.2}
\]

Each recurrence step contributes the next pair of consecutive integers, so
their product is exactly `(w-1)!`.  At `s=0`,

\[
 \sum_i v_{59}((K_0+6i-1)!)=
 \begin{cases}94,&K_0=4,\\116,&K_0=32.\end{cases}             \tag{4.3}
\]

The difference from (3.3)--(3.4) is the row factor `w-1`: it is divisible by
`59` at `i=29` for `K_0=4` (`w-1=177`) and at `i=44` for `K_0=32`
(`w-1=295`).  Hence the raw recurrence and divided Eisenstein lattices cannot
be related by an invertible analytic gauge; the factorial cokernel must be
retained.

The complex definition of `E_{w,0,varphi}` itself contains
`N^w(w-1)!/[2(2 pi i)^w]`, but its algebraic q-expansion has no factorial
denominator.  These uniformization constants must not be counted again on
top of (3.1).  Comparing it with (4.1) still requires the explicit finite
torsion Fourier transform and the period conversion from `dz` to the
algebraic Weierstrass differential.  The finite `N`-denominators are units;
the period is treated in Section 7.

## 5. The bounded Katz measure is regularized

Bannai--Kings Proposition 5.2 fixes the first index and constructs a measure
in the second moment variable.  It does not interpolate the holomorphic
weight in (0.1).  The weight-varying object is Katz's two-variable measure in
Bannai--Kings Remark 5.3:

\[
 \int x^m y^n\,d\mu_N^{(a,b)}
 =2\Phi_{m,n,f}-2[a,b]\Phi_{m,n,f}.                            \tag{5.1}
\]

Its moments are regularized by

\[
 \mathcal R_{a,b}=1-[a,b].                                    \tag{5.2}
\]

This plays the structural role of Kings's degree-zero auxiliary divisor,
but the papers do not identify a selected project column with an
unregularized scalar measure.  On an isotypic packet mode, (5.2) has the
form

\[
 1-a^w\chi(b)                                                  \tag{5.3}
\]

up to the action convention.  It is a `Lambda`-unit exactly when its
reduction modulo `59` is nonzero.  If `a^w chi(b)=1 mod 59`, it gives a
noninvertible modification; if equality is identical, it has a kernel.

Thus one must either choose `(a,b)` and prove (5.2) is a unit on every
selected mode, or retain `Cone(1-[a,b])` in the Fitting comparison.  Without
a declared `alpha` and `(a,b)`, no sharper unit claim is justified.

## 6. Frobenius depletion is not a scalar Euler unit

Bannai--Kings Lemma 5.7 states

\[
 E^{(p)}_{r+2,0,\varphi}
 =(1-\phi_{\widetilde{\mathcal M}}^*)E_{r+2,0,\varphi},        \tag{6.1}
\]

where `phi_M=Frob tensor sigma`.  On q-expansions `Frob` sends `q` to
`q^59`; on the ordinary moduli problem it sends `(E,eta,beta)` to its
canonical-subgroup quotient `(E',eta',beta')`.  Equation (6.1) is therefore
an operator on the moduli space, not a scalar at one elliptic curve.

For the project curve at `lambda=-1/2`,

\[
 j(E)=21952/9.                                                 \tag{6.2}
\]

This is not an algebraic integer, so `E` is not CM.  If the canonical
degree-`59` quotient `E'` were isomorphic to `E` in characteristic zero, the
quotient isogeny would be a degree-`59` endomorphism.  But `End(E)=Z`, whose
nonzero endomorphism degrees are squares.  Hence

\[
 E'\not\cong E.                                                \tag{6.3}
\]

Evaluation of (6.1) at `lambda=-1/2` therefore uses two different fibres.
The 48 columns on the original fibre are not closed under `phi_M^*`.
Neither the fixed Hasse value `H^3=(-4)^3` nor a unit-root eigenvalue makes
(6.1) a scalar operation on the current packet.

One must enlarge to the Frobenius orbit `E,E',E'',...`, or retain the
two-term mapping cone of `1-phi^*` before fixed-fibre evaluation.  Dropping
the second fibre is a noninvertible specialization that may change Fitting
ideals.

Note 529 checks a tempting finite-precision shortcut and rules it out.
Although Sprang's Poincare-theta depletion multiplies an `x^k y^r` moment
by `59^k`, the holomorphic row `P_w` corresponds to the classical index
`e_(0,w)`, hence to `k=0,r=w-1`.  Its Frobenius correction has no positive
power of 59 and remains present in the inputs `B_0 mod 59^3` and
`C_1 mod 59^2` required by Note 524.

For the other moments in Proposition 5.2, the operator is `1-59^n Frob`
when `n>0`; on a bounded module it is congruent to the identity and is
invertible by a Neumann series.  Lemma 5.7 is the holomorphic `n=0` case,
where this argument fails.

## 7. Unit-root period and basis factors

On the Igusa tower Bannai--Kings use `(omega_tilde,u_tilde)` with

\[
 \Phi(\widetilde\omega)=59\widetilde\omega,
 \quad \Phi(\widetilde u)=\widetilde u,                       \tag{7.1}
\]

\[
 \nabla(\widetilde\omega)=\widetilde u\otimes\xi,
 \quad \nabla(\widetilde u)=0.                               \tag{7.2}
\]

For an integral Weierstrass differential write

\[
 \widetilde\omega=\Omega_{59}\omega_{\rm alg}.                \tag{7.3}
\]

With an integral Igusa trivialization both generate the invariant
differential line, so `Omega_59` is expected to be a unit.  If it lies in
`Z_59^x`, then

\[
 \Omega_{59}^{w}=\Omega_{59}^{K_0+6i}(\Omega_{59}^{58})^s      \tag{7.4}
\]

is a `Lambda`-unit.  Over an unramified extension one may need to refine the
finite Teichmuller character; this is a finite etale extension, not a
`59`-power modification.

The theorem constructs the unit-root splitting in the rational ordinary
isocrystal.  Using (7.3) as an integral gauge still requires an explicit
fixed-point period calculation.  A negative valuation would be a nonunit
modification.  Thus the period is a conditional unit, not a unit certified
by Theorem 5.11 alone.

## 8. The two theta operators must not be identified

Bannai--Kings's `N theta` satisfies

\[
 q_\infty(N\theta F)=q\frac{d}{dq}q_\infty(F)                 \tag{8.1}
\]

and is dual to the Kodaira--Spencer form.  It is an integral derivation on
Katz's ring.  Solving the Gauss--Manin recursion gives

\[
 \widetilde\alpha^{r+2}_{\rm Eis}(\varphi)
 =\sum_{n=0}^{r}\frac{(-1)^n}{(r-n)!}
 E^{(p)}_{r+1-n,-1-n,\varphi}
 \widetilde\omega^{\vee n}\widetilde u^{\vee r-n}.           \tag{8.2}
\]

The denominators in (8.2) are divided-power denominators and are not all
`59`-units over the 48 rows.

The operator producing `wp^(w-2)(t)` differentiates in the elliptic-point
coordinate, not the modular-base direction (8.1).  Bridging them requires
the torsion Fourier transform, Gauss--Manin connection, Kodaira--Spencer
map, and period (7.3).  The cited theorems do not identify these operators
on the fixed packet.

## 9. Complete unit ledger

| factor or operation | source | status at `p=59,N=14` |
|---|---|---|
| `14^r` | Kings Thm. 6.3.3 | analytic `Lambda`-unit |
| `2/14^(r+1)` | BK Eq. (18) | analytic `Lambda`-unit |
| combined `1/7` | (2.1)+(3.1) | fixed unit |
| sign, sheet, finite Fourier denominators | packet change | units |
| `r!` | divided power to `Sym^r` | noninvertible factorial modification |
| `(w-1)!` | `P_w` to raw `R` | noninvertible factorial modification |
| `1-[a,b]` | BK Rem. 5.3 | requires 48-mode unit test; otherwise retain cone |
| `1-59^n Frob`, `n>0` | BK Prop. 5.2 | unit on bounded modules |
| `1-phi_M^*`, `n=0` | BK Lemma 5.7 | non-scalar; not closed at fixed `lambda` |
| `Omega_59^w` | differential change | conditional unit after period check |
| Katz `N theta` | BK Eq. (24) | integral, but not elliptic-point derivative |
| `1/(r-n)!` | BK Thm. 5.11 | nonunit components; use divided powers |

## 10. Correct next complex

The smallest source-compatible object is the total complex

\[
 C_{\rm Katz}^{(a,b)}
 \xrightarrow{\ 1-\phi^*\ }
 \phi^*C_{\rm Katz}^{(a,b)},                                  \tag{10.1}
\]

together with the regularization cone of `1-[a,b]` and the factorial
elementary modification from divided powers to the `P_w` or `R_m` lattice.
Only after computing all three Fitting contributions may one specialize to
`lambda=-1/2` and compare with the observed `(0^47,1)` block.

The next calculation must provide an explicit `alpha` and `(a,b)`, Katz
matrices on `E` and its canonical `59`-isogenous quotient, the integral
unit-root period and torsion Fourier matrix, and separate Smith factors for
the factorial, regularization, and Frobenius cones.

## 11. Primary-source locations

- Guido Kings, *On p-adic interpolation of motivic Eisenstein classes*,
  Definition 5.4.1, Remark 5.4.2, Proposition 6.3.2, Theorem 6.3.3.
- Kenichi Bannai and Guido Kings, *p-adic elliptic polylogarithm, p-adic
  Eisenstein series and Katz measure*, Proposition 3.8 Equation (18),
  Equation (24), Proposition 5.2 Equation (25), Remark 5.3, Lemma 5.7,
  Theorem 5.11 Equation (27).

The formulas are reparametrized only by `w=r+2`; no unmentioned Euler or
period factor is absorbed into the unit claims.
