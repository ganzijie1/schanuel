# The Ax zero branch is a Macaulay inverse-system problem

## Status

EXACT LOCAL-ALGEBRA CRITERION for converting unbounded Hermite levels into a
positive-dimensional exponential germ; NO-GO for using high vanishing of an
auxiliary Pade section alone; REFINED TARGET for the interpolation/theta
packet.

## 1. High auxiliary jets do not measure intersection dimension

Let

    A=C[[z_1,...,z_n]],       m=(z_1,...,z_n),
    I=(F_1,...,F_s)

be the completed local ideal of the exponential circuit intersection.  A
scale-dependent auxiliary function may satisfy

    g_N in m^N,                                             (1.1)

so all of its jets below order `N` vanish.  This says nothing about whether
`A/I` is zero-dimensional.  Already for

    A=C[[z]],       I=(z),       g_N=z^N,                   (1.2)

the germ `V(I)` is the isolated reduced point for every `N`, while (1.1)
holds for arbitrarily large `N`.  In fact `g_N` lies in `I`, so its high
vanishing is invisible in the quotient local algebra.

Consequently the small-jet identity of Note 913, even if upgraded to exact
vanishing of every selected jet, does not by itself imply the zero-branch
condition in Note 990.  It needs a nonzero symbol modulo the *circuit
ideal*.

## 2. The exact primal criterion

Put `B=A/I`.  The following are equivalent.

1. `dim B>0`.
2. `m^N` is not contained in `I` for every `N`.
3. For every `N`, the image of `m^N` in

       B_N=A/(I+m^(N+1))                                  (2.1)

   is nonzero.

Indeed, `B` is zero-dimensional exactly when it is Artinian, and then its
maximal ideal is nilpotent.  Conversely `m^N subset I` makes `B` a quotient
of the finite-dimensional algebra `A/m^N`.

Condition 3 is finite linear algebra.  Choose the monomial basis of
`A/m^(N+1)` and form the truncated Macaulay map

    M_N: direct_sum_i A_(<=N-ord(F_i))
             --> A/m^(N+1),
         (h_i) |--> sum_i h_i F_i mod m^(N+1).           (2.2)

Then the degree-`N` monomial space is not contained in `im M_N` precisely
when (2.1) has a nonzero top symbol.

## 3. The dual Hermite criterion

Let

    D_N={Lambda in (A/m^(N+1))^dual : Lambda(im M_N)=0}.  (3.1)

This is the order-`N` Macaulay inverse system of `I`.  By finite-dimensional
duality, the image of `m^N` in `B_N` is nonzero if and only if there is

    Lambda_N in D_N

and a monomial `z^alpha`, `|alpha|=N`, such that

    Lambda_N(z^alpha) !=0.                               (3.2)

Thus a positive-dimensional circuit germ is equivalent to the existence of
top-detecting Hermite functionals (3.2) for unbounded `N`.  No compatibility
between different `N` is needed for the implication, although a compatible
inverse system is the natural construction.

This is the correct interface with multilevel interpolation.  The desired
object is not a function with many zero derivatives.  It is a differential
functional which

    annihilates every truncated circuit multiple h_i F_i,
    but remains primitive on one exact degree-N symbol.    (3.3)

The first clause is a left-kernel condition on the full Macaulay matrix;
the second is a primitive nonvanishing condition.  Both are required.

## 4. Fitting formulation and the required arithmetic statement

Let `C_N=coker M_N`.  The full rank/Fitting packet of `C_N`, together with
the image of `m^N`, records (3.2) without selecting a coordinate.  The
zero-dimensional case has a finite Loewy bound `N_0` after which

    image(m^N -> C_N)=0.                                 (4.1)

A valid arithmetic-to-Ax bridge can therefore take the following precise
form.

### TARGET PRIMITIVE MACAULAY DUAL CERTIFICATE

For arbitrarily large `N`, construct from the same bordered Hermite--Pade
complex a functional `Lambda_N` over the circuit coefficient ring such
that:

1. after specialization to the exponential germ it lies in the left kernel
   (3.1);
2. it is nonzero on a degree-`N` symbol as in (3.2);
3. the nonzero symbol is primitive under the algebraic specialization and
   survives all denominator clearing; and
4. the adelic estimates refer to this same functional and same symbol.

Items 1--2 immediately imply `dim A/I>0` for unbounded `N`, contradicting
the isolated minimal-circuit reduction.  Ordinary exponential
Ax--Schanuel can then be used in a larger incidence setting if a character
classification is still needed.

The product formula must establish primitivity/nonvanishing of the dual
certificate, or force a rank defect of the *whole* Macaulay map.  Forcing
one middle Pluecker coordinate to vanish has the wrong direction and does
not imply (3.2), as the invertible examples of Note 990 show.

## 5. Relation to the principal Katz no-go

The vertical Katz factor can weight rows of `M_N` or help select a
successive-minimum direction, but Note 990 implies that a principal factor
cannot supply free scalar height.  After adelic normalization, any strict
gain must remain in the horizontal functional `Lambda_N` or in its
primitive top symbol.  This is now a falsifiable statement about the
truncated circuit equations, rather than a metric choice on an auxiliary
line.

The checker `tools/check_macaulay_inverse_system_ax_criterion.py` builds
truncated Macaulay matrices exactly.  It verifies stabilization for the
isolated ideal `(x^2,y^3)`, persistence for the positive-dimensional ideal
`(x^2)`, and the failure of high auxiliary vanishing to detect either.

The Lean file `lean_checks/MacaulayAxBridgeCheck.lean` formally verifies the
Noetherian-local implication used above: an Artinian local ring has a
vanishing power of its maximal ideal, so nonzero top symbols in every degree
exclude the Artinian branch.  It compiles against the pinned Mathlib commit
in `lean_checks/lakefile.lean`.  The construction of the top symbols remains
the mathematical target and is not assumed by that formal check.
