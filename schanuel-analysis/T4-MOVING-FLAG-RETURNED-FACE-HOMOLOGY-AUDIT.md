# T4 moving flag returned-face homology and augmentation audit

Date: 2026-11-27

## 1. Verdict

There is an exact returned-face cancellation on the restricted monic
Roy--Hasse flag, but only after the moving thickening is kept in its natural
moving `f_t`-frame.  Let

```text
S=R[U],                 f in S monic,
f_t=f(U+t),             A_H=S/(f^H),
A_H(t)=R[t,U]/(t^(m+1),f_t^H),
W_a=sum_(0<=h<a) f^h R, W_a(t)=sum_(0<=h<a) f_t^h R.       (1.1)
```

Translation and coefficient readout give a based commuting square

```text
                 tau_t
W_a tensor T_m -----------> W_a(t)
     |                         |
   pi_0                      pi_t
     |                         |
     v                         v
 R^a tensor T_m --------id--> R^a tensor T_m,              (1.2)

pi_0(sum f^h q_h)=(q_0,...,q_(a-1)),
pi_t(sum f_t^h q_h)=(q_0,...,q_(a-1)).
```

Both vertical maps are primitive based isomorphisms onto their images,
`tau_(-t)` is the inverse horizontal arrow, and all four maps preserve every
leading prefix.  Hence the returned operator in coefficient coordinates is
literally zero:

```text
pi_t tau_t-pi_0=0,       pi_0 tau_(-t)-pi_t=0.             (1.3)
```

The primitive constant is `f^0`, so it is fixed.  For the Roy flag

```text
Theta_a(P)=sum_(h<a) f^h (D^hP)(V,3),                      (1.4)
```

the bottom of (1.2) is exactly the vector-valued Roy readout

```text
pi_0 Theta_a(P)=((D^hP)(V,3))_(0<=h<a).                   (1.5)
```

Thus clauses 3--4 of `TotalizedMonicMovingRoyFlag` close on the restricted
principal symbol **in the moving frame**.  This does not identify (1.2) with
the literal production/four-face endpoint.

There is a strict no-go for replacing the moving frame by the old static
endpoint while retaining the same fixed-point scalar augmentation.  At a
relation point `x=(u_0,v_0)` with `f(x)=0`, the first ambient translation
coefficient acts on the conormal graded flag by

```text
N_x([f^h])=h f_U(x)[f^(h-1)].                              (1.6)
```

For `f=U^2-V` and `x=(3,9)`, this is

```text
N_x([f^h])=6h[f^(h-1)].                                   (1.7)
```

In particular the first returned face sends `[f]` to `6[1]`.  Its
projection to the primitive constant/evaluated surviving endpoint is
nonzero.  The existing split four-face factor cannot kill it, since that
factor retracts to its constant face.  Therefore the ambient static
returned-face block does not satisfy clause 3.

The scalar augmentation does commute after moving the evaluation section:

```text
epsilon_0(g)=g(u_0,v_0),
epsilon_t(g)=g(u_0-t,v_0),
epsilon_t tau_t=epsilon_0.                                (1.8)
```

It fixes the constant and is a genuine quotient augmentation because
`f_t(u_0-t,v_0)=0`.  By contrast, fixed-point evaluation gives
`epsilon_0 tau_t(g)=g(u_0+t,v_0)` and is not a commuting augmentation.  It
does not even descend through `S[t]/(f_t)` in a non-tangent direction.

Finally, (1.8) kills every positive conormal layer.  It is compatible with
the flag but cannot replace the vector readout (1.5) as the high-rank
consumer.  The two maps have distinct types and must both remain in the
eventual endpoint.

```text
MOVING_FLAG_COEFFICIENT_DIAGRAM_COMMUTES: PROVED
MOVING_FLAG_RETURNED_COEFFICIENT_OPERATOR: 0
MOVING_FLAG_PRIMITIVE_CONSTANT_FIXED: PROVED
VECTOR_ROY_READOUT_PRESERVED: PROVED
CO_MOVING_SCALAR_AUGMENTATION_COMMUTES: PROVED
FIXED_POINT_SCALAR_AUGMENTATION_COMMUTES: FALSE
STATIC_AMBIENT_RETURNED_FACE_HOMOLOGY_PROJECTION_ZERO: FALSE
PARABOLA_FIRST_CONSTANT_PROJECTION: 6
SPLIT_FOUR_FACE_KILLS_STATIC_OBSTRUCTION: FALSE
CLAUSES_3_4_ON_RESTRICTED_MOVING_FLAG: PROVED
LITERAL_Q_T4_RETURNED_FACE_IDENTIFICATION: OPEN
TOTALIZED_MONIC_MOVING_ROY_FLAG: OPEN
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not used, cited, or mined.

## 2. Based moving-frame theorem

Because `f` is monic in `U`, the powers

```text
1,f,...,f^(H-1)                                           (2.1)
```

are a primitive triangular family in `A_H`.  The same proof over `R[t]`
applies to `f_t`, which is again monic.  Translation sends the `h`-th vector
of (2.1) to the `h`-th moving vector.  Its matrix between these two displayed
bases is the identity, not a Vandermonde matrix and not a cleared rational
matrix.  This proves (1.2) over the original localized coefficient ring and
at every `t`-prefix simultaneously.

Write `i_0,i_t` for the two flag inclusions.  The actual based identities are

```text
tau_t i_0=i_t,
tau_(-t)i_t=i_0,
pi_t tau_t i_0=id,
pi_0 tau_(-t)i_t=id.                                      (2.2)
```

Consequently the mapping-cylinder returned class of the moving comparison
has zero coefficient projection before passing to homology.  It therefore
has zero projection on every quotient or homology functor built from this
restricted coefficient flag.  No null-homotopy denominator is needed.

This is stronger than merely checking a finite matrix rank, but narrower
than the candidate theorem: it uses the moving frame as part of the object.
An actual `q_T4` supplier must show that its returned-face basis is (2.2), or
provide an explicit based comparison to it.

## 3. Static-frame obstruction

Differentiate `f_t^h=f(U+t)^h` at `t=0`:

```text
partial_t f_t^h|_(t=0)=h f^(h-1) f_U.                    (3.1)
```

Modulo the conormal filtration this is (1.6).  Evaluating the coefficient on
the relation section gives the weighted shift matrix

```text
N_x=
[0  f_U(x)       0          ...]
[0     0      2f_U(x)       ...]
[0     0          0      3f_U(x)]
[...                                  ].                 (3.2)
```

When `f_U(x)` is nonzero, `rank N_x=H-1`.  In particular its constant-row
projection is nonzero.  This is exactly the non-tangent term which appeared
as `-6` under the opposite translation/sign convention in the earlier graph
and Hasse audits.

Equation (3.2) also explains why the obstruction disappears in (1.2): the
moving frame differentiates the basis vectors `f_t^h` along with the
polynomial.  The corresponding connection subtracts (3.2).  Calling this a
static null-homotopy without including that basis motion would omit the term
which performs the cancellation.

Tensoring with the current split four-face complex cannot change the
conclusion.  If `e i=1` is its constant-face retraction, the constant-face
restriction of the tensor returned operator is still `N_x`.  A genuinely
non-product four-face coupling could cancel it, but no such literal coupling
is emitted by the current endpoint.

## 4. Augmentations and the Roy readout

There are three different maps.

1. `pi_t` is a vector-valued based coefficient readout.  It retains all
   `a` Roy--Hasse rows and proves (1.5).
2. `epsilon_t` is the scalar co-moving relation augmentation (1.8).  It
   retains only the zeroth conormal coefficient.
3. fixed-point evaluation on the moving target is not compatible with
   translation.  On `g=U` its two paths differ by `t`.

For a finite quotient by `f_t^H`, fixed-point substitution may accidentally
factor modulo `t^(m+1)` when `H>=m+1`, because `f_t(x)^H` then has sufficiently
high `t`-order.  This cutoff accident does not make the diagram commute and
does not descend through the underlying relation quotient `f_t`.  It cannot
serve as the all-prefix augmentation required by the candidate theorem.

On the restricted flag,

```text
epsilon_t(sum f_t^h q_h)=q_0(v_0).                      (4.1)
```

Thus the primitive constant and ordinary Roy evaluation are compatible with
the moving square, while the high-rank determinant remains in `pi_t`.  Any
future literal endpoint must preserve both maps rather than conflating them.

## 5. Consequence for the candidate theorem

The exact refinement of clauses 3--4 is now:

> **RestrictedMovingReturnedFace.**  After the one monic localization, the
> restricted principal Roy flag admits the based moving comparison (2.2),
> whose returned coefficient class is zero, whose vector Roy readout is
> unchanged, and whose co-moving scalar augmentation fixes the primitive
> constant.

To promote this to `TotalizedMonicMovingRoyFlag`, one still must emit a based
comparison

```text
literal residual q_T4 endpoint  <---->  moving f_t-frame              (5.1)
```

which intertwines the complete production differential, every conormal and
four-face role, `pi_t`, and `epsilon_t`.  If (5.1) uses the static ambient
returned block, (3.2) is a strict obstruction; it must include the moving
connection or a new non-product face coupling that cancels (3.2).  The
currently emitted split endpoint has `C=0` and supplies neither mechanism.

Therefore clauses 3--4 are no longer algebraically mysterious on the
principal flag, but they remain open for literal `q_T4`.  Clauses 1--2 and
5--6 are unaffected, and neither Gate I nor Schanuel's conjecture is closed.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_moving_flag_returned_face_homology.py
```

The checker verifies the moving and inverse maps, coefficient-readout
commutation, the co-moving scalar augmentation, fixed-point failure, the
rank-`H-1` static conormal shift, the value `6` on the primitive constant,
and persistence under a split-face retract.
