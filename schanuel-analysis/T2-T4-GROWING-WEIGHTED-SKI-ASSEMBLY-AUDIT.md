# T2--T4 growing weighted SKI assembly audit

Date: 2026-11-27

## 1. Verdict

The abstract adjacent-window construction does give a positive growing
multi-fibre Gram.  The existing T2 window family cannot instantiate it on the
actual coefficient source while preserving the known seven-layer state: that
state is a Pluecker exterior state and is quadratic in a pair of vector-state
generators.  It is therefore not a linear observation of the displayed
coefficient source.  The corpus also supplies no independent linearized
exterior map from the actual T4 source; that second route is missing rather
than ruled out.

This is an object obstruction, not a shortage of fibre copies.  Adding more
copies of the 45-dimensional Gram cannot turn the quadratic Pluecker map into
a linear assembly map.  The smallest honest repair is a based linearized
exterior resolution, a positive transverse complement, and source/target
endpoint maps on that same resolution.

```text
ABSTRACT GROWING MULTI-FIBRE ASSEMBLY                  PROVED
KERNEL-POSITIVE COMPLEMENT CRITERION                   PROVED
EXISTING T2 WINDOWS ON ACTUAL COEFFICIENT SOURCE       TYPE NO-GO
MORE 45-FIBRES ALONE REPAIR THE TYPE ERROR             FALSE
PLUECKER METRIC PULLBACK IS A QUADRATIC GRAM           FALSE
S/T ENDPOINT INTERTWINING FOR WEIGHTED WINDOW FAMILY   MISSING
EXACT SKI CROSS-TERM QUOTIENT FORMULA                  PROVED
q=2 RAW PULLBACK CROSS ENERGY FRACTION                 19097/51414
MINIMAL LINEARIZED-EXTERIOR PROVIDER                   SPECIFIED
GATE I / SCHANUEL                                      OPEN
MASULLO_940_PAGE_ROUTE                                 EXCLUDED_FALSE_PROOF
```

The Masullo 940-page false proof is excluded completely and is neither used
nor cited here.

## 2. What the growing assembly theorem actually constructs

For positive 45-dimensional fibre Grams `H_0,...,H_m` and linear transfers
`R_i`, the adjacent-window theorem uses the based source

```text
F_m=V_0 direct-sum V_1 direct-sum ... direct-sum V_m direct-sum H,
x=(c,r_1,...,r_m,h),
z_0=c,                 z_(i+1)=R_i z_i+r_(i+1).
```

The block unit-lower-triangular map

```text
A_m x=(z_0,...,z_m)
```

has kernel exactly `H`.  If `C` vanishes on the visible coordinates and is
injective on `H`, then

```text
G_F=A_m^T diag(H_0,...,H_m) A_m+C^T C                 (2.1)
```

is positive definite.  More generally the necessary and sufficient
condition is

```text
ker A_m intersect ker C=0.                            (2.2)
```

Equations (2.1)--(2.2) are a complete growing
`WeightedAssemblyAndKernelComplement` theorem on the displayed `F_m`.  They
do not identify `F_m` with another source merely because dimensions or Smith
factors agree.

## 3. Why the existing T2 windows cannot supply the same object

The actual T2 coefficient source is linear and has rank

```text
rank F_raw(B)=20B+14.
```

Before the central defect its state is a four-plane.  After the defect the
seven-layer state lies in `wedge^2 Q^10`; for a chosen pair of vector-state
generators it is

```text
(x,y) |-> x wedge y.                                  (3.1)
```

There is no linear map

```text
L:Q^10 direct-sum Q^10 -> wedge^2 Q^10
```

which equals (3.1) for all pairs.  Indeed `L(x,0)=L(0,y)=0`; linearity then
forces `L(x,y)=0`, contradicting `x wedge y!=0` for an independent pair.
This argument is unchanged after taking any direct sum of output fibres:
every coordinate projection of a putative multi-fibre map is still linear.

There is a second, metric-level obstruction.  If `H>0` is a fibre Gram, then

```text
||(tx) wedge (ty)||_H^2=t^4||x wedge y||_H^2.         (3.2)
```

A fixed Gram on the linear pair source scales as `t^2`.  Hence no quadratic
form on `Q^10 direct-sum Q^10` can equal the pullback of the positive
Pluecker energy for all pairs.  A direct sum of fibres remains a sum of
quartic terms and has the same obstruction.  Adding a quadratic positive
kernel complement does not change the degree of the visible term.

The correctly typed existing object is instead the exterior chain

```text
det S_top(B) -> wedge^4 Q^10 -> wedge^2 Q^10
             -> ... -> wedge^2 Q^10 -> Q.             (3.3)
```

It is linear on its exterior source and has an exact metric telescope on its
successive image lines.  It has discarded the transverse directions of
`F_raw(B)`, however, and hence does not define a positive Gram on that raw
source.  Conversely, the raw linear triangularization uses vector states and
equation residuals, not the 45-dimensional seven-layer Gram.

Therefore the existing corpus supplies neither of the two maps required to
instantiate (2.1) on the desired object:

```text
F_raw(B) --linear exterior lift--> F_ext(B),
F_ext(B) --A_B--> direct_sum of seven-layer fibres.   (3.4)
```

The first arrow cannot be the raw pair-to-Pluecker assignment (3.1).  It must
be a genuine linearized exterior resolution with its own based generators
and relations.

## 4. Necessary rank and parameter tests

Let the actual T4 source at window `q` have rank

```text
n_q=372q+420.
```

If a positive T2 Gram `G_T2` is pulled back as `S_q^T G_T2 S_q`, then `S_q`
must be injective.  In particular any proposal using the unstabilized raw T2
source must satisfy

```text
20B+14 >= 372q+420,
B >= ceiling((372q+406)/20).                         (4.1)
```

This is necessary, not sufficient.  It does not manufacture the missing
linear exterior lift or endpoint map.

More generally, if the assembly uses `m_q` fibres of rank 45 and a complement
observation `C_q` of rank at most `k_q`, positivity implies

```text
45m_q+k_q >= n_q,
m_q >= ceiling((372q+420-k_q)/45).                   (4.2)
```

Thus a bounded-rank complement forces a genuinely growing number of fibres.
Equation (4.2) is only the stacked-rank test `rank[A_q;C_q]=n_q`; passing it
does not repair the type obstruction of Section 3.

## 5. Endpoint intertwining and the direction of the energy bound

A weighted assembly becomes useful to the T4 endpoint only after supplying
based maps

```text
S_q:S_actual,q -> F_T2,q,
T_q:R_actual,q -> R_T2,q
```

with

```text
T_q M_q=D_q S_q,             T_q E_q=e_q,            (5.1)
G_actual,q=S_q^T G_T2,q S_q.                         (5.2)
```

If `M_q x=aE_q`, then (5.1) gives `D_q S_qx=ae_q`.  Hence

```text
min_(M_qx=aE_q) x^T G_actual,q x
 >= min_(D_qy=ae_q) y^T G_T2,q y.                    (5.3)
```

Equality requires the additional feasible-class surjectivity condition

```text
{D_qy=ae_q}=S_q{M_qx=aE_q}+ker D_q.                 (5.4)
```

Thus endpoint intertwining gives a useful lower comparison without pretending
that the two feasible affine spaces are equal.  No current seven-layer window
construction emits (5.1), and the determinant-line chain (3.2) is not a
substitute for it.

## 6. Exact SKI cross-term and quotient energy

Suppose an actual endpoint has an SKI basis `Q=[z,F]` in which

```text
M Q = [a 0; 0 B],
Q^T G_actual Q = [alpha h; h^T K],                   (6.1)
```

with `K>0`.  Let the columns of `N` be any basis of `ker B`.  Every solution
of `Mx=aE` is represented by

```text
z+F N t.
```

Completing the square gives the exact quotient energy

```text
L_G(E;M)
 =alpha-hN(N^T K N)^(-1)N^T h^T.                    (6.2)
```

The expression is invariant under a change of basis in `ker B`.  Put

```text
delta=hN(N^T K N)^(-1)N^T h^T,
rho=delta/alpha.
```

Positivity gives `0<=rho<1`, and

```text
alpha-hK^(-1)h^T <= L_G(E;M) <= alpha.               (6.3)
```

Consequently the exact extra logarithmic loss caused by the cross field is

```text
-log(1-rho).                                         (6.4)
```

A valid weighted assembly must prove this loss subcritical on the same
object.  Positivity alone proves only that it is finite; it supplies no
uniform asymptotic bound.  Setting `h=0` is allowed only when the assembled
metric itself proves it.

For the exact finite raw pullback at `q=2`, the inclusion-natural SKI basis
has

```text
alpha=198,
L_G(E;M)=96951/779,
delta=57291/779,
rho=19097/51414,
1-rho=32317/51414.                                   (6.5)
```

Thus the cross field removes about 37 percent of the returned-line energy.
It is not a negligible coordinate artifact.  The standard block-orthogonal
Gram would give `198` and is a different metric.

## 7. Minimal new provider

The smallest full-source repair is the following record.

```text
LinearizedExteriorWeightedSKIAssembly(q,p):
  actual_source_key       : based S_actual,q,p
  exterior_source         : based finite free F_ext,q,p
  linear_exterior_lift    : S_q:S_actual,q,p -> F_ext,q,p, injective
  fibre_index             : growing visited-window set I_q,p
  fibre_assembly          : A_q:F_ext,q,p -> direct_sum_(i in I) Lambda45_i
  fibre_grams             : positive H_i on the displayed Lambda45_i
  complement_factor       : C_q with ker A_q intersect ker C_q=0
  global_gram             : G_T2=A_q^T(diag H_i)A_q+C_q^T C_q
  target_map              : T_q
  endpoint_map            : T_q M_q=D_q S_q and T_q E_q=e_q
  evaluation_map          : same based evaluation diagram
  filtration_map          : top cap, full rank-28 defect, seven layers, bottom
  quotient_surjectivity   : (5.4), or explicitly declare only inequality (5.3)
  ski_blocks              : alpha_q,h_q,K_q,B_q on the pulled-back Gram
  cross_bound             : -log(1-rho_q)=o(N^u)
  joint_energy_bound      : one bound for all fibres plus C_q
  owner_ledger            : each finite index and metric transition paid once
```

The genuinely new mathematical data are the based linearized exterior source,
its transverse positive complement, and the endpoint maps.  The abstract
multi-window recurrence, local 45-dimensional Grams, and determinant-line
telescope may then be reused.  Without these new fields there is no
same-object growing weighted SKI assembly from the current T2 windows.

## 8. Scope

Closed here:

```text
strict type no-go for the raw pair-to-seven-layer assembly;
rank/fibre lower bounds for every full-source proposal;
endpoint energy monotonicity under a typed S/T diagram;
exact SKI cross-term quotient formula and the q=2 correction.
```

Still open:

```text
construction of the linearized exterior endpoint resolution;
positive transverse complement with subcritical joint energy;
actual S/T/evaluation/filtration maps;
uniform cross loss and terminal quotient lower bound;
Gate I and Schanuel.
```

## Reproduction

```powershell
python computations/check_t2_t4_growing_weighted_ski_assembly.py
```
