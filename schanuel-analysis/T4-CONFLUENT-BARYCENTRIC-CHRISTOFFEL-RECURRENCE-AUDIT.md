# T4 confluent barycentric--Christoffel recurrence audit

Date: 2026-11-27

## 0. Verdict

The Hermite--Vandermonde quotient now has an explicit rational kernel basis
and an exact fraction-free recurrence in the origin order `T`.  After the
actual column-HNF normalization, the recurrence remains an identity between
integer matrices.  This identifies exactly where the principal return
factor would have to cancel in the adjacent-exterior ratio.

It does not yet prove that cancellation.  In particular, positivity of the
rank-one Christoffel update does not imply the required divisibility after
the two different HNF congruences.

```text
CONFLUENT BARYCENTRIC KERNEL BASIS:                 PROVED
FRACTION-FREE CHRISTOFFEL RECURRENCE:               PROVED
HNF-NORMALIZED INTEGER RICCATI RECURRENCE:           PROVED
TOP-FACTOR ADJACENT-EXTERIOR CANCELLATION:           OPEN_EXPLICIT_DIVISIBILITY
NAIVE TOTAL-POSITIVITY ROUTE:                        FALSE
TWO-NODE CONFLUENT CHRISTOFFEL RATIO:               NOT_PROVED
SCHANUEL_PROVED:                                    FALSE
```

## 1. An explicit basis of the origin kernel

Put

```text
q=A+1,  D=q(B+1),  Q(x)=product_(j=0)^B (x-j)^q.
```

For `0<=s<D-T`, expand

```text
x^s/Q(x)=sum_(j=0)^B sum_(i=0)^A k_s(i,j)/(x-j)^(i+1),

k_s(i,j)=1/[i!(A-i)!]
           (d/dx)^(A-i) [x^s/product_(l!=j)(x-l)^q]_(x=j).       (1.1)
```

The residue sum

```text
R_s(z)=sum_(i,j) k_s(i,j) z^i exp(jz)
      =(2 pi i)^(-1) integral x^s exp(zx)/Q(x) dx                (1.2)
```

has its first nonzero Taylor term in degree `D-1-s`.  Hence every row
`k_s` kills the first `T` origin jets.

There is a stronger exact pairing.  Let `v_r` be the row whose `(i,j)`
entry is `(r)_i j^(r-i)`, and let `h_m` be the complete homogeneous
function of the multiset containing every node `0,...,B` with multiplicity
`q`, with `h_m=0` for `m<0`.  Expansion at infinity gives

```text
<k_s,v_r>=h_(r+s-D+1).                              (1.3)
```

Thus the pairing of `k_0,...,k_(D-T-1)` with
`v_T,...,v_(D-1)` is anti-triangular with anti-diagonal one.  Its
determinant is

```text
(-1)^((D-T)(D-T-1)/2).                              (1.4)
```

The rows in (1.1) are therefore a basis, not merely kernel witnesses.  In
particular the orthogonal projector can be reconstructed from this explicit
residue basis, and (1.3) identifies it with the terminal block of the
inverse full confluent Vandermonde matrix.

## 2. Fraction-free Christoffel update

Let `O_T` have rows `v_0,...,v_(T-1)` and put

```text
delta_T=det(O_T O_T^t),
P_T=I-O_T^t(O_T O_T^t)^(-1)O_T,
Ptilde_T=delta_T P_T.
```

All entries of `Ptilde_T` are integers.  Define

```text
r_T=P_T v_T^t,
R_T=delta_T r_T.
```

The Schur determinant identity and the rank-one projection update give

```text
delta_(T+1)=delta_T <v_T,r_T>,                       (2.1)
P_(T+1)=P_T-r_T r_T^t/<v_T,r_T>,                    (2.2)
delta_T Ptilde_(T+1)
 =delta_(T+1)Ptilde_T-R_T R_T^t.                    (2.3)
```

Equation (2.3) is a Bareiss form of Christoffel--Darboux: it contains no
division and every matrix displayed there is integral.

For the specialization matrix `E_c`, set

```text
Ctilde_(c,T)=E_c Ptilde_T E_c^t,
z_(c,T)=E_c R_T.
```

Then the return residual has the equally explicit recurrence

```text
delta_T Ctilde_(c,T+1)
 =delta_(T+1) Ctilde_(c,T)-z_(c,T)z_(c,T)^t.         (2.4)
```

This is the requested high-order finite-difference/Christoffel recurrence.

## 3. Exact interaction with the actual HNF

Let `L_(c,T)=E_c(ker_Z O_T)` and let `H_(c,T)` be its actual lower
column-HNF basis.  Since `ker_Z O_(T+1)` is contained in `ker_Z O_T`,

```text
J_(c,T)=H_(c,T)^(-1)H_(c,T+1)                       (3.1)
```

is an integer matrix.  No stable-range formula is silently used here:
below `B>=T`, `det J_(c,T)` is the exact ratio of the two return indices
and need not be replaced by `c-1`.

Clear the HNF denominators as well by defining the integral matrix

```text
X_(c,T)=adj(H_(c,T)) Ctilde_(c,T) adj(H_(c,T))^t,
w_(c,T)=adj(H_(c,T)) z_(c,T).                       (3.2)
```

Using `adj(HJ)=adj(J)adj(H)`, (2.4) becomes

```text
delta_T X_(c,T+1)
 =adj(J_(c,T))
    [delta_(T+1)X_(c,T)-w_(c,T)w_(c,T)^t]
   adj(J_(c,T))^t.                                  (3.3)
```

Every object in (3.3) is integral, and the normalized analytic Gram is

```text
F_(c,T)=X_(c,T)/[delta_T det(H_(c,T))^2].            (3.4)
```

Thus (3.3) retains the exact HNF convention; replacing `H` by a Smith
diagonal or ignoring its unimodular factors would change the two-level
angle and is not justified.

There is also an exact scalar recurrence for the adjacent-exterior ratio.
Write

```text
F=H_T^(-1) C_T H_T^(-t),
s=H_T^(-1)E_c r_T,  rho=<v_T,r_T>,  J=J_(c,T).
```

Before the new HNF congruence the update is `Fhat=F-ss^t/rho`, and
`F_(T+1)=J^(-1)Fhat J^(-t)`.  Sherman--Morrison therefore gives

```text
1/ChristoffelRatio(F_(T+1))
 =trace(JJ^t F^(-1))
  +s^t F^(-1)JJ^t F^(-1)s
    /(rho-s^tF^(-1)s).                              (3.5)
```

This is a genuine Christoffel--Darboux recurrence for the adjacent exterior
ratio, with the actual HNF normalization visible.  Its second term is
nonnegative, so positivity alone gives an upper bound on the ratio, whereas
the required result is a lower bound.  Controlling both terms in (3.5)
still requires quantitative cancellation between the return transition and
the deleted Christoffel direction.  For two levels the two matrices `J`
are different, so the scalar recurrences cannot simply be added.

## 4. The remaining adjacent-exterior divisibility

Include the power weight by writing

```text
b_c=c^(B-1) det(H_(c,T)).
```

For the levels `c=3,9`, the actual two-level Gram is

```text
G_2=N_T/[delta_T b_3^2 b_9^2],
N_T=b_9^2 X_(3,T)+b_3^2 X_(9,T),                    (4.1)
```

where `N_T` is a positive-definite integer matrix.  Consequently its exact
Christoffel ratio is

```text
det(G_2)/e_(q-1)(G_2)
 =det(N_T)/[
    delta_T b_3^2 b_9^2 e_(q-1)(N_T)].              (4.2)
```

This is the precise fraction-free remainder.  Proving the desired lower
bound is exactly proving

```text
log[delta_T b_3^2 b_9^2 e_(q-1)(N_T)/det(N_T)]=o(T) (4.3)
```

at the active scales (equivalently `o(N^(27/20))`).  The principal return
factors occur explicitly in `b_3^2 b_9^2`; (3.3) says exactly how they can
enter `det N_T`, but it does not prove that they cancel against the
adjacent exterior energy.  Integrality only gives `det N_T>=1`, which is
far too weak, and total positivity before the two distinct HNF congruences
does not supply the missing divisibility.

So the recurrence has reduced the proposed termwise cancellation to the
single integer identity (4.3), but `TwoNodeConfluentChristoffelRatio`
remains open.

There is also no universal *literal* divisibility hiding in (4.2).  For

```text
(A,B,T)=(1,2,3)
```

the exact ratio is

```text
83*193*311 / [2^2*3^5*5*13*2081].                  (4.4)
```

Thus two powers of the return prime remain in the denominator after all
common-denominator clearing.  This rules out a proof claiming that the
complete top factor divides `det N_T` term by term for every finite shape.
It does not rule out (4.3): the residual valuation could still be `o(T)`
when `A,B,T` grow in the active proportions.

Nor does the cleared matrix inherit ordinary total positivity after HNF
normalization.  In the exact shape `(A,B,T)=(3,2,6)`, the entries

```text
N[0,2], N[0,3], N[2,2], N[2,3]
```

have signs `+,+,+,-`.  Their product is negative and is invariant under
arbitrary independent row and column sign switches.  Hence no such switch
can even make all one-by-one minors nonnegative.  Standard total-positive
or sign-regular Christoffel-kernel bounds therefore do not apply to the
actual HNF-normalized matrix without an additional transformation whose
condition number is itself controlled.

## 5. What telescopes, and what does not

For one level put

```text
epsilon_(c,t)
 =(rho_t-s_t^t F_(c,t)^(-1)s_t)/rho_t.              (5.1)
```

The determinant lemma applied before the HNF congruence gives

```text
det F_(c,t+1)/det F_(c,t)
 =epsilon_(c,t)/det(J_(c,t))^2.                     (5.2)
```

Both parts telescope exactly:

```text
product_(t=t0)^(T-1) det J_(c,t)
 =det H_(c,T)/det H_(c,t0),                         (5.3)

product_(t=t0)^(T-1) epsilon_(c,t)
 =det C_(c,T)/det C_(c,t0)
 =det F_(c,T)/det F_(c,t0)
    [det H_(c,T)/det H_(c,t0)]^2.                  (5.4)
```

In the stable range, every transition determinant is `|c-1|`, so the
second factor in (5.4) is exactly `|c-1|^(2(T-t0))`.  The principal return
factor has not disappeared: the telescope transfers it between the raw
Christoffel determinant and the HNF-normalized determinant.

This does not telescope the quantity actually needed.  Equation (3.5)
updates `trace(F^(-1))`, and both terms on its right are nonnegative.  Thus
there is no signed cancellation inside a single-level scalar recurrence.
For the two-level Gram, `J_(3,t)` and `J_(9,t)` are different congruences;
in general

```text
(F_3+F_9)_(t+1)
```

is not a common congruence of a rank-one update of `(F_3+F_9)_t`.
Consequently (5.2)--(5.4) do not furnish a telescope for
`trace((F_3+F_9)^(-1))`.  A proof still needs a genuinely mixed-level
matrix inequality controlling the relative HNF transitions.

### 5.1 Fixed-prime valuations are not the Archimedean estimate

Exact near-active samples give the following data for the fully reduced
two-level ratio.  `nbits` and `dbits` are the binary lengths of its
numerator and denominator.

```text
(A,B,T)       nbits   dbits   v_2(ratio)   v_3(ratio)
(4,2,5)          79      83       -3           -3
(9,3,12)        556     562        0           -8
(16,4,23)      2542    2553       -2          -12
```

The return-prime deficits in these certificates are much smaller than
`T`, but the reduced denominator height is not: its logarithm divided by
`T` is already greater than `11`, `32`, and `76`, respectively.  These are
finite exact certificates, not an asymptotic counterexample.  They do show
that proving only `v_2,v_3=-o(T)`, or bounding the reduced denominator by
the presently visible integer presentation, does not prove the real lower
bound.  Large numerator and denominator heights cancel Archimedeanly.

By the product formula, a usable valuation argument would have to control
the aggregate over all moving denominator primes together with this
Archimedean numerator cancellation.  The scalar HNF telescope controls
neither.  Thus the exact remaining interface can be sharpened to

```text
MixedLevelHNFTransitionChristoffel:
  trace((F_(3,T)+F_(9,T))^(-1))=exp(o(T)),           (5.5)
```

proved directly at matrix level, not inferred from separate scalar
determinant or fixed-prime telescopes.

### 5.2 The relative HNF transition has no top-factor volume drift

There is a useful uniform fact about one-step HNF changes.  Let `H,H'=HJ`
be lower column-HNF bases of nested full-rank lattices, put `q=A+1`, and
write

```text
H=D U,  H'=D'U',
```

where `D,D'` are positive diagonal and `U,U'` are unit lower triangular
with entries below the diagonal in `[0,1)`.  Since `J` is lower triangular
and integral,

```text
D^(-1)D'=diag(j_1,...,j_q),
j_i in Z_(>=1),  product_i j_i=|det J|=:m.
```

Therefore

```text
J=U^(-1)diag(j_i)U',
J^(-1)=U'^(-1)diag(j_i^(-1))U.                     (5.6)
```

The HNF path bound `||U^(-1)||_2,||U'^(-1)||_2<=2^(q-1)` and the crude
`||U||_2,||U'||_2<=q` give

```text
||J||_2 <= q 2^(q-1)m,
||J^(-1)||_2 <= q 2^(q-1).                         (5.7)
```

For period return, the exact index formula writes

```text
det H_(c,T)=|c-1|^T R_T,
R_T=Delta_(A,B-1,T)/Delta_(A,B,T),                 (5.8)
```

where `R_T` is independent of `c`.  Hence, with

```text
gamma_T=R_(T+1)/R_T,
```

the actual transitions satisfy

```text
|det J_(3,T)|=2 gamma_T,
|det J_(9,T)|=8 gamma_T.                           (5.9)
```

In particular the relative matrix

```text
Rrel_T=J_(3,T)J_(9,T)^(-1)
```

has exact determinant `1/4`, even below the stable range.  Equations
(5.7)--(5.9) imply

```text
log kappa(Rrel_T)=O(q+log gamma_T).                 (5.10)
```

Thus the distinct top return factors themselves do not force a
`Theta(T)` *relative* one-step condition loss: `q=o(T)`, and it would be
enough at this point to prove `log gamma_T=o(T)`.  The latter is a precise
origin-lattice interface,

```text
OriginContentIncrementSubcritical:
  log[ R_(T+1)/R_T ]=o(T).                          (5.11)
```

It is not proved by the current determinant-divisor estimates.  Moreover,
even (5.11) controls only one relative transition.  Iterating (5.10) for
`T` steps would pay `O(qT)` and is useless; a successful mixed-level
argument must telescope or compare the final product without multiplying
the one-step condition bounds.

Exact active-shaped examples illustrate the common factor: at
`(A,B,T)=(16,4,20)` one has `gamma_T=5`, while at `(25,5,35)` one has
`gamma_T=7`, identically for the `c=3` and `c=9` transitions.

### 5.3 Integer-valued-polynomial identification and its limitation

Let `S_B={0,...,B}` and define the finite Hermite module

```text
I_(A,S_B,T)={f in Q[x], deg f<T:
             f^(i)(j) in Z for i<=A and j in S_B}.  (5.12)
```

Dual-lattice theory for the jet matrix shows that its degree filtration has
characteristic increment

```text
a_(A,B,T)=Delta_(A,B,T+1)/Delta_(A,B,T).            (5.13)
```

Consequently the common transition factor is exactly

```text
gamma_T=a_(A,B-1,T)/a_(A,B,T).                     (5.14)
```

This identifies `OriginContentIncrementSubcritical` as a finite-set
integer-valued-polynomial problem, rather than an unspecified determinant
estimate.  The checker verifies (5.14), including `gamma_6=3`, at
`(A,B)=(3,2)`.

Existing generalized-factorial formulas cannot be inserted without a type
change.  Bhargava's removed orderings construct bases for the module in
which divided differences through order `A` are integral.  The present
module asks for ordinary derivatives at the finite nodes.  The standard
containments are

```text
Int^{\{A\}} subset Int^[A] subset Int^(A),          (5.15)
```

and (5.12) is of the last type.  A denominator formula for the first module
does not give equality in (5.13).

Nor can one harmlessly extend the finite node condition to all integers.
Already for the first derivative, the least integer which sends the
derivative of every degree-`<=T` integer-valued polynomial back to an
integer-valued polynomial is

```text
lcm(1,...,T),                                       (5.16)
```

whose logarithm is `Theta(T)`.  Thus the global integer-valued-polynomial
basis pays exactly the critical scale, not `o(T)`.  Any proof of (5.11)
must exploit the finite consecutive set and the ratio (5.14), rather than
replace it by the global `Z` module.

References for this applicability boundary:

1. M. Bhargava, *On P-orderings, rings of integer-valued polynomials, and
   ultrametric analysis*, J. Amer. Math. Soc. 22 (2009), 963--993,
   DOI 10.1090/S0894-0347-09-00638-9.
2. J.-L. Chabert, *Integer-Valued Polynomials: Looking for Regular Bases
   (a Survey)*, Section 7, especially the distinction (5.15):
   https://www.lamfa.u-picardie.fr/chabert/graz.survey.pdf
3. B. Farhi, *On the derivatives of the integer-valued polynomials*,
   Theorem 2.1 for (5.16): https://arxiv.org/abs/1810.07560

### 5.4 Large primes are subcritical; the small-prime gate remains

The follow-up audit
`T4-ORIGIN-CONTENT-INCREMENT-SUBCRITICAL-AUDIT.md` proves, for every
prime `p>B`,

```text
v_p(gamma_T)
 =v_p(floor(T/B)!/floor(T/(B+1))!).                 (5.17)
```

It follows that the complete `p>B` contribution to `log gamma_T` is at
most

```text
(T/[B(B+1)]+1)log T=o(T)                           (5.18)
```

at the active scales.  Thus (5.11) has been reduced rigorously to the
small-prime statement

```text
sum_(p<=B) v_p(gamma_T)log p=o(T).                  (5.19)
```

The follow-up audit also records strong exact evidence for a
high-multiplicity factorial-quotient divisibility that would prove
(5.19), but labels it as a conjecture.  Therefore (5.11) remains open.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_confluent_barycentric_christoffel_recurrence.py
```

The checker verifies (1.1)--(1.4), the fraction-free projector and return
updates, integrality of the actual HNF transition below stabilization, and
the normalized integer Riccati identity (3.3).  It also verifies the exact
scalar recurrence (3.5) and the counterexample (4.4) to literal
complete-factor divisibility.  It also checks the sign obstruction to the
naive total-positivity route.
