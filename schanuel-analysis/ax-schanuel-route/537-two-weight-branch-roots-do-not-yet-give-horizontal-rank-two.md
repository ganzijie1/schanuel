# Two weight-branch roots do not yet give horizontal rank two

## Status

`EXACT FINITE CERTIFICATE / RESULTANT CRITERION / SYMMETRY NO-GO`.
For `Q=7,p=59` the two raw weight branches

\[
 K=4+58s,\qquad K=32+58s
\]

do not have a common root at the same residual parameter.  Their unique raw
roots are `s=55` and `s=52`.  After the window reflection `s -> 48-s` the two
interpolation polynomials share exactly one simple factor, but they are not
related by a scalar multiple under any affine permutation of `F_59`.

This is an exact statement about the raw finite matrices.  Those matrices are
not yet values of Katz analytic functions: the raw family fails the necessary
congruence `B(s+59)=B(s) mod 59`.  Therefore the computation neither proves nor
disproves a common zero for the genuine Frobenius-depleted Katz determinants.

More importantly, even an exact common simple zero of two functions on one
weight disc would give the same Cartier divisor twice, not two independent
horizontal directions.  The rank-two exit proposed in Note 534 requires two
independent initial forms after strict transport to the *same circuit local
ring*.

## 1. The correctly typed analytic question

Let `O` be a complete DVR with uniformizer `pi`, and put

\[
 \Lambda=O\langle s\rangle \quad\hbox{or}\quad O[[s]].
\]

Suppose that the construction of Notes 521--529 has actually produced the
two Frobenius-depleted, regularized Katz matrices

\[
 B_4(s),B_{32}(s)\in M_{48}(\Lambda).
\]

After removing every explicitly declared vertical `pi`-power and every
factorial or regularizer cone, denote the primitive horizontal determinants
by

\[
 D_4(s),D_{32}(s)\in\Lambda.                         \tag{1.1}
\]

All comparisons below require the same coefficient ring, the same Igusa
trivialization, and the same depletion and regularizer conventions.  A raw
derivative-polynomial determinant is not a substitute for (1.1).

By Weierstrass preparation, locally on a closed weight disc,

\[
 D_i=\pi^{\mu_i}U_iP_i,
\]

where `U_i` is a unit and `P_i` is distinguished.

**THEOREM 1.2 (common-root criterion).**  The two primitive determinants have
a common horizontal zero in `C_p` if and only if

\[
 \gcd(P_4,P_{32})\ne1,
 \qquad\text{equivalently}\qquad
 \operatorname {Res}(P_4,P_{32})=0.                 \tag{1.2}
\]

Divisibility of the resultant by `pi`, or a common factor after reduction
modulo `pi`, proves only that the two zero sets meet in the special fibre.  It
does not prove that their characteristic-zero Hensel lifts coincide.

For the affine residual form of Note 524,

\[
 \overline D_i(s)=d_i+\eta_i s,qquad \eta_i\ne0,
\]

the residual root is `a_i=-d_i/eta_i`.  If `a_4 != a_32`, the local resultant
is a unit and there is no common root in that residue disc.  If the residual
roots agree and are simple, Hensel's lemma produces unique lifts
`alpha_4,alpha_32`; an exact common root still requires
`alpha_4=alpha_32`.  Agreement to finite precision is not equality, whereas
the first unequal digit proves separation.

The genuine `B_0,C_1` matrices needed to evaluate this criterion have not yet
been computed.  Notes 526, 529, and 535 explain the missing Frobenius quotient,
regularizer, factorial, and Igusa-gauge work.

## 2. What a symmetry would have to prove

A symmetry capable of transporting roots between branches must give an
identity over the analytic coefficient ring of the form

\[
 B_{32}(s)=U(s)B_4(\tau(s))V(s),                    \tag{2.1}
\]

where `U,V` are integral invertible matrices and `tau` is an automorphism of
the weight disc.  Then

\[
 D_{32}(s)=u(s)D_4(\tau(s))                         \tag{2.2}
\]

for a unit `u`, so roots are paired by `tau`.  A root is common at the same
parameter only when it is fixed by `tau`, or when the divisor has an additional
invariance.  If `tau=id`, (2.2) says that the two determinants are associates:
it produces one divisor, not two independent equations.

None of the currently available symmetries gives (2.1):

1. Inversion of the weight character sends the Teichmuller exponent `K_0` to
   `-K_0 mod 58`.  Thus `4 -> 54` and `32 -> 26`; it does not exchange the two
   observed branches.  An affine reflection exchanging them would require the
   extra twist `K -> 36-K mod 58`, for which no theta or Katz construction has
   supplied an intertwiner.

2. Atkin--Lehner operators act within a fixed modular weight.  They can permute
   level, cusp, or torsion data and conjugate a matrix at that weight, but they
   do not turn the Teichmuller class `4` into `32`.

3. The finite symplectic Fourier identity exchanges the moment directions
   `(0,w-1)` and `(w-1,0)` at the same total weight.  Notes 526 and 529 show
   that their Frobenius-depletion slopes are different.  It is not a
   cross-weight reflection.

4. For `D=3`, the factor `3^(2-w)-chi(3)` is character and row dependent.  It
   is nonunit at one row in each present window (`K_0=4,i=19,w=118` and
   `K_0=32,i=24,w=176`).  These are regularizer-cone effects, not an invertible
   conjugacy of the two full matrices.  They must be retained or removed
   consistently before a primitive determinant is defined.

5. Row reversal in a finite 48-row window creates a reflection about the
   chosen window centre.  Changing the window changes the reflection.  It is
   not an automorphism of weight space unless an independent analytic identity
   proves it.

The non-CM fibre `lambda=-1/2` has no extra elliptic-curve automorphism beyond
the generic sign that could supply the missing weight twist.

## 3. Exact audit of the raw finite functions

For each branch, let `F_4,F_32 in F_59[s]` be the unique polynomials of degree
less than 59 representing all 59 values of the raw divided determinant.  The
script `check-q7-p59-two-branch-resultant.py` reconstructs the exact packet
matrices and proves

\[
 \gcd(F_4,F_{32})=1,
 \qquad
 \operatorname {Res}(F_4,F_{32})=58=-1\pmod {59}.   \tag{3.1}
\]

The unique roots are

\[
 F_4(55)=0,\qquad F_{32}(52)=0.                     \tag{3.2}
\]

Under the observed window reflection,

\[
 \gcd\bigl(F_4(s),F_{32}(48-s)\bigr)=s+4.           \tag{3.3}
\]

After division by `s+4`, the two cofactors are coprime.  At this root the two
derivatives with respect to the displayed parameter are `11` and `20=-39`
modulo 59, so the common factor is simple.  An exhaustive check of all affine
permutations `s -> as+b` of `F_59` finds no pair `(a,b)` and no nonzero
constant `c` for which

\[
 F_{32}(as+b)=cF_4(s)quad\text{as functions on }F_{59}.    \tag{3.4}
\]

Thus (3.3) is one paired zero, not a functional symmetry.  It is compatible
with an accidental equality, a window-reversal identity for one Plucker
coordinate, or a still-unidentified relation, but the two root numbers alone
cannot distinguish these possibilities.

Because the raw matrices do not vary Katz-analytically in `s`, (3.1)--(3.4)
are a diagnostic certificate only.  They rigorously rule out claiming a
same-parameter raw common root or a global affine scalar symmetry; they do not
compute the resultant in (1.2).

## 4. A common simple root is still rank one

Let `(R,m)` be the completed local ring of the selected circuit germ, and let
`h_4,h_32 in R` be the horizontal equations obtained by a hypothetical strict
comparison from the two Katz branches.  The required horizontal rank-two
condition is

\[
 [h_4],[h_{32}]\ \text{linearly independent in }m/m^2,      \tag{4.1}
\]

or, on a smooth ambient chart,

\[
 dh_4\wedge dh_{32}\ne0.                                  \tag{4.2}
\]

On a one-dimensional smooth weight germ, two functions with the same simple
zero satisfy

\[
 D_4=u_4(s-\alpha),\qquad D_{32}=u_{32}(s-\alpha)
\]

with units `u_i`.  They are associates and their differentials span only one
line.  A symmetry proving (2.2) makes this dependence more explicit; it cannot
create (4.1).

Consequently the revised target of Note 534 needs more than two coincident
Hensel roots.  It needs two separately framed regulator or comparison maps
from the theta packets into the same higher-dimensional circuit ring, followed
by a proof that their initial forms have a nonzero two-by-two Jacobian minor.
The resultant detects intersection of divisors on weight space; it does not
detect this circuit cotangent rank.

## 5. Other presently available packets

The existing computations do not provide a substitute pair:

- At `Q=5,p=41` there is one nonsplit packet direction and no second certified
  primitive branch on the same germ.
- The raw `Q=11` profiles omit the higher Cartier/Frobenius corrections needed
  for a primitive residual determinant.
- Cross-`Q` packets have different dimensions and sheets.  No integral
  transition map identifies them in one analytic coefficient ring.
- The remaining `Q=7` sheet pairs in the fixed-fibre scan do not provide a
  second residual branch at `p=59`.

Hence no current theta packet supplies two certified horizontal cotangent
directions at the selected circuit point.

## 6. The next decisive computation

The shortest legal test is now:

1. Construct the genuine holomorphic Katz matrices for both `K_0=4,32`, on
   the original and canonical 59-isogenous fibres, with the full finite
   Fourier transform, regularizer cone, factorial ledger, and Igusa gauge.
2. Verify the unit `47 x 47` minor and compute the primitive affine residual
   determinant of Note 524 for each branch.
3. If the residual roots differ, stop: the local resultant is a unit.  If they
   agree, Hensel-lift both roots and compute the exact Weierstrass resultant or
   successive subresultants; finite numerical agreement is not enough.
4. Independently construct two strict maps into the same circuit local ring
   and test (4.1), while retaining `Fitt_1` and the primitive Yoneda filtration.

## 7. Verdict

**BARRIER.**  Weight reflection, Atkin--Lehner, finite Fourier symmetry, and
the regularizer do not presently force the `K_0=4` and `K_0=32` branches to
have the same Katz zero.  The exact raw data instead give direct resultant
`-1 mod 59` and only one simple reflected factor.  Even if the genuine Katz
resultant eventually vanishes, a common simple root on one weight disc remains
horizontal rank one.  The Schanuel route needs two independent transported
initial forms on the circuit germ, not merely two labels for one Hensel zero.
