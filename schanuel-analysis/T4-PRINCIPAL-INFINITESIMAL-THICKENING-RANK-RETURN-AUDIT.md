# T4 principal infinitesimal thickening: rank and return audit

Date: 2026-11-27

## 1. Verdict

For a principal nonzerodivisor `f`, the theta-style rank growth on the honest
infinitesimal thickening is algebraically real.  The exact filtration

```text
S/(f^h) -> S/(f^(h-1)) -> ... -> S/(f)
```

has associated-graded layers

```text
(f^k)/(f^(k+1)) isomorphic to S/(f),       0<=k<h.   (1.1)
```

Thus a depth-`h` thickening has `h` copies of the base hypersurface section,
up to finite degree-window boundaries.  This supplies the module-theoretic
source of the rank law required by `ActualThetaJetEndpointRank`.

It does not prove return to the original endpoint.  The projection

```text
pi_h:S/(f^h) -> S/(f)                                (1.2)
```

has only the original base rank; every added layer belongs to its kernel.
The elementary dimension argument can therefore place all newly forced
Roy-small directions in `ker(pi_h)`.  Counting the thickened rank as original
endpoint survival would silently replace the relation certificate by a new
nilpotent certificate.

For a monic normal coordinate relation of degree `d`, a coefficient box with
tangential cutoff `D0` and normal cutoff `D1` maps to `S/(f^h)` with rank at
least

```text
(D0+1) min(D1+1,h d).                                (1.3)
```

If `hd>D1`, no nonzero multiple of `f^h` lies in the box, so the quotient map
on that box is injective.  This makes thickened survival easier, not returned
survival: the additional information is exactly what (1.2) discards.

```text
PRINCIPAL_THICKENING_GRADED_H_COPY_THEOREM: PROVED
MONIC_BOX_RANK_LOWER_BOUND: PROVED
OVERTHICKENED_BOX_MAP_INJECTIVE: PROVED
THICKENED_ENDPOINT_RANK_GROWTH: PROVED_IN_PRINCIPAL_MODEL
THICKENED_SURVIVAL_IMPLIES_ORIGINAL_SURVIVAL: FALSE
EXTRA_THETA_LAYERS_LIE_IN_RELATIVE_CONORMAL_KERNEL: TRUE
HIGHER_INFINITESIMAL_CONORMAL_RETURN: OPEN
ACTUAL_ARBITRARY_RELATION_FOUR_FACE_IDENTIFICATION: OPEN
ROY_SMALL_WEIGHTED_EXTERIOR_RETURN: OPEN
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not used, cited or mined.

## 2. Exact filtration theorem

Let `S` be a domain and `0!=f in S`.  Multiplication by `f^k` gives

```text
S/(f) -> (f^k)/(f^(k+1)),     a mod f |-> a f^k mod f^(k+1).
```

It is surjective by definition.  If `a f^k` belongs to `(f^(k+1))`, then
`a f^k=b f^(k+1)`; cancellation in the domain gives `a=bf`, proving
injectivity.  Hence (1.1) holds integrally, not merely over a fraction field.
The short exact sequences

```text
0 -> (f^(h-1))/(f^h) -> S/(f^h) -> S/(f^(h-1)) -> 0 (2.1)
```

then give `h` base layers.  For a regular sequence the analogous associated
graded object is `Sym_(S/I)(I/I^2)`, but the present theorem deliberately
claims only the principal nonzerodivisor case.

## 3. Exact finite-box rank

Take `S=Z[X,Y]` and let `f` be monic of `Y`-degree `d`.  Then `f^h` is monic
of `Y`-degree `hd`, so division by `f^h` makes `S/(f^h)` a free `Z[X]`-module
with basis

```text
1,Y,...,Y^(hd-1).                                    (3.1)
```

The box spanned by `X^iY^j`, `0<=i<=D0`, `0<=j<=D1`, contains the independent
subset with `j<min(D1+1,hd)`, proving (1.3).  If `D1<hd`, every polynomial in
the box has `Y`-degree below the leading degree of every nonzero multiple of
`f^h`; hence the whole box injects.

With `D0=N^(t0+o(1))`, `D1=N^(t1+o(1))` and
`h=N^(rho+o(1))`, fixed `d` gives the rank exponent

```text
t0+min(t1,rho).                                      (3.2)
```

For the current tuple `(t0,t1,rho)=(6/5,3/5,33/50)`, this is `9/5`, which
exceeds the short-codimension exponent `17/10`.  Thus the principal
thickening really does remove the raw dimension obstruction even though the
normal coefficient cutoff saturates before all `h` layers are populated.

## 4. The return obstruction

The rank of (1.2) on the same box is only the rank of reduction modulo `f`,
with exponent `t0` in the curve model.  Its kernel contains all positive
filtration layers.  Therefore

```text
rank Q_h > C
```

forces small vectors to survive in `S/(f^h)`, but gives no lower bound for
their images in `S/(f)`.  This is the same sharp dimension obstruction one
level later.

A useful theta migration must consume or return the relative exterior class,
not merely project it away.  The required theorem is
`HigherInfinitesimalConormalReturn`:

1. identify the literal production/conormal/four-face endpoint with the
   filtered thickening through depth `h`;
2. produce primitive prefix minors on its associated graded;
3. attach the same independent Roy-small inputs to the positive levels;
4. give a Smith/exterior long-exact-sequence identity charging the conormal
   layers once;
5. compare the filtered weighted Gram with the actual T2/Gamma-square form;
6. leave a nonzero integer after return rather than discarding the nilpotent
   layers under (1.2).

`FirstInfinitesimalConormalReturn` is its `h=2` base case.  The all-depth
version, not the formal graph, is the exact analogue of the RH multilevel
theta return.

## 5. Reproduction

Run:

```powershell
python computations/check_t4_principal_infinitesimal_thickening_rank_return.py
```

The checker verifies the finite-box quotient ranks for several monic
relations and powers, the `h`-layer filtration dimensions, injectivity beyond
the normal cutoff, and an exact example where every extra thickened direction
dies under return to `S/(f)`.
