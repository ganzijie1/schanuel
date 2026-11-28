# T4 dual-conormal production-Hasse cocycle audit

Date: 2026-11-27

## 1. Verdict

The missing dual equation can be solved exactly after adjoining one specific
conormal graph summand.  Let `f` be a hypersurface relation, let `x` be a
point with `f(x)=0`, and write

```text
f_i=partial_U^[i] f(x),
M_f[r,b]=f_(r-b)  (b<=r),                              (1.1)
```

for multiplication by `f` on divided `U`-Hasse jets through order `h`.
The bare positive Hasse covector `e_k` has defect

```text
e_k M_f=(f_k,f_(k-1),...,f_1,0,...,0).                (1.2)
```

It is therefore not a cocycle unless every indicated normal derivative
vanishes.  More generally, suppose an endpoint supplies a degree-zero
conormal block `C:L -> J_h(source)`.  A completion `(e_k,q_k)` exists if and
only if

```text
q_k C=-e_k M_f.                                      (1.3a)
```

Thus the intrinsic obstruction is the literal cokernel class

```text
omega_k=[e_k M_f] in coker(L^* --C^*--> J_h(source)^*). (1.3b)
```

This criterion is necessary and sufficient over `Z`, over `Q`, and after
any specified localization.  Adjoin now the prefix-compatible graph-conormal
differential

```text
d_f = [ M_f ] : J_h(source) -> J_h(ambient) + J_h(conormal).
      [  I  ]                                               (1.3)
```

Then the rows

```text
H_k=(e_k,-e_k M_f),             0<=k<=h,               (1.4)
```

satisfy `H_k d_f=0` identically, restrict literally to
`lambda_3 partial_U^[k]` on the production packet, and are nested under every
leading-prefix inclusion.  Stacking the rows gives the universal identity

```text
[I  -M_f] [M_f;I]=0.                                  (1.5)
```

This is an all-order positive construction, not merely a finite experiment.
It also identifies exactly what is absent from the current actual endpoint:
the identity conormal arrow in (1.3), or an actual labelled arrow with the
same row image.  Existing primal conormal square-zero and the split
four-face tensor do not emit this arrow.

```text
BARE_POSITIVE_HASSE_COCYCLE: FALSE
MINIMAL_PARABOLA_OBSTRUCTION_CLASS: -6 e_0
GRAPH_CONORMAL_DUAL_COCYCLES: PROVED_ALL_ORDER
SPLIT_FOUR_FACE_EXTENSION_AFTER_GRAPH_COMPLETION: PROVED
EXISTING_SPLIT_FOUR_FACE_HIDDEN_CORRECTION: IMPOSSIBLE
DECLARED_ROY_LEFT_ROW_EXPANSION: IMPOSSIBLE_IN_LITERAL_ENDPOINT
MIXED_EXCHANGE_RIGHT_ACTION: PROVED_NOT_A_LEFT_ROW_EXPANSION
CONDITIONAL_COEFFICIENT_BUDGET: SUBCRITICAL
ACTUAL_ENDPOINT_GRAPH_CONORMAL_ARROW: OPEN
SAME_OBJECT_ANALYTIC_ATTACHMENT: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not used, cited or mined.

## 2. The parabola and the minimal obstruction class

Take

```text
I=(V-U^2),              x=(3,9).
```

For divided differentiation in the production direction,

```text
(f_0,f_1,f_2,f_3,...)= (0,-6,-1,0,...).               (2.1)
```

At cutoff one,

```text
M_f=[ 0  0 ],          e_1 M_f=(-6,0).                (2.2)
    [ -6 0 ]
```

Thus the smallest positive row already defines a nonzero obstruction

```text
[e_1 M_f]=-6 e_0                                       (2.3)
```

in the cokernel of the available conormal dual arrow.  If no conormal arrow
is present, that cokernel is the whole source dual.  The class remains
nonzero over `Q`, so clearing denominators, saturation, or a better height
bound cannot remove it.  This is the requested minimal cohomological class.

The graph completion kills it with

```text
H_1=(e_1,6e_0).
```

For every `k>=2`, the only correction is

```text
H_k=(e_k,e_(k-2)+6e_(k-1)).                            (2.4)
```

Consequently the correction has uniformly bounded `l1` norm seven.  The
parabola itself creates no asymptotic height problem.

For a general fixed hypersurface, (1.4) is still integral whenever the
point and relation have integral divided Hasse coefficients.  Its correction
bandwidth is at most `deg_U(f)`, and its norm is bounded by the fixed relation
height.  For a relation varying with `N`, this conclusion must instead be
charged by the actual bound on `max_i |f_i|`; no uniform claim is made.

## 3. Four-face completion and a stronger no-go

Let `K_face` be any signed face complex with a constant-face augmentation
`epsilon` satisfying `epsilon d_face=0`.  Once (1.3) is present,

```text
H_k tensor epsilon                                      (3.1)
```

kills both parts of the tensor differential:

```text
(H_k tensor epsilon)(d_f tensor 1)=0,
(H_k tensor epsilon)(1 tensor d_face)=0.               (3.2)
```

Hence the dual cocycle extends through all split signed faces without a new
denominator.  Conversely, before adding the graph-conormal arrow, restriction
to the constant-face retract returns exactly the class (1.2).  Therefore the
four-face factor transports a solved conormal cocycle but does not solve the
conormal equation by itself.

For the complete split four-face complex currently used by T4, this is
stronger than a retract argument.  Its first differential

```text
d_face: K_1 -> K_0
```

has rank eight in the nine-dimensional `K_0`, and

```text
ker(d_face^*)=Z epsilon,                               (3.3)
```

where `epsilon` is the constant-face row.  In total degree zero the two
families of boundary columns are separate:

```text
d_Tot,1=[d_face tensor I, I tensor M_f].               (3.4)
```

Any total covector killing the first family is therefore forced to be
`epsilon tensor g`.  Prescribing its constant-face restriction to be `e_k`
forces `g=e_k`, after which its value on the second family is exactly
`epsilon tensor e_k M_f`.  Thus no choice of coefficients on the eight
nonconstant faces can cancel (1.2): those coefficients are already forced
to zero by the face boundary equations.  The existing split four-face has
no hidden graph-conormal correction, even over `Q`.

The checker verifies both the smallest split model
`Z -> Z^2`, `1 |-> (0,1)`, and the literal `9 <- 12 <- 4` four-face matrices.
For the latter it solves the full rational linear system with constant-face
restriction `e_1` and obtains the empty solution set.

## 4. Relation to the full production mixed exchange

Let `D_k` be target production-degree lowering, `A_i` source production-
degree lowering, `J_a` target ordinary-jet raising and `M_m` source-mode
multiplication.  The already proved identity is

```text
D_k Phi
 =sum_(i=0)^k J_(k-i) Phi A_i M_m^(k-i).               (4.1)
```

Postcompose with the zero-ordinary-jet row `lambda_3`.  Since
`lambda_3 J_a=0` for `a>0`, (4.1) becomes

```text
(lambda_3 D_k) Phi = lambda_3 Phi A_k.                 (4.2)
```

Thus mixed exchange gives an exact and useful interpretation of production
Hasse lowering: it is ordinary evaluation after a right action on the input.
It does **not** express `lambda_3 D_k` as a left linear combination of the
declared Roy orbit-derivation rows on the unchanged input.

This distinction is forced by support.  On target labels `(t,j,r)`,

```text
(lambda_3 D_k)[t,j,r]
 =binom(t,k)3^(t-k)  if (j,r)=(0,0),
 =0                  otherwise.                       (4.3)
```

The declared fixed-node ordinary rows have value `3^t` on one block
`r=a` and zero on every other ordinary block.  In any left combination,
restriction to `r=0` is therefore a constant multiple of `3^t`.  For
`k>0` and at least the degrees `t=k,k+1`, (4.3) is not such a multiple.
Hence

```text
lambda_3 D_k notin span_Q{epsilon_(3,0,a):a>=0}.       (4.4)
```

The conormal corrections in (1.4) do not change this obstruction, because
their ambient restriction is required to remain (4.3).  A successful Roy
attachment must therefore provide a nontrivial based comparison which moves
the right action `A_k` into a family of auxiliary inputs already covered by
the analytic theorem.  Literal row relabelling is impossible.

## 5. Quantitative boundary

The coefficient size is not the current obstruction.  The source operator
in (4.2) has coefficients `binom(s,k)` and one nonzero entry per source
column.  For production cutoff `q`,

```text
log ||A_k|| <= q log 2.                                (5.1)
```

At the present exponents

```text
q=N^(s0+o(1)),       s0=32/25 < u=27/20,              (5.2)
```

this is `o(N^u)`.  A fixed hypersurface adds only `O_f(1)` logarithmic
height, and the parabola correction is bounded by seven.  Therefore, **if**
the transformed inputs `A_k z` were proved to be the same Roy-small family
and **if** the actual endpoint emitted the graph-conormal arrow, the entire
coefficient conversion would be subcritical.

Those two premises are not established.  In particular, a right action on
a structural production vector is not automatically a left combination of
raw analytic rows, and the current Waldschmidt estimate is not stated for an
arbitrary family obtained by applying every `A_k` to the selected vectors.
The exact remaining analytic supplier is:

```text
ProductionHasseRoyAttachment:
  an augmented based map carrying A_k z_s to declared Roy-small inputs,
  compatible with the graph-conormal correction and all signed faces,
  with map and inverse of logarithmic norm o(N^u).
```

## 6. Consequence

There is no longer an algebraic mystery about the dual conormal equation.
Its canonical solution is (1.4), and the first missing class in the old
endpoint is (2.3).  But adjoining (1.3) as a formal `Cone(id)` would change
the actual same-object endpoint unless that arrow is derived from its
labelled relation/four-face incidence.  Such a formal acyclic enlargement
cannot be declared harmless before proving that its augmentation preserves
the selected determinant, the primitive constant, the weighted Gram object,
and the analytic rows.

Accordingly this audit supplies a precise construction target rather than
closing Gate I.  The next test is to locate (or rule out) the identity row
image of (1.3) inside the actual returned conormal roles and then build the
based Roy comparison required after (4.2).

## 7. Reproduction

Run

```powershell
python computations/check_t4_dual_conormal_production_hasse_cocycle.py
```

The checker verifies symbolic all-order graph cocycles through cutoff seven,
the exact parabola classes through cutoff seven, extension across a split
face factor, literal Roy-row nonmembership, the full mixed exchange followed
by `lambda_3`, and the stated coefficient bounds.
