# T4 six-term adjacent Wronskian--Common--Roy comparison audit

Date: 2026-11-27

## 0. Verdict

The proposed `AdjacentWronskianCommonRoyComparison` splits into two very
different statements.

First, after orientations are chosen, there is always an abstract based
isomorphism

```text
det(V_r) tensor det(V_(r-1))^(-1)  ~=  det(L_A) tensor det(L_B)^(-1).
                                                               (0.1)
```

Both sides are free lines.  This is tautological and contains no endpoint,
evaluation, Smith, or Roy-smallness information.

Second, requiring (0.1) to commute with the Wronskian evaluation and with
the actual constant-line certificate is not formal.  It asks for exactly
the missing primitive cofactor synthesis on the actual pair

```text
A=[B;c],              Q=ker_Z(B)/ker_Z(A),
im(Q -> Z*c)=a_N Z.                                      (0.2)
```

A single adjacent Wronskian chart cannot determine `a_N`.  Even with the
same saturated flag embedded in the same source and the same restriction of
`A` and `B` to that flag, changing columns outside the flag changes `a_N`.
The smallest example is

```text
B=[1 0 0],              c_m=[0 6 m].                    (0.3)
```

The first two columns give the same adjacent determinant `6` for every `m`,
while

```text
a_m=gcd(6,m),                                            (0.4)
```

which takes the values `6,1,2,3` for `m=0,1,2,3`.
Consequently no construction from the saturated Wronskian flag, its based
relative determinant line, and one cofactor evaluation can recover the
actual Common--Roy generator.

The exact replacement is smaller and already has a canonical algebraic
form.  If `rank B=s`, put

```text
g_B=Delta_s(B),       g_A=Delta_(s+1)(A),       a_N=g_A/g_B.   (0.5)
```

For every `(s+1)`-column chart `J`, let `x_J` be the signed vector of
`s`-minors of `B_J`.  Then

```text
B x_J=0,                c x_J=det(A_J),
y_J=x_J/g_B in ker_Z(B),
c y_J=det(A_J)/g_B in a_N Z.                           (0.6)
```

Moreover

```text
gcd_J(c y_J)=a_N.                                      (0.7)
```

Thus a Bezout combination of the **complete actual cofactor cover** gives a
primitive `y_N` with `B y_N=0` and `c y_N=a_N`.  The still-missing estimate
is a subcritical bound for such a combination in the actual Roy evaluation
norm.  This is precisely the fixed-Roy exterior anomaly / primitive-Pluecker
quotient problem; an adjacent Wronskian line does not reduce it further.

```text
ABSTRACT_BASED_RELATIVE_LINE_ISOMORPHISM:      TAUTOLOGICAL
EVALUATION_COMPATIBILITY_FROM_LINE_DATA:        FALSE
ONE_WRONSKIAN_CHART_DETERMINES_a_N:             FALSE
COMPLETE_ACTUAL_COFACTOR_COVER_DETERMINES_a_N:  PROVED
PRIMITIVE_BEZOUT_COFACTOR_SYNTHESIS:             PROVED EXISTENT
SUBCRITICAL_NORM_OF_THAT_SYNTHESIS:              OPEN / EXACT FREA TARGET
CURRENT_RAW_WRONSKIAN_TO_RELATION_CHAIN_MAP:      ABSENT
SCHANUEL_PROVED:                                 FALSE
```

## 1. Two relative lines which must not be conflated

Let

```text
V_(r-1)=<v_0,...,v_(r-2)> subset
V_r=<v_0,...,v_(r-1)>
```

be a saturated based flag.  Its relative determinant line has the primitive
generator

```text
omega_V=(v_0 wedge ... wedge v_(r-1))
          tensor (v_0 wedge ... wedge v_(r-2))^(-1).   (1.1)
```

For the multiplier flag

```text
q,Zq,...,Z^(r-1)q
```

and ordinary orbit derivatives, adjacent Wronskian evaluation gives

```text
ev_Wr(omega_V)=(r-1)! q(z_0),                          (1.2)
```

or `q(z_0)` with divided analytic rows.

The actual Common--Roy line is instead the homology line of the adjacent
complexes

```text
[S --A--> Z*c direct-sum W] -> [S --B--> W].          (1.3)
```

Its integral lattice is `Q` in (0.2), and its oriented primitive generator
evaluates to the positive integer `a_N`.  An oriented isomorphism between
the underlying free lines sends primitive generator to primitive generator,
but it does not imply

```text
(r-1)!q(z_0)=a_N.                                     (1.4)
```

Equation (1.4), or a version with an explicitly bounded cofactor multiplier,
is additional analytic and arithmetic content.  Forgetting the two
evaluation maps makes (0.1) vacuous; retaining them makes it the unresolved
certificate-shortness theorem.

There is also a variance obstruction in the currently emitted objects.  The
Wronskian flag consists of multiplier **columns** on which the analytic row
map has full rank.  The Common--Roy line is a quotient of `ker B`.  An
inclusion of the flag into the actual source induces a map

```text
V_r/V_(r-1) -> ker(B)/ker(A)                           (1.5)
```

only after proving that its last class is a boundary-kernel class modulo the
prefix.  Full-rank Wronskian evaluation does not prove this.  In the present
six-term construction the orbit derivation is additionally non-tangent to
the assumed relation, so no chain map from the raw Wronskian rows to the
arbitrary-relation endpoint has been emitted.

## 2. Strict information-theoretic no-go for one chart

Take the common source `S=Z^3`, boundary row

```text
B=[1 0 0],
```

and constant rows `c_m` from (0.3).  The prefix flag

```text
V_1=<e_1> subset V_2=<e_1,e_2>
```

is saturated, and both `B|V_2` and `A_m|V_2` are independent of `m`.  Its
augmented chart is

```text
det [[1,0],[0,6]]=6.                                  (2.1)
```

But the maximal minors of `A_m` are `6,m,0`, while the determinantal content
of `B` is one.  Hence (0.4) follows from the exact Smith--Pluecker formula.

This example keeps more than the abstract line fixed: it keeps the same
source, same saturated flag, same based restrictions of both adjacent maps,
and same cofactor evaluation on the flag.  Therefore adding the words
"same flag" and "based relative line" does not repair the loss of the
off-flag charts.  A comparison which sees the complete actual `A` and `B`
can of course compute `a_N`; but then the Wronskian chart has supplied no
replacement for the global adjacent computation.

## 3. Complete cofactor cover theorem

Assume for clarity that `B` has exactly `s` independent rows and that
`rank A=s+1`.  For a chart

```text
J={j_0<...<j_s},
```

define the cofactor vector supported on `J` by

```text
(x_J)_(j_k)=(-1)^(s+k) det(B_(J minus {j_k})).        (3.1)
```

Laplace expansion proves (0.6) before division.  Every `s`-minor of `B` is
divisible by `g_B`, so `y_J` is integral.  The Smith divisibility

```text
g_B | g_A                                             (3.2)
```

follows equally from the adjacent long exact sequence, or directly because
the image of `ker_Z B` under `c` is an integral ideal.  Finally the values
`c y_J` run through all maximal minors of `A` divided by `g_B`; their gcd is
exactly `g_A/g_B=a_N`.  Bezout therefore gives integers `u_J` such that

```text
y_N=sum_J u_J y_J,
B y_N=0,                 c y_N=a_N.                   (3.3)
```

This proves existence of the primitive cofactor synthesis without choosing
Smith bases.  It does not bound `u_J`, `y_N`, or their Roy evaluation norm.

For example, take

```text
B=[1 0 1 0],             c=[0 0 6 10].
  [0 1 0 1]
```

The four augmented maximal minors are `6,10,-6,-10`; hence `a=2`.
The combination `2*6-10=2` produces an explicit primitive certificate from
two charts.  The first chart alone returns `6`, not `2`.  This is the finite
model of the exact distinction between a Wronskian chart and the global
Common--Roy generator.

## 4. The minimal replacement interface

The proposed record should not contain an unqualified line isomorphism.
That field is either automatic or, when evaluation compatibility is folded
into it, hides the whole missing theorem.  The minimal nonredundant record is

```text
ActualAdjacentCofactorSynthesis(N,p,P_N):
  endpoint_key       same selected P_N, relation prime and saturated A=[B;c];
  chart_cover        all nonzero actual maximal cofactor charts J;
  content_witness    g_B, g_A and a_N=g_A/g_B;
  normalized_charts  y_J=x_J/g_B in ker_Z(B);
  bezout_vector      integral u_J with sum_J u_J c(y_J)=a_N;
  certificate        y_N=sum_J u_J y_J, B y_N=0, c y_N=a_N;
  evaluation_binding every source coordinate of y_N is evaluated by the
                     same relation-descended Roy-small functional;
  norm_bound         log ||y_N||_eval=o(N^u), including Bezout, saturation,
                     returned-face and small-prime costs exactly once.
                                                               (4.1)
```

The first six fields are integral linear algebra.  The last two are the
genuine analytic endpoint theorem.  They are equivalent in strength to the
existing fixed-Roy exterior anomaly / primitive-Pluecker quotient bound,
not a consequence of Wronskian nonvanishing.

The Wronskian remains useful as a chart nonvanishing and smallness supplier
only after an additional same-object chain map proves that its rows and
columns are among the actual charts in (4.1).  Even then, all charts are
needed to synthesize the gcd generator unless a separate theorem proves
that one Wronskian chart is already primitive relative to `g_B`.

## 5. Consequence for the synchronized six-term route

At `r=h+1=B_N+1`, the full Wronskian determinant has the desired amplified
smallness.  Passing to its adjacent relative line leaves only the one-factor
value (1.2).  The complete cofactor synthesis may still prove the desired
rank-one contradiction, but its subcritical norm is exactly the old open
Common--Roy endpoint estimate.  Therefore the adjacent determinant-line
proposal neither transports the `r`-fold gain to `a_N` nor supplies a new
shortcut around FREA.

The productive next alternatives are now sharply separated:

1. prove the `norm_bound` in (4.1) on the actual arbitrary-relation endpoint;
2. retain the full rank-`r` Wronskian and build a genuinely new rank-`r`
   arithmetic/product-formula consumer, whose integer is not `a_N`.

No Schanuel conclusion is asserted.

## 6. Reproduction

Run

```text
python computations/check_t4_sixterm_adjacent_wronskian_commonroy_comparison.py
```

The checker verifies the Wronskian adjacent quotient, the fixed-chart
counterfamily (0.3), the complete cofactor identities and Bezout synthesis,
and the distinction between a primitive line isomorphism and a commuting
evaluation square.

