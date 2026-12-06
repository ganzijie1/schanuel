# The Artinian residual is attacked by bounded local multiplicity

## Status

`EXACT LOCAL ALGEBRA / CORRECTED NONTRANSVERSE TARGET`.  This note removes
the special hypothesis `I_exp=m` from Note 531.  Let `(R,m,k)` be the
completed local ring of a circuit germ and assume only that

\[
 A=R/I_{\exp}
\]

is Artinian.  Write

\[
 \mu_0=\operatorname {length}_R A.                         \tag{0.1}
\]

The number `mu_0` is the isolated residual intersection multiplicity.  Every
horizontal Fitting, determinant, or resultant equation can only cut `A`
down, so every cross length is at most `mu_0`.  The simple-circuit bound one
is the special case `mu_0=1`.

Consequently the correct arithmetic contradiction is one of the following:

1. at one strictly compared level, prove a lower bound greater than the
   known number `mu_0`;
2. if `mu_0` is unknown but Artinianness is known, prove unbounded lower
   bounds for the actual cross quotients; or
3. for a genuine power family `I_exp^q`, beat its fixed Hilbert--Samuel
   polynomial.

Repeated theta factors, Hasse blocks, or determinant orders do not by
themselves do this.  Inside the fixed Artinian algebra their ideal chain
stabilizes and every length remains at most `mu_0`.

## 1. The universal Artinian ceiling

Let

\[
 R_N=R/m^{N+1},\qquad I_N=(I_{\exp}+m^{N+1})/m^{N+1}.      \tag{1.1}
\]

For an ideal `J subset R`, put

\[
 h_{I,J}(N)=\operatorname {length}_R
 R/(I_{\exp}+J+m^{N+1}).                                  \tag{1.2}
\]

The case `J=0` is the residual Hilbert function `h_I(N)`.

### Theorem 1.1 (finite residual ceiling)

Assume `I_exp` is `m`-primary.  Then for every ideal `J` and every `N`,

\[
 h_{I,J}(N)\le h_I(N)\le\mu_0.                            \tag{1.3}
\]

There is a least Loewy exponent `c` with `m^c subset I_exp`.  For every
`N>=c-1`,

\[
 h_I(N)=\mu_0,
 \qquad
 h_{I,J}(N)=\operatorname {length}R/(I_{\exp}+J).          \tag{1.4}
\]

### Proof

All maps in

\[
 R/(I_{\exp}+m^{N+1})\twoheadrightarrow
 R/(I_{\exp}+J+m^{N+1})                                  \tag{1.5}
\]

are surjective, which gives (1.3).  If `m^c subset I_exp`, the truncation
term `m^{N+1}` is redundant for `N>=c-1`, giving (1.4). `\square`

This gives an exact finite-level test.  If a strict arithmetic comparison
proves

\[
 \operatorname {length}R_N/(I_N+J_N)>h_I(N),              \tag{1.6}
\]

for the **same** ideal `I_N` and transported horizontal ideal `J_N`, it is a
contradiction.  Once `N>=c-1`, it is enough to beat `mu_0`.  A lower bound
two is decisive only when `mu_0=1`.

### Corollary 1.2 (boundedness characterizes the isolated case)

For a Noetherian local ring,

\[
 R/I_{\exp}\text{ is Artinian}
 \quad\Longleftrightarrow\quad
 \sup_N h_I(N)<\infty.                                    \tag{1.7}
\]

Thus, if only Artinianness and not `mu_0` is known, an unbounded sequence of
verified cross-length lower bounds contradicts isolation.  No uniform
numerical upper bound need first be computed.

The word "verified" is essential.  Arithmetic Smith length, determinant
valuation, or interpolation multiplicity must be identified with the length
of (1.2).  Numerical growth in a different coefficient ring does not invoke
Theorem 1.1.

## 2. Fitting ideals and multilevel theta products saturate

Let `H` be a finite horizontal module on the circuit germ and set

\[
 J=\operatorname {Fitt}_{0,R}(H).                          \tag{2.1}
\]

Then the correct Fitting intersection is

\[
 \iota_I(H)=\operatorname {length}R/(I_{\exp}+J)\le\mu_0. \tag{2.2}
\]

Fitting base change identifies this with

\[
 \operatorname {length}_k
 A/\operatorname {Fitt}_{0,A}(H\otimes_RA).               \tag{2.3}
\]

Higher Fitting ideals can certify the number of residual module generators,
as in Note 542, but they do not alter the ceiling (2.2).

Suppose theta levels give scalar equations `D_1,D_2,...` passing through the
residual point, and put

\[
 P_q=D_1D_2\cdots D_q.                                    \tag{2.4}
\]

Let `d_i` be their images in the maximal ideal `m_A` of `A`.  Since
`m_A^c=0`,

\[
 d_1\cdots d_q=0\quad(q>=c),                              \tag{2.5}
\]

and hence

\[
 \operatorname {length}A/(d_1\cdots d_q)=\mu_0
 \quad(q>=c).                                              \tag{2.6}
\]

The lengths may increase, but they saturate at the fixed residual
multiplicity.  For one element `d in m_A`,

\[
 \operatorname {length}A/(d^q)
 =\sum_{j=0}^{q-1}\operatorname {length}(d^j)/(d^{j+1})   \tag{2.7}
\]

until `d^q=0`, after which the value is `mu_0`.  This is the exact local
meaning of repeated determinant order.  It is not unbounded horizontal
rank.

The same conclusion holds for arbitrary, even incompatible, ideals `J_q`:

\[
 \operatorname {length}R/(I_{\exp}+J_q)\le\mu_0.          \tag{2.8}
\]

Compatibility is needed to construct a fixed formal object or arc, but not
to obtain the Artinian upper bound.  Therefore truly unbounded strict
cross-length lower bounds would contradict Artinianness even before an
inverse-limit argument.

## 3. Hilbert--Samuel growth is a different family

There are two Hilbert--Samuel functions which must not be confused.

First, the truncation function `h_I(N)` in (1.2) is eventually constant
because `R/I_exp` has dimension zero.  This is the quantity directly used
by the cross-Fitting route.

Second, the power function

\[
 q\longmapsto\operatorname {length}R/I_{\exp}^q           \tag{3.1}
\]

is eventually a polynomial of degree `d=dim R`:

\[
 \operatorname {length}R/I_{\exp}^q
 =\frac{e(I_{\exp},R)}{d!}q^d+O(q^{d-1}).                 \tag{3.2}
\]

If `I_exp` is generated by a system of parameters in the regular local ring
`R`, it is a complete intersection and

\[
 e(I_{\exp},R)=\operatorname {length}R/I_{\exp}=\mu_0.    \tag{3.3}
\]

For a general `m`-primary ideal, `e(I_exp,R)` and `mu_0` need not be equal.

Thus a theta construction genuinely identified with `R/I_exp^q` can be
attacked asymptotically: a lower bound with degree greater than `d`, or with
leading coefficient greater than `e(I_exp,R)/d!`, is contradictory.  But a
product of theta determinants in `A=R/I_exp` is governed by (2.6), not by
(3.2).  Calling the theta level `q` does not make it an `I_exp`-adic power.

## 4. Local intersection multiplicity and resultants

When `R` is regular and `I_exp=(f_1,...,f_d)` is an `m`-primary parameter
ideal, the functions form a regular sequence and

\[
 i_0(f_1,...,f_d)
 :=\operatorname {length}R/(f_1,...,f_d)=\mu_0.            \tag{4.1}
\]

This is the underived local intersection multiplicity.  In more general
proper intersections, Serre's intersection number is the alternating sum
of Tor lengths; it equals the ordinary quotient length under the relevant
complete-intersection/Tor-independence hypotheses.  An interpolation
determinant must specify which version it computes.

There is a useful exact resultant model.  Let `R=k[[x]][y]`, completed at
`(x,y)`, and let `f,g` be monic Weierstrass polynomials in `y` such that
`(f,g)` is `(x,y)`-primary.  Then

\[
 \operatorname {ord}_x\operatorname {Res}_y(f,g)
 =\operatorname {length}_k k[[x,y]]/(f,g).                 \tag{4.2}
\]

Indeed the resultant is the determinant of multiplication by `g` on the
finite free `k[[x]]`-module `k[[x]][y]/(f)`, and the valuation of that
determinant is the length of its cokernel.

Equation (4.2) is the legal bridge from a determinant to local intersection
multiplicity.  Divisibility of an unrelated arithmetic resultant gives no
lower bound for (4.1).  To contradict an Artinian residual, one must prove
that the normalized theta resultant is the norm or presentation determinant
of the **same** local intersection algebra and then force its order above
the known finite multiplicity.

In one variable the cap is especially transparent.  For

\[
 R=k[[s]],\quad I_{\exp}=(s^a),\quad J=(s^b),
\]

one has

\[
 \operatorname {length}R/(I_{\exp}+J)=\min(a,b)\le a.     \tag{4.3}
\]

Increasing the theta order `b` beyond `a` gives no further cross gain.

## 5. Jacobian, Tjurina, and Milnor targets

These invariants are finite colengths of different ideals.  They can replace
`mu_0` only after the comparison identifies their actual quotient.

### 5.1 Zero-dimensional complete intersections

Assume `R=k[[t_1,...,t_d]]` has characteristic zero and
`I_exp=(f_1,...,f_d)` is `m`-primary.  Put

\[
 \Delta_F=\det\left(\frac{\partial f_i}{\partial t_j}\right).
                                                               \tag{5.1}
\]

The Scheja--Storch Jacobian-socle theorem says that the image of `Delta_F`
generates the one-dimensional socle of the Artinian complete-intersection
algebra `A`.  Hence

\[
 \Delta_F\ne0\text{ in }A,
 \qquad
 \operatorname {length}R/(I_{\exp},\Delta_F)=\mu_0-1.     \tag{5.2}
\]

This produces two exact attack modes:

1. force `Delta_F=0` in `A`, contradicting the socle theorem; or
2. prove a strict lower bound at least `mu_0` for the Jacobian quotient in
   (5.2), contradicting its exact length `mu_0-1`.

For `d=1`, if `f=s^a u` with `u` a unit, then

\[
 \mu_0=a,
 \qquad
 \operatorname {length}k[[s]]/(f,f')=a-1.                 \tag{5.3}
\]

Thus Note 543's strategy of forcing the residual Jacobian to vanish remains
valid without transversality, but its endpoint is now the nonzero socle
class rather than a unit Jacobian minor.

For an overdetermined residual map with more than `d` functions, let
`Jac(F)` be its Jacobian matrix and let `K_d(Jac(F))` be the ideal of maximal
minors.  The finite algebra

\[
 R/(I_{\exp}+K_d(Jac(F)))                                  \tag{5.4}
\]

is a legitimate Jacobian/Fitting target, but formula (5.2) need not hold.
A regular subsequence or a complete-intersection comparison must first be
proved.

### 5.2 Hypersurface singularities

For a hypersurface germ `f in k[[t_1,...,t_d]]` with an isolated critical
point, define

\[
 \mu(f)=\operatorname {length}R/(\partial_1f,...,\partial_df),
 \qquad
 \tau(f)=\operatorname {length}R/(f,\partial_1f,...,\partial_df). \tag{5.5}
\]

These are the Milnor and Tjurina numbers, and `tau(f)<=mu(f)`.  An arithmetic
lower bound exceeding the relevant finite number, or an unbounded compatible
sequence of lower bounds for that exact algebra, is contradictory.

However `R/(f)` is not Artinian when `d>1`.  The numbers in (5.5) measure the
critical and deformation algebras, not the isolated-zero multiplicity
`length(R/I_exp)`.  They are useful only if theta/interpolation is compared
to the Jacobian ideals in (5.5), not merely to a determinant branch `f`.

## 6. Exact contradiction criteria for arithmetic input

Let `J_N` be the horizontal ideal obtained after all vertical saturation and
strict comparison to `R_N`.  The following are sufficient.

### Criterion A: known isolated multiplicity

For one `N`, prove

\[
 L_N\le\operatorname {length}R_N/(I_N+J_N)
 \quad\text{and}\quad L_N>h_I(N).                          \tag{6.1}
\]

For `N>=c-1`, the simpler inequality `L_N>mu_0` suffices.

### Criterion B: unknown finite multiplicity

Prove strict lower bounds `L_N` for the actual cross quotients with

\[
 L_N\longrightarrow\infty.                                \tag{6.2}
\]

The ideals `J_N` need not be compatible for the numerical contradiction,
because every quotient is bounded by the same `mu_0`.  Compatibility is
still required if the intended output is one coherent module, a formal arc,
or a common arithmetic object.

### Criterion C: Hilbert--Samuel power growth

Construct a strict identification with quotients involving `I_exp^q`, and
prove a lower bound exceeding the Hilbert polynomial (3.2).  Growth in
theta level, prime precision, Hasse order, or determinant degree is not
enough unless the comparison identifies that index with the power `q`.

### Criterion D: Jacobian or singularity algebra

Identify the transported determinant/minors with the quotient in (5.2),
(5.4), or (5.5), and beat its finite colength.  In the complete-intersection
case it is enough to force the Scheja--Storch socle generator to vanish.

All criteria require the lower bound and upper bound to concern the same
local algebra after base change.  This excludes the recurrent invalid step

```text
large p-adic determinant valuation
  => large complex residual intersection multiplicity.
```

A common finite-flat model, a norm/resultant identity such as (4.2), or a
presentation-compatible strict comparison can justify that arrow.  Fitting
base change alone cannot turn vertical valuation into horizontal colength.

## 7. Exact model computation

Take

\[
 R=k[[x,y]],\qquad I=(x^a,y^b),\qquad \mu_0=ab.           \tag{7.1}
\]

Its residual Hilbert function counts monomials

\[
 h_I(N)=\#\{(i,j):0\le i<a, 0\le j<b, i+j\le N\},      \tag{7.2}
\]

and stabilizes at `ab` for `N>=a+b-2`.  For a theta monomial
`D=x^r y^s`,

\[
 \operatorname {length}R/(I,D)
 =ab-\max(a-r,0)\max(b-s,0)\le ab.                        \tag{7.3}
\]

Powers of `D` eventually vanish in `A` and the length saturates at `ab`.
The Jacobian determinant is

\[
 abx^{a-1}y^{b-1},                                        \tag{7.4}
\]

the unique socle monomial up to a unit, and its quotient has length
`ab-1`.

The script `check-note546-artinian-multiplicity.py` verifies (7.2)--(7.4),
the saturation of determinant powers, and the resultant identity

\[
 \operatorname {ord}_x\operatorname {Res}_y(y^a-x^c,y^b)=bc
 =\operatorname {length}k[[x,y]]/(y^a-x^c,y^b)            \tag{7.5}
\]

for `b<=a`.  These examples exhibit all three relevant numbers: residual
length, Jacobian quotient length, and resultant intersection order.

## 8. Verdict

If `R/I_exp` is merely Artinian, the target is not residual rank two.  The
target is excess over a fixed finite isolated multiplicity.  A one-level
lower bound must exceed `mu_0`; if `mu_0` is unknown, unbounded strict
cross-length lower bounds suffice.  Multilevel determinant products inside
the residual algebra always saturate and cannot supply such growth formally.

Hilbert--Samuel powers, local resultants, Jacobian/Tjurina quotients, and
Milnor algebras are valid alternative targets only through exact comparison
identities.  For a zero-dimensional complete intersection, the sharpest
Jacobian endpoint is the nonzero Scheja--Storch socle class, whose quotient
has length `mu_0-1`.  The arithmetic work must beat one of these finite
invariants in the same local algebra; valuation growth in an auxiliary theta
ring is not yet a contradiction.
