# T4 P1 good-prime integral Smith closure

## 0. Theorem application

Let `W=Z_p`, `p>=5`,

    X=P1_W,
    D={0,1,infinity},

and take the tangential fibre functor at zero pointing toward one and the
ordinary point `y=1/3`.  The divisor is finite etale over `W`, and `y` has
good reduction outside `D`.

Chatzistamatiou, *On integrality of p-adic iterated integrals*, Theorem 4.3,
constructs an integral Frobenius-invariant path between any two of the
good-point, bad-point and tangential F-fibre functors in this `P1` setting.
Proposition 4.5 identifies that integral path with Besser's
Frobenius-invariant path, hence with the path underlying the Coleman
iterated integrals.

Primary source:

    https://arxiv.org/abs/1501.05760

This theorem supplies the exact integrality hypothesis left open in the
punctured-line supplier audit.

## 1. From path integrality to Smith factors

At depth two, write the integral left and right correction paths in ordered
Heisenberg coordinates as

    l=(A,B,C), r=(D,E,H),

with all six entries in `Z_p`.  Frobenius is

    g -> l delta_p(g) r,
    delta_p(x,y,z)=(p x,p y,p^2 z).

The ordered affine-coordinate matrix is

        [1       0    0    0]
        [A+D     p    0    0]
        [B+E     0    p    0]
        [C+H+AE pE   pA   p^2].

Integral elementary operations reduce its lower block to

    p [1 0 0; 0 1 0; E A p].

Therefore its exact `Z_p` Smith factors are

    (1,p,p,p^2).

The logarithmic and dilogarithmic values of the correction path need not be
computed.  Their integrality, together with the Heisenberg group law, is
sufficient.

## 2. Scope

This closes the actual integral crystalline Smith return for every good prime
`p>=5`.  It does not close the global arithmetic proof:

- the `p=2,3` bad-point/log lattices and the global BCH index still require a
  separate compatible audit;
- the determinant and F/V ledgers still return exactly, so no positive height
  is created;
- the joint `(x,y,kappa)` terminal still has least singular value one.

Thus the good-prime supplier is now real and integral, while the strict
terminal inequality remains open.

## 3. Machine-readable status

    INTEGRAL_PATH_THEOREM: CHATZISTAMATIOU_THEOREM_4_3
    COLEMAN_PATH_IDENTIFICATION: CHATZISTAMATIOU_PROPOSITION_4_5
    DIVISOR_FINITE_ETALE_FOR_P_GE_5: TRUE
    ENDPOINT_ONE_THIRD_GOOD_FOR_P_GE_5: TRUE
    ORDERED_DEPTH2_CORRECTION_PATH: INTEGRAL_FOR_P_GE_5
    ACTUAL_GOOD_PRIME_FROBENIUS_SNF: (1,p,p,p^2)
    EXPLICIT_PADIC_DILOG_EVALUATION_NEEDED: FALSE
    GOOD_PRIME_SUPPLIER_GATE: CLOSED
    BAD_PRIME_2_3_GLOBAL_LATTICE: OPEN
    STRICT_POST_RETURN_GAIN: NOT_OBTAINED
    SCHANUEL_PROVED: FALSE

## 4. Reproduction

`computations/check_t4_p1_good_prime_integral_smith_closure.py` verifies the
elementary hypotheses and the Smith conclusion for exact translation samples.
The integrality input itself is the cited theorem, not a finite computation.
