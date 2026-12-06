# Simultaneous theta lifting and interpolation works locally, not effectively

## Status

`THEOREM / REDUCTION / BARRIER`.  The level-seven computation proves that
the multistage theta comparison and the interpolation determinant can meet
in one genuine defect direction: after removing the forced Hasse content,
the collected determinant has a unit leading coefficient, while the fixed
fibre has the primitive `p^2` Smith block predicted by the Yoneda model.
This is a real local transmitter, not a proof of Schanuel.  The transmitter
does not by itself form the fixed coherent horizontal system required by
Note 506.

## 1. The collected level-seven test

For `Q=7`, `p=59`, sheets `(1,2)`, and `K=4`, exact arithmetic gives

\[
 \det_{\rm raw}=59^{19}\det_{\rm sat},\qquad
 \det_{\rm sat}=40\lambda^{24}+O(\lambda^{25})\pmod {59}.
 \tag{1.1}
\]

The saturated pivot valuations are `(0^47,24)`.  Under the standard Tate
parameter

\[
 \lambda=16t^7+O(t^{14}),
\]

this becomes

\[
 \det_{\rm sat}=52t^{168}+O(t^{175})\pmod {59}.              \tag{1.2}
\]

Both `40` and `52` are units modulo `59`, and precisions `32` and `64`
give the same answer.  Thus collecting all equal-order terms does not cancel
the first term.  The factor `59^19` is exactly the forced theta/Hasse
comparison content; there is no additional global `59` factor.

At the fixed fibre, Round 27b gave

\[
 \operatorname{Smith}(C)=(0^{29},1^{18},2),\quad
 \operatorname{Smith}(j)=(0^{29},1^{19}),\quad
 \operatorname{Smith}(B)=(0^{47},1).                         \tag{1.3}
\]

The required centered calculation has also been made.  In
`u=lambda+1/2` it gives

\[
 \det_{\rm sat}=11u+O(u^2)\pmod {59},                          \tag{1.4}
\]

with pivot valuations `(0^47,1)`, stable at precisions `8`, `16`, and
`32`.  Thus the fixed fibre `lambda=-1/2` has one nonsplit comparison
direction and is a simple horizontal zero.  The order `24` in (1.1) is a
different multiplicity at the cusp `lambda=0`.  Together the calculations
prove that the global family is nonzero, has no additional global `59`
content after Hasse saturation, and crosses the exceptional `p^2` fibre
transversely.

## 2. What the Yoneda model proves

Let `A` be a domain, let `mu` be a nonzerodivisor, and let
`J=(A/(p))^r`.  A primitive vector in

\[
 \operatorname {Ext}^1_A(A/(\mu),J)
\]

has middle module

\[
 M\simeq A/(p\mu)\oplus(A/(p))^{r-1}.                       \tag{2.1}
\]

On the diagonal fibre `mu=p`, (2.1) has Smith profile
`(1^(r-1),2)`.  Taking `r=19` gives exactly (1.3).  Hence multistage theta
lifting and interpolation are algebraically compatible at one prime and
one level, provided a primitive extension class is supplied.

The free integral PD ring of Note 510 sharpens this statement.  It contains
the integral coordinate

\[
 \mu_{\rm PD}=\sum_i C_i\log_{\rm PD}(1+F_i)
\]

and the exact primitive extension with middle term
`D/(p mu_PD)`.  Although `mu_PD` is regular in the characteristic-zero
domain `D`, modulo `p` one has

\[
 \mu_{\rm PD}^{p}=0.
\]

Consequently the fixed-prime middle module is killed by
`mu_PD^(p+1)`.  PD coordinates therefore remove the fixed-prime support
obstruction; they do not produce a uniform exponent over unbounded primes.

## 3. Why this does not yet give the Ax exit

There are three independent losses.

1. The order `24` in (1.1) is the cusp intersection multiplicity of the
   global theta family; the exceptional `lambda=-1/2` fibre has multiplicity
   one by (1.4).  Neither isolated multiplicity supplies the unbounded
   truncation lengths needed by Note 503, which requires one fixed coherent
   ideal, or a compatible
   Hasse--Schmidt arc, with unbounded truncation length.  A sequence of
   unrelated high-order determinants is insufficient.
2. The full module (2.1) has `r` residue generators.  If the theta rank
   grows with `Q`, these modules cannot be truncations of one finite
   coherent module.  Extracting only the joined cyclic summand discards the
   other `r-1` theta factors and still requires a canonical primitive line
   compatible in `Q`.
3. In the universal PD model the annihilating exponent is `p+1`.  It is
   bounded at a fixed prime but unbounded over the primes used by an adelic
   product formula.  Different prime completions are realizations of a
   global object, not successive terms of one adic inverse system.

On an ordinary transverse base the obstruction is stronger: a perfect
complex whose cohomology is supported on the horizontal residual locus has
zero determinant order at the vertical prime `(p)`.  A double complex
cannot hide the vertical theta divisor while keeping only horizontal
cohomology.  On a PD special fibre transversality fails, but the unbounded
nilpotence exponent replaces this obstruction.

## 4. Exact verdict on simultaneous use

The two mechanisms should be used simultaneously, but with different jobs:

* the multistage theta complex supplies a metrized arithmetic determinant
  line and the comparison module `J_Q`;
* the interpolation determinant supplies the horizontal defect line and
  its measured opening order;
* a primitive Yoneda class records that exactly one theta direction is
  attached nonsplitly to that defect line.

They must not be identified with a single residual coherent module.  The
smallest consistent proof target is a pair consisting of an adelic filtered
extension and a separate horizontal coherent system, together with a
comparison theorem transmitting the determinant estimate to the support of
the horizontal system.

Concretely, the missing theorem must construct one integral framed period
object with:

\[
 \epsilon_Q\in
 \operatorname {Ext}^1(A/(\mu_{\exp}),J_Q),                 \tag{4.1}
\]

whose complex realization sends `F_i` to
`y_i exp(-x_i)-1`, whose finite realizations give the primitive
Katz/Hasse--Bockstein class, and whose metrized determinant line obeys one
product formula.  It must also map to a fixed horizontal system annihilated
by one power of the full residual ideal `I_exp`, not merely by the scalar
`mu_exp`.

Until (4.1) and this support comparison are constructed, the combined
method gives a verified local mechanism and a sharply isolated missing
theorem, but no proof of `pi+e`, `log 2 log 3`, or Schanuel's conjecture.
