# Varying algebraic `q` does not create a Pila--Zannier orbit

## 1. The universal Kummer family

Introduce an algebraic base `S=G_m` with coordinate `q` and the analytic
cover

`exp(c)=q`.

The algebraic cylinder equation `Y^m=q` is defined over `Qbar(S)`, but there
is no algebraic section `q -> c=log(q)`.  The logarithmic cover has infinitely
many deck branches `c+2 pi i k` over the same `q`; any polynomial relation in
`Qbar[q,c]` invariant on the cover would therefore vanish identically.

Taking the fibre product with the equality surface `V_2` gives an algebraic
family over `S`, but the selected point in the fibre `q=q_0` is still the
transcendental level `C(b)=log(q_0)`.  The algebraic family has not produced an
arithmetic point in that fibre.

## 2. What Betti loci see

On the universal two-logarithm cover, the standard integral Betti/Hodge
relations are

`a c_1+b c_2 = 2 pi i k`,  with `a,b,k` integral.

Downstairs these become algebraic subtori

`q_1^a q_2^b=1`.

They classify rational monodromy relations, not the product equation
`c_1 c_2=alpha`.  Intersecting a Betti locus with the product equation gives
isolated analytic points, generally with transcendental `q_i=e^{c_i}`.  It
does not make the product relation an algebraic Hodge locus.

For `q_1=2,q_2=3`, no nontrivial integral relation exists because
`2^a 3^b=1` implies `a=b=0`.  Thus the selected point lies on no positive-
dimensional Betti locus that could trigger functional Ax--Schanuel or
Pila--Wilkie.

## 3. The genuine generic theorem

There is nevertheless a clean function-field statement.  Let `q` be a
transcendental coordinate, let `c` satisfy `e^c=q`, and use the derivation
`delta(c)=delta(q)/q`.  If `c,u_1,u_2` are linearly independent over the
constant field and the usual nondegeneracy hypotheses hold, functional
Ax--Schanuel gives

`trdeg_Qbar Qbar(c,u_1,u_2,e^c,e^u1,e^u2) >= 4`.

The field without `c`, namely
`Qbar(q,u_1,u_2,e^u1,e^u2)`, has transcendence degree at most three in the
equality case.  Hence `c` is not algebraic over that generic field.  This is
the genuine generic RLI-2 theorem supplied by the Ax--Schanuel route.

At an algebraic specialization `q=q_0`, however, `delta(q_0)=0` and
`delta(c)=0`; `c` becomes a new constant.  The constant field jumps from
`Qbar` to one containing `log(q_0)`, and the generic lower bound no longer
controls the fibre.  Thus the failure is a specialization theorem gap, not
a failure of the generic Ax--Schanuel inequality.

## 4. The missing arithmetic inputs

Pila--Zannier would require an algebraic family together with algebraic or
bounded-Betti points, a height bound, and a growing Galois orbit.  Although
`q` is algebraic, `log(q)` and the selected solution `b(q)` are not algebraic
points, and absolute Galois conjugation of `q` does not give a conjugate
complex logarithm compatible with the chosen exponential branch.

For fixed `q=2,3`, the height is bounded and the Galois orbit can have size
one.  Passing to Kummer roots `q^(1/N)` increases the number of algebraic
root choices, but does not produce Galois conjugates of the selected complex
period `log(q)`.  A cross-level comparison identifying those roots with the
complex deck branches is exactly the missing arithmetic period realization.

## 5. Consequence

Varying `q` can prove generic functional statements and classify positive-
dimensional weakly special loci, but it cannot specialize them to `q=2,3`
without a new uniform height/orbit theorem.  The universal cover contains a
tautological analytic graph, not an arithmetic period point.  Thus the
varying-parameter version of Pila--Zannier has the same selected-fibre gate as
the fixed-`q` route.

## Status

`THEOREM`: the universal Kummer cover, Betti-locus analysis, and generic
function-field RLI-2 inequality above.

`BARRIER`: varying algebraic `q` supplies no compatible Galois orbit for the
selected logarithmic fibre.

`TARGET`: a cross-realization/APR family identifying algebraic Kummer levels,
complex branches, and bounded-Betti comparison points.
