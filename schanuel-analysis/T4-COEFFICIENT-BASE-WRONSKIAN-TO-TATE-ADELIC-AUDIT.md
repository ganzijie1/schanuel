# Coefficient-base Wronskian to Tate-line adelic audit

Date: 2026-11-27

## Verdict

The coefficient-base identity

```text
det M_raw(V)=det G_Rees(V) (product_(j=0)^(H-1) j!) q(V,3)^H
```

is valid over a localization of `Z[V]`, and its complex evaluation at
`V=log 3` is the required Roy Wronskian.  It does **not** define a rational
section of the Tate line

```text
det(TSym^h H^1(E)(2)) = Q(3h(h+1)/2).
```

The obstruction occurs before any height estimate:

1. `V=log 3` is a transcendental complex point, not a `Q`-rational or
   number-field point of the coefficient base.  The image `Z[log 3]` is not
   an order in a number field and has no number-field set of places.
2. Replacing `log 3` separately by `log_p(3)` does not repair this.  Those
   are realization-dependent periods, not the completions of one rational
   scalar.
3. At `p=3`, the standard Iwasawa branch has `log_3(3)=0`; the missing local
   coordinate is `ord_3(3)=1`, represented by semistable monodromy.  A
   one-coordinate substitution `V -> log_3(3)` discards it.
4. A Tate line has a rational generator, Betti period `(2 pi i)^n`, and
   de Rham period `t_p^n` in `B_dR`.  Neither `log_p(3)` nor
   `q(log_p(3),3)^H` is that generator or Tate comparison period.

Consequently the direct coefficient-base-to-Tate relabelling is impossible.
The only viable motivic route is to pass through the complete Kummer
1-motive

```text
M(3)=[Z -> G_m],       1 |-> 3,
```

retain both its logarithmic and valuation/Tate coordinates at every place,
lift the actual Roy determinant to a morphism in a tensor construction of
`M(3)`, and prove that a specified pure-Tate projection is the same rational
section as the eta/`TSym` determinant.  No such lift or projection is
currently constructed.

```text
COEFFICIENT_WRONSKIAN_OVER_Z[V]:                 PROVED
COMPLEX_SPECIALIZATION_V_EQ_LOG3:                ANALYTIC ONLY
COMMON_Q_RATIONAL_SPECIALIZATION:                IMPOSSIBLE
PLACEWISE_V_EQ_LOG_P_3_IS_SAME_RATIONAL_SECTION: FALSE
STANDARD_P3_LOG_COORDINATE:                      log_3(3)=0
P3_VALUATION_MONODROMY_COORDINATE:               ord_3(3)=1
Z[V]_SPECIALIZED_LATTICE_IS_ADELIC_TATE_LINE:    FALSE
KUMMER_MOTIVE_PERIOD_OWNER:                      AVAILABLE
ROY_POLYNOMIAL_AS_MOTIVIC_MORPHISM:              OPEN
PURE_TATE_PROJECTION_AND_SAME_SECTION:            OPEN
I21_GEOMETRIC_NORM:                              1029
INTERSECTIONS_(p,t=0):                           OPEN
SCHANUEL_PROVED:                                 FALSE
```

## 1. Why there is no common rational specialization

A rational specialization of `A^1_Q=Spec Q[V]` is determined by a number
`v in Q`.  If its complex realization were the required point, then
`v=log 3`.  This is impossible: `log 3` is transcendental by the
Hermite--Lindemann theorem.  More generally, it is not an algebraic point,
so adjoining its coordinate does not produce a number field.

One may keep `Q(V)` as a function field and use its divisorial places.  But
then `V` remains a formal rational function.  The chosen complex embedding
`V -> log 3` is a transcendental comparison point, not one of those
divisorial places.  A product formula on `Q(V)` therefore does not turn the
small value at `log 3` into a finite-place divisor bound.

This already rules out treating the finite free truncations
`Z[V]_(degree < d)` as an adelic lattice after evaluation.  They are honest
coefficient lattices before evaluation; their complex images are not the
localizations of a number-field lattice.

## 2. What placewise p-adic logarithms do and do not give

Fix the standard branch `log_p(p)=0`.  For `p != 3`, write the unit `3` as
its Teichmuller factor times a principal unit.  Then

```text
log_p(3) is in p Z_p,                p odd, p != 3,
log_2(3) is in 4 Z_2,
log_3(3)=0.
```

The nonzero values are nonunits at infinitely many primes.  Hence the tuple
`(log_p(3))_p` is an additive finite adele, but not an idele and not the
diagonal image of a nonzero rational number.  There is no multiplicative
product formula for this tuple that can replace the product formula for one
rational section.

Branch dependence is concentrated exactly where it matters.  A continuous
logarithm branch on `Q_p^x` has the form

```text
log_(p,c)(x)=log_p(<unit(x)>)+ord_p(x)c.
```

Thus `log_(3,c)(3)=c` is arbitrary.  Choosing `c=0` is standard, but it does
not make the value canonical motivic data by itself; the branch-independent
local datum at `3` is the valuation/monodromy coordinate `ord_3(3)=1`.

The failure is visible without any sophisticated example.  Take the legal
coefficient-base factor `q(V,3)=V`.  Its complex value at `log 3` is nonzero,
whereas its standard 3-adic value is zero.  A nonzero vector in a
one-dimensional `Q`-space cannot become zero after extension to `Q_3`.
Therefore no universal comparison sending coefficient evaluation to a
single rational line section can exist.

For a particular Roy polynomial it may happen that `q(0,3) != 0`.  That
avoids this one zero but does not solve the type problem: the values at the
different places still come from different period evaluations, not from
one rational scalar, and their local norms have not been identified with
the eta/`TSym` Tate norms.

## 3. Tate periods are not p-adic logarithms

For `Lambda=Q(n)`, a rational basis `e_n` gives standard integral bases
`Z_p(n)` at finite places.  Comparison sends it to the Betti period
`(2 pi i)^n` at infinity and to `t_p^n` in `B_dR` p-adically.  The finite
model norm of `e_n` is one at almost every prime.

By contrast, `log 3` is an extension period of `M(3)`, defined modulo the
Tate period at infinity.  Its p-adic realizations are extension coordinates
and, at `p=3`, must be supplemented by monodromy.  They are not periods of a
pure Tate generator.  Raising a logarithm to a power does not change this:
it produces a period in a tensor construction of a mixed object, not a
canonical section of `Q(n)`.

There is also a branch test.  Changing the complex path replaces

```text
L=log 3  by  L+2 pi i k.
```

An arbitrary polynomial `q(L,3)^H` acquires lower binomial terms under this
translation.  A pure Tate period has a fixed homogeneous transformation
law.  Thus a polynomial Wronskian value cannot be projected to a Tate line
solely from its numerical formula.  The projection must be induced by a
motivic tensor morphism and must include all lower-weight terms.

## 4. Narrow viable comparison contract

The Kummer motive supplies the correct common owner:

```text
complex:  chosen log(3) modulo 2 pi i;
p != 3:   log_p(3) in the de Rham comparison;
p = 3:    log_3(3) together with ord_3(3) and semistable monodromy;
finite:   the Kummer class and divisor of 3;
Tate:     the common Q(1) subquotient.
```

A valid repair must construct

```text
MotivicCoefficientWronskianComparison(N):
  source_Q       = a tensor/determinant construction on M(3) and the
                   actual Roy/Rees endpoint;
  section_Q      = a nonzero rational section fixed before taking periods;
  tate_projection= a Q-morphism source_Q -> Q(3h(h+1)/2);
  complex_period = the literal ordinary Roy Wronskian, including factorial;
  p_period       = its log/crystalline or semistable realization;
  finite_lattice = the same TSym/Tate lattice including every local index;
  branch_change  = absorbed by the full period matrix, not by changing s_Q;
  product_formula= applied only to the resulting s_Q.
```

The present arbitrary polynomial `P_N(Z,W)` and its coefficient-base
Wronskian do not define `tate_projection`.  Producing it would be genuinely
new motivic information, not a choice of local logarithm branches.

## 5. I21 and two-dimensional bad intersections

The geometric `t`-adic `I_21` calculation remains valid and independent of
this no-go:

```text
N_V(b)=21a,       [N(e_0)]=+/-7[b],
q_I21=21*7^2=1029.
```

It fixes one positive local norm of the eta extension.  It does not identify
the coefficient Wronskian with the eta Tate section and cannot supply the
missing Kummer coordinate at `p=3`.

At the generic vertical divisors `p=2,3,7`, the previously computed mixed
monodromy is zero.  The intersections `(p,t=0)` are different two-dimensional
local objects.  At `p=3` in particular, the ramified Kummer coordinate of
`3`, the `I_21` cusp monodromy and divided-power/Nygaard lattices meet.  A
codimension-one zero plus the geometric value `1029` does not determine the
integral log-syntomic lattice or its induced determinant index.  Those
intersection indices remain required even after a motivic Tate projection
is found.

## 6. Reproduction

Run

```text
python computations/check_t4_coefficient_base_wronskian_to_tate_adelic.py
```

The checker verifies the branch law, the `q(V)=V` specialization
counterexample, failure of pure-Tate translation for a generic polynomial,
the Tate exponent, and the independent `I_21` primitive norm.

