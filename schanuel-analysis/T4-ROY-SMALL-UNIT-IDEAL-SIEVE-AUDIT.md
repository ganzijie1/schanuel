# T4 Roy-small unit-ideal sieve audit

Date: 2026-11-27

## 1. Verdict

For `H>=3`, a genuine Ekedahl/Poonen sieve is arithmetically plausible for
**uniform full coefficient boxes**.  At every prime not dividing

```text
3 product_(j=1)^(H-1) j!,                              (1.1)
```

the operator--Vandermonde map is invertible modulo `p`, so its output is a
uniform `H`-tuple of degree-`<=A` polynomials whenever the input is uniform.
The probability that a monic irreducible polynomial of degree `d` divides
all `H` outputs is `p^(-dH)`.  Hence the local bad probability satisfies

```text
beta_p <= sum_(d=1)^A I_p(d)p^(-dH)
       <= sum_(d>=1) p^(-d(H-1))/d
       =-log(1-p^(-(H-1))).                              (1.2)
```

In particular `sum_p beta_p` converges for `H>=3`.  For linear outputs the
exact formula is

```text
beta_p=(p(p^H-1)+1)/p^(2H).                              (1.3)
```

The bad set is the union, over `a in F_p`, of the `H`-dimensional spaces
`(c_h(V-a))_h`; distinct spaces meet only in the zero tuple.

Local admissibility of the **full** operator image is in fact uniform at
every prime, including all primes in (1.1).  Take the single input

```text
P(Z,W)=Z               in the j=0 block.                  (1.4)
```

Then

```text
(q_0,q_1,q_2,...)= (V,1,0,...),                          (1.5)
```

so the output ideal is the unit ideal over `Z[V]` before reduction and over
`F_p[V]` for every `p`.  The singular-prime issue is therefore not an
intrinsic local obstruction in the full operator image.  The unresolved
question is whether the actual Roy-small affine fibre or its difference
lattice meets such a good residue class.

This positive local calculation does **not** apply to the currently produced
Roy-small affine fibre.  The affine-box theorem proves a large rational span
and archimedean smallness, but no rational-factor avoidance, no reduction
surjectivity, no squarefree-modulus equidistribution, and no large-prime
tail estimate.  The sieve therefore fails before its first local product is
formed.

The earliest obstruction is already over `Q`.  The subspace

```text
q_0(0)=...=q_(H-1)(0)=0                                 (1.6)
```

has codimension at most `H` and forces the common factor `V`.  The current
short-space codimension has exponent

```text
2u-1=17/10,        while H has exponent rho=33/50.       (1.8)
```

Since `17/10>33/50`, dimension theory permits the entire short span to lie
inside (1.6).  Rational injectivity of the operator map does not prevent
this.

Even after separately assuming rational coprimality, the first finite prime
is uncontrolled.  For any good prime `p`, the congruence lattice

```text
Lambda_(p,0)={x in Z^L : q_h(0)=0 mod p for every h}     (1.7)
```

has full rational rank and index `p^H`.  Every output from it has the common
root `V=0` modulo `p`.  In the exact finite case `(A,H,p)=(1,3,5)`, the
points of (1.7) in `[-2,2]^6` number `125` and span all of `Q^6`, although
every one is bad modulo five.  Thus near-full rational rank, many points,
and even primitive independent vectors do not imply one locally admissible
point.

For fixed `A,H`, the standard codimension-`>=2` Ekedahl sieve on full affine
boxes does control primes tending to infinity.  Here both `A` and `H` grow
with `N`, and the candidates form a thin analytically selected fibre rather
than a full box.  Existing fixed-scheme theorems provide neither the needed
uniform constants nor a tail theorem for this fibre.  A resultant height
bound also does not repair the gap: one large prime divisor is enough.

```text
GOOD_PRIME_OUTPUT_EQUIDISTRIBUTION_FOR_FULL_BOX: PROVED
GOOD_PRIME_LOCAL_BAD_BOUND: O(p^(1-H))
LOCAL_EULER_TAIL_CONVERGES_FOR_H_GE_3: PROVED
FULL_OPERATOR_LOCAL_ADMISSIBILITY_ALL_PRIMES: PROVED
SMALL_BAD_PRIME_LOCAL_ADMISSIBILITY_IN_TESTS: PROVED
ROY_SHORT_RATIONAL_COMMON_FACTOR_AVOIDANCE: OPEN
ROY_SHORT_MOD_P_EQUIDISTRIBUTION: OPEN
ROY_SHORT_SQUAREFREE_MODULUS_EQUIDISTRIBUTION: OPEN
ROY_SHORT_LARGE_PRIME_EKEDAHL_TAIL: OPEN
AFFINE_SPAN_DIMENSION_IMPLIES_LOCAL_ADMISSIBILITY: FALSE
FIXED_SCHEME_EKEDAHL_UNIFORMLY_APPLIES_TO_GROWING_A_H: FALSE
DELTA_Q_EQUALS_ONE_BY_CURRENT_SIEVE: NOT PROVED
MINIMAL_NEW_THEOREM: RoySmallEkedahlEquidistribution
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. The exact local condition

For

```text
q=(q_0,...,q_(H-1)) in Z[V]^H,                           (2.1)
```

the equality `(q_0,...,q_(H-1))=Z[V]` is equivalent to both:

1. the `q_h` have no common factor over `Q[V]`;
2. for every rational prime `p`, their reductions have gcd one in
   `F_p[V]`.

The second clause means no common **geometric** closed point.  Checking only
roots in `F_p` is insufficient: a common irreducible factor of degree
`d>1` gives a common point over `F_(p^d)` and still makes the integral ideal
nonunit.

At a good prime, the Smith form from the constant-extraction audit shows
that `J_(A,H)` is invertible.  Uniform input coefficients therefore give
independent uniform output coefficients.  There are

```text
I_p(d)=(1/d) sum_(e|d) mu(e)p^(d/e)                      (2.2)
```

monic irreducibles of degree `d`, and `I_p(d)<=p^d/d`.
Divisibility by one fixed degree-`d` irreducible imposes `d` independent
conditions on each output, proving (1.2) by the union bound.  This counts
all closed points, not only rational roots.

The bound is summable in `p` exactly in the range relevant here.  For
`H=2`, its main term is `1/p`, and the Euler tail need not converge.  Thus
the proposed use of at least three polynomials is structurally necessary,
not cosmetic.

The explicit input (1.4) proves that every singular-prime image is locally
admissible.  Positive density inside that image is a separate finite
calculation.  For
`A=1,H=3`, exact enumeration gives

```text
p     image size     good image points     good input proportion
2          16               13                    13/16
3           9                8                     8/9
5       15625            15004                 15004/15625
7      117649           115254                115254/117649. (2.3)
```

For `p=2,3`, equal fibre sizes make the image and input proportions equal.
The universal witness proves local admissibility in all degrees.  These
computations additionally measure the good fraction in the displayed finite
model.  Neither fact shows that the Roy-small fibre meets a good residue.

## 3. Rational common-factor stage

For a fixed geometric point `a`, the conditions

```text
q_h(a)=0,       0<=h<H,                                 (3.1)
```

have expected codimension `H`.  Allowing `a` to vary gives the common-root
resultant locus expected codimension `H-1`.  For `H>=3`, this is at least
two, which is precisely the range where an Ekedahl tail can work in a full
ambient box.

The present short-space theorem has the wrong comparison for forcing escape.
It supplies

```text
codim(S_short)=O(N^(2u-1+o(1)))=O(N^(17/10+o(1))).       (3.2)
```

The fixed-factor space (1.6) has only `H=N^(rho+o(1))` linear conditions.
Because `rho<=33/50`, (3.2) is much larger than `H`.  A subspace of the
proved short dimension can therefore be contained in (1.6).  No genericity
or transversality statement in the affine-box proof excludes this.

This is the earliest missing field.  A sieve over finite primes cannot prove
integral unimodularity until rational coprimality has first been established.

## 4. Finite-prime equidistribution stage

Suppose rational coprimality is added.  To multiply local densities one
needs, for each fixed squarefree modulus `m`, a statement of the form

```text
# {x in S_N : x mod m in Omega}
 = |S_N| |Omega|/|Im(J mod m)| + o_m(|S_N|)              (4.1)
```

uniformly for the finite intersections of good residue sets used by the
sieve.  Neither a large real affine span nor many lattice points implies
(4.1).

The lattice (1.7) is a strict counterexample.  At a good prime the map

```text
x |-> (q_0(0),...,q_(H-1)(0)) mod p                      (4.2)
```

is surjective, so (1.7) has index exactly `p^H`.  It remains a full-rank
integer lattice.  It contains primitive vectors and a rational basis of the
whole coefficient space, yet every point lies in one bad congruence class.

This also explains why the size of the affine-box fibre is not enough.  If
the coefficient side length is `X=exp(N+o(N))`, a single residue class modulo
a fixed `m` contains about `X^L/m^L` points.  The known analytic box count
cost has logarithm `O(N^(2u+o(1)))`, while `L log m` has exponent `t0+t1=9/5`
for fixed `m`.  Since `2u=27/10>9/5`, the lower bound for one analytic fibre
does not exceed the capacity of a single residue class.  Counting alone
cannot force residue diversity.

## 5. Large-prime and height stage

Assume a selected tuple is coprime over `Q`.  Choose two integral
combinations with nonzero resultant `R`.  Every prime at which all `q_h`
acquire a common factor divides `R`.  With output coefficient logarithmic
height

```text
log H_out <= N+O(H log(A+H)),                            (5.1)
```

the standard resultant bound gives, for degree at most `A`,

```text
log |R|=O(A(N+H log(A+H)+log A))
       =N^(t0+1+o(1))=N^(11/5+o(1)).                    (5.2)
```

This only bounds the number and product of exceptional primes.  It does not
show that there are none: `R` may have a single prime factor larger than any
finite sieve cutoff.  Nor can one take a Chinese-remainder product through
all primes allowed by (5.2); its logarithm is far beyond the side-length
scale available for coordinatewise equidistribution.

For a fixed closed subscheme of codimension at least two, the Ekedahl sieve
does prove that full-box points reducing into it at some sufficiently large
prime have density tending to zero.  Poonen's Lemma 21 is a standard usable
form of this principle.  It applies to ambient boxes (including controlled
skew boxes), not automatically to an analytically selected thin fibre, and
its constants are not uniform here as `A`, `H`, the ambient dimension, and
the resultant equations all grow.

Reference:

- Bjorn Poonen, *Squarefree values of multivariable polynomials*, Duke Math.
  J. 118 (2003), especially the codimension-two large-prime sieve,
  https://math.mit.edu/~poonen/papers/sqfree.pdf.

No `abc` input is needed for the fixed codimension-two gcd sieve discussed
here; the `abc`-conditional part of that paper concerns a different
squarefree-value problem.  The missing issue is transfer to the growing
Roy-small fibre.

## 6. Exact conditional theorem

Let `S_N` be the actual finite set of Roy-small coefficient vectors and let
`B_p` be the vectors whose `H` outputs have nontrivial gcd in `F_p[V]`.
The following is sufficient.

> **RoySmallEkedahlEquidistribution.**  For the same `S_N`, moving flag, and
> coefficient bases:
>
> 1. the proportion of vectors whose outputs have a common factor over
>    `Q[V]` is `o(1)`;
> 2. for every fixed squarefree `m`, the reductions of `S_N` in the image of
>    `J mod m` satisfy (4.1), with every bad-prime image locally admissible;
> 3. the limits are uniform enough that finite-prime inclusion--exclusion
>    may be taken before `N->infinity`;
> 4. the Ekedahl tail holds on this thin growing family:
>
>    ```text
>    lim_(z->infinity) limsup_(N->infinity)
>      |{x in S_N : x in B_p for some p>z}|/|S_N|=0;     (6.1)
>    ```
>
> 5. one selected good vector has the already required Roy height and all
>    subsequent Bezout coefficients are bounded subcritically.

Under these hypotheses, finite inclusion--exclusion and (1.2) give

```text
liminf_N |{x in S_N : delta(q(x))=1}|/|S_N|
 >= product_p (1-beta_p)>0,                              (6.2)
```

after the finitely many singular primes use their actual image densities.
Thus a unit-ideal Roy-small tuple exists.  This is a rigorous conditional
theorem: clauses 1--4 are probability/counting hypotheses, not consequences
of current rank or smallness results.

The first genuinely useful next lemma is weaker than the whole theorem but
still absent:

```text
there exists one Roy-small vector outside (1.6),
and for p=2,3 every required local good image class is met by S_N.          (6.3)
```

Without (6.3), invoking an Euler product or a random-polynomial heuristic is
premature.

The universal witness (1.4) suggests a more targeted alternative to full
equidistribution.  Put

```text
M_N=product_(p<=z_N) p,       z_N -> infinity slowly.    (6.4)
```

An inhomogeneous theorem producing a Roy-small polynomial

```text
P_N congruent to Z modulo M_N                             (6.5)
```

would close every prime `p<=z_N` at once, because its output is congruent to
`(V,1,0,...)`.  The height price `log M_N~z_N` can be made `o(N)`.
However, the current affine-box argument is homogeneous: it obtains small
vectors as differences of two points, and prescribing both points to one
residue produces difference zero modulo `M_N`, not (6.5).  Reaching (6.5)
requires an inhomogeneous covering/transference theorem for the actual Roy
body.  It would still need a large-prime tail for the resulting thin coset.
This `PrescribedResidueRoyApproximation` route is therefore concrete but not
presently proved.

## 7. Finite experiments

The checker performs three kinds of exact finite calculation.

1. It enumerates the good-prime full output spaces and verifies (1.3) at
   `p=5,7` for `A=1,H=3`.
2. It enumerates the singular-prime operator images at `p=2,3`, obtaining
   (2.3).
3. It enumerates the integer input boxes `[-1,1]^6` and `[-2,2]^6`.  The
   exact proportions producing a unit ideal are respectively

   ```text
   484/729,       11002/15625.                           (7.1)
   ```

   These values support the full-box heuristic only.  In the same
   `[-2,2]^6` box, the 125 points satisfying (1.7) for `p=5` span `Q^6`, but
   all have a common output root modulo five.

The last calculation is the relevant warning: finite full-box success does
not transfer to the selected Roy-small fibre without an equidistribution
theorem.

## 8. Reproduction

Run:

```powershell
python computations/check_t4_roy_small_unit_ideal_sieve.py
```

The checker verifies the good-prime local formula, all local counts in
(2.3), the exact integer-box counts, the full-rank adversarial congruence
lattice, and the current exponent and height comparisons.
