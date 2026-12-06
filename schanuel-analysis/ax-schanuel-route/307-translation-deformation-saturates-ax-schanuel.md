# Translation deformation saturates Ax--Schanuel

## Status

- `CALCULATION` embeds the isolated counterexample point into a
  positive-dimensional algebraic translation family.
- `BARRIER` shows that the resulting analytic component has exactly its
  expected dimension, so functional Ax--Schanuel gives no defect.
- `REDUCTION` locates the entire missing content in the zero-dimensional
  specialization at the identity translation.

## 1. The tempting deformation

Let

```text
T=G_m^m,
C subset T,              dim C=m-2,
y=exp(alpha a) in C,
a_1,...,a_m in Qbar Q-linearly independent.             (1.1)
```

Choose a two-dimensional algebraic subtorus `S subset T` through the
identity and introduce a translation parameter `t in S`.  Consider

```text
exp(a z)=t c,             c in C, t in S.                (1.2)
```

At `(z,c,t)=(alpha,y,1)`, equation (1.2) holds.  The hope is that varying
`t` turns the isolated numerical intersection into a positive-dimensional
analytic component to which Ax--Schanuel applies.

## 2. Ambient incidence calculation

Use coordinates `(z,x,c,t)` in

```text
A^1_z x T_x x C_c x S_t.
```

Its dimension is

```text
1+m+(m-2)+2=2m+1.                                      (2.1)
```

There are two relevant subsets.

First, the exponential graph with the passive algebraic parameters is

```text
G=(Graph(exp_a)) x C x S,
dim G=1+(m-2)+2=m+1.                                   (2.2)
```

Second, the algebraic translation incidence is

```text
V={x=t c},
dim V=1+(m-2)+2=m+1,                                   (2.3)
```

because `x` is determined by `(c,t)` and `z` is free.  Therefore the
expected intersection dimension is

```text
dim G+dim V-dim ambient
=(m+1)+(m+1)-(2m+1)=1.                                 (2.4)
```

Thus a curve through `(alpha,y,y,1)` is not an atypical component.  It is
exactly what the ordinary dimension count predicts.

## 3. Local implicit-function check

Let `q:T->T/S` be the quotient of dimension `m-2`.  Eliminating `t` from
(1.2) gives the analytic system

```text
q(exp(a z)c^(-1))=1.                                   (3.1)
```

The variables `(z,c)` have dimension

```text
1+dim C=m-1.
```

and (3.1) imposes `m-2` equations, so its expected dimension is one.  In
logarithmic tangent coordinates, choose quotient characters
`n_1,...,n_(m-2) in Z^m`.  For a tangent vector `v` to `C`, the differential
rows are

```text
n_j.a dz-n_j.v,       1<=j<=m-2.                        (3.2)
```

A generic choice of `S` makes this matrix have rank `m-2`, leaving a local
curve.  When `m=3`, there is one quotient character and this is simply a
surface cut by one nonzero equation.

No hidden tangency is needed: the family exists for the ordinary implicit
function reason.

## 4. Ax--Schanuel is met with equality

Along the deformation, the algebraic parameters `c` and `t` absorb the
variation of `exp(a z)`.  Functional Ax--Schanuel still supplies the full
transcendence of the exponential trajectory relative to the passive
parameters, but the algebraic incidence (1.2) has budgeted exactly those
parameters.  The expected dimension (2.4) is therefore attained, not
exceeded.

Equivalently, allowing the full translation torus would make (1.2)
tautological, with `t=exp(az)c^(-1)`.  Restricting to a two-dimensional
subtorus removes `m-2` translation degrees of freedom; the `m-2` quotient
equations in (3.1) leave the expected analytic curve.  There is no
Ax--Schanuel defect to classify.

## 5. The defect returns only at `t=1`

The original numerical relation is recovered by imposing

```text
t=1.                                                     (5.1)
```

Inside the two-dimensional parameter torus `S`, this has codimension two.
Intersecting the expected one-dimensional analytic deformation with (5.1)
has expected dimension `-1`, yet it contains the point `(alpha,y,1)`.

This is the genuine exceptional event, but it is zero-dimensional.
Functional Ax--Schanuel controls positive-dimensional analytic components;
ordinary Zilber--Pink controls algebraic intersections with algebraic
special subvarieties and permits isolated special points.  Neither theorem
turns the existence of this one identity-translation point into a
positive-dimensional special locus.

Moreover the projected deformation curve in `S` is generally analytic,
not an algebraic curve over `Qbar`.  Even if it were algebraic, one
intersection with the identity is allowed by every existing toric
unlikely-intersection theorem.

## 6. Other parameter choices do not improve the count

- With a one-dimensional translation subtorus, the expected intersection
  is zero-dimensional, so there is no functional component to feed into
  Ax--Schanuel.
- With dimension at least two, a functional component appears, but it is
  expected and the specialization `t=1` has codimension at least two.
- Varying the direction by `(a,z)->(lambda a,z/lambda)` introduces a
  scaling symmetry and keeps the product `az` fixed; quotienting by that
  symmetry returns the original isolated point.
- Using all algebraic direction parameters makes the incidence locally
  solvable for the parameters and hence even more tautological.

Therefore parameter deformation alone cannot convert numerical Schanuel
into a known functional or atypical-intersection theorem.

## 7. Sharpened missing theorem

The exact new input would have to be a specialization theorem of the form:

```text
If an expected-dimensional Ax--Schanuel deformation over an algebraic
parameter space meets a Qbar-special point in parameter codimension larger
than the deformation dimension, then the fibre point is contained in a
fixed weakly special algebraic locus.                              (7.1)
```

Statement (7.1) is a zero-dimensional, arithmetic strengthening of
Ax--Schanuel.  It is not a consequence of ordinary weak Zilber--Pink:
without a height, Galois-orbit, or multiplicity hypothesis, an analytic
curve may pass through one prescribed algebraic parameter point.

For the translation family, (7.1) would force `C` into a torus coset;
Note 281 and Baker's theorem would then exclude the minimal counterexample.
Thus (7.1), with a verifiable arithmetic hypothesis replacing its false
unrestricted form, is the precise bridge still sought.

## Sources

- Ax's differential Schanuel theorem / functional Ax--Schanuel for tori.
- Standard expected-dimension and implicit-function calculations.
- Notes 281, 284, and 296 for finite stabilizer, logarithmic Gauss
  variation, and the rank-three counterexample curve.
