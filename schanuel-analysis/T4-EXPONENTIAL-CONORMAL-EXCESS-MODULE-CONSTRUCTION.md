# Exponential conormal excess module

Date: 2026-11-29

## 0. Verdict

A hypothetical essential Schanuel counterexample carries a canonical
positive-rank algebraic module which is absent in the equality case.  It is
the part of the relation conormal module invisible to first derivatives along
the exponential leaf.

Let

```text
R=Q[X_1,...,X_ell,Y_1^+-,...,Y_ell^+-],
q=I_Q(y,exp(y)),                  A=R/q,
d=dim A=trdeg_Q Q(y,exp(y)),
D_j=partial_Xj+Y_j partial_Yj.
```

The derivations define an `A`-linear map

```text
delta_D:q/q^2 -> A^ell,
[g] |-> (D_1g,...,D_ell g) mod q.                    (0.1)
```

For a Khovanskii certificate `F_1,...,F_ell in q`, its matrix on the classes
`[F_i]` is the exponential Jacobian.  Localizing at its determinant `J`
makes (0.1) split surjective.  Define

```text
C_exp=ker(delta_D)_J.                                (0.2)
```

At every regular point of the relation variety in the Khovanskii open set,

```text
rank C_exp = ht(q)-ell = ell-d.                      (0.3)
```

Thus `rank C_exp>0` is exactly the transcendence-dimension defect required by
a Schanuel counterexample after the essential/ecl reduction.  This is the
first constructed module in the current T4 route whose positive rank uses the
counterexample inequality rather than merely the existence of Roy-small
polynomials.

```text
EXPONENTIAL CONORMAL MAP delta_D:                    CONSTRUCTED
KHOVANSKII CERTIFICATE SPLITS delta_D:               PROVED ON D(J)
EXPONENTIAL CONORMAL EXCESS C_exp:                   CONSTRUCTED
RANK C_exp:                                          ell-d
POSITIVE RANK UNDER SCHANUEL FAILURE:                 PROVED
ADELIC HEIGHT / INTEGRAL LATTICE OF C_exp:            OPEN
COUPLING TO LITERAL A_fin OWNER:                      OPEN
SCHANUEL PROVED:                                      FALSE
```

## 1. Well-definedness

For `g in q`, each `D_jg mod q` lies in `A`.  If `g` is changed by an element
of `q^2`, write that element as a sum of products `ab` with `a,b in q`.
Leibniz gives

```text
D_j(ab)=(D_ja)b+a(D_jb) in q,
```

so its image in `A` is zero.  Therefore (0.1) is well defined.  It is
`A`-linear because the correction term `(D_ja)g` vanishes modulo `q`.

Let

```text
i:A^ell -> q/q^2,                 e_i |-> [F_i].
```

Then `delta_D i` is the transpose of the Khovanskii matrix, up to the fixed
row/column convention.  After inverting `J`, it is an isomorphism.  Hence `i`
is a split injection and `delta_D` is a split surjection.  An explicit
projection onto (0.2) is

```text
Pi_D=1-i(delta_D i)^(-1)delta_D.                     (1.1)
```

It satisfies `Pi_D^2=Pi_D` and `delta_D Pi_D=0`.

## 2. Rank equals the Schanuel defect

On the regular locus of `V(q)`, the conormal module `q/q^2` has rank
`ht(q)`.  Since `R` has dimension `2ell` and `A` has dimension `d`,

```text
ht(q)=2ell-d.
```

The split certificate summand has rank `ell`, so (0.3) follows.  For the
essential tuple, `y_1,...,y_ell` are Q-linearly independent.  Schanuel failure
means `d<ell`, hence

```text
rank C_exp=ell-d >=1.                                (2.1)
```

If `d=ell`, the module has rank zero generically.  This sharply differs from
the completed Hasse branch selector, which exists unconditionally for every
certified exponential tuple and therefore cannot by itself encode failure.

The construction also explains why the certificate equations must not be
counted as `ell` independent algebraic cuts on the relation variety: they
already vanish there and form the split leaf-normal summand of `q/q^2`.
Only `C_exp` measures relations beyond that summand.

## 3. A model calculation

Take the prime relation ideal

```text
q=(Y_1-2, Y_2-3, X_1X_2-1)
```

in a four-dimensional ambient torus chart.  Put

```text
F_1=Y_1-2,                  F_2=Y_2-3,
G=X_1X_2-1.
```

On the conormal basis `[F_1],[F_2],[G]`, the matrix of `delta_D` is

```text
[ 2  0  X_2 ]
[ 0  3  X_1 ].
```

The certificate minor is `6`, and the horizontal class

```text
[G]-(X_2/2)[F_1]-(X_1/3)[F_2]                       (3.1)
```

lies in `C_exp`.  Here `d=1`, so (0.3) gives rank one.  This model is used
only to verify the commutative-algebra construction; it is not asserted to be
an actual logarithmic counterexample.

## 4. Relation to multilevel theta multiplicity

If `e=rank C_exp`, then the truncated symmetric algebra has generic rank

```text
rank Sym^(<=T)(C_exp)=binom(T+e,e).                  (4.1)
```

This provides a precise candidate for the user's multilevel-theta
multiplicity principle.  The Khovanskii Hasse coordinates handle displacement
along the exponential leaf; symmetric or divided powers of `C_exp` record
independent transverse relation directions.  Unlike duplicating the
Khovanskii Jacobian in every Hasse monomial, (4.1) counts only the genuine
Schanuel defect directions.

Formula (4.1) is a rank statement, not yet a Diophantine inequality.  To use
it in the Roy/T4 contradiction one must still construct:

1. a saturated integral model of `C_exp` with controlled denominators and
   Fitting ideals;
2. a finite-window divided-power or Rees realization compatible with the
   Hasse--Koszul collar;
3. a map from its determinant or Fitting line to the literal selected
   `A_fin` owner;
4. an Archimedean realization whose smallness follows from the same Roy
   auxiliary data, followed by a subcritical height estimate.

The fixed counterexample and fixed certificate allow constants depending on
`q`, `F`, and `J`; growth in `T` and the Roy scale still has to be bounded.

There is, however, an exact favorable bound for the localization part of
that growth.  The projector (1.1) uses `J^(-1)`.  On symmetric degree `k`,
clearing the denominators introduced by this fixed projector costs at most
`J^k` per basis vector.  For all degrees at most `K`, the total exponent is

```text
S_e(K)=sum_(k=0)^K k binom(e+k-1,k)
      =e binom(K+e,e+1).                              (4.2)
```

To obtain at least `r` multiplier directions, choose the least `K` with

```text
R_e(K)=binom(K+e,e)>=r.
```

For fixed positive defect `e`, this gives

```text
K=O_e(r^(1/e)),
S_e(K)=O_e(r^(1+1/e))<=O_e(r^2).                     (4.3)
```

At the active scale `r=N^(3/5+o(1))`, the worst fixed-certificate
localization cost in (4.3) is `N^(6/5+o(1))`, strictly below the owner scale
`nU=N^(39/20+o(1))`.  Thus the conormal multiplier route is not ruled out by
capacity or by repeated powers of the fixed Khovanskii denominator.  This
does not include the height of a future Roy-coupling map, its saturation
index, its halo, or its analytic Gram anomaly; those remain the substantive
unknowns.

## 5. Corrected relation-conditioned endpoint

The open theorem can now be typed more tightly.  A valid
`RelationConditionedExponentialExcessDegree` should not be built from the
rank-one local algebra `A_J[[H]]/(G)`.  It should be built from a finite
window realization of

```text
Sym^(<=T)(C_exp)
```

or an equivalent derived conormal/Fitting complex, coupled to the relative
Hasse boundary.  Nonvanishing and rank then use (2.1), while the certificate
supplies the splitting (1.1).  This prevents the corrected theorem from
silently becoming an unconditional statement about every exponential tuple.

## 6. Reproduction

Run

```powershell
python schanuel-analysis/computations/check_t4_exponential_conormal_excess_module.py
```

The checker verifies the split conormal matrix, the idempotent horizontal
projection, the rank-one excess model, the symmetric multiplicity formula,
the denominator-weight identity (4.2), and the active exponent comparison
using exact symbolic arithmetic.
