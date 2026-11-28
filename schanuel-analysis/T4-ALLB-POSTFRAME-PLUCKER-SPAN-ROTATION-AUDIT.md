# T4 all-B post-frame Pluecker span and moving-window rotation audit

Date: 2026-11-27

## 1. Verdict

The earlier rank-two statement concerned only repeated copies of the two
emitted packets `B=5,6`.  It is not an all-parameter obstruction.  Literal
actual post-frame lines at the 28 consecutive parameters

```text
B=5,6,...,32
```

are linearly independent in the common ambient space
`Lambda^2 Q^10`.  This is certified by one nonzero reduction of a `28 x 28`
rational minor modulo `1000003`.  Their span has full projection rank on
each of the seven fixed coordinate layers:

```text
(4,9,9,13,5,4,1).                                   (1.1)
```

Thus varying `B` genuinely supplies 28 independent post-frame Pluecker
directions.  It does not put them in one fixed actual central-defect fibre.
If `S` is their 28-space and `K_B=Lambda^2 W_B`, then exact modular witnesses
give

```text
dim(S intersect K_5)=dim(S intersect K_6)=11,         (1.2)
```

the minimum allowed for two 28-planes in a 45-space.  Among the 28 selected
lines, only `p_5` belongs to `K_5` and only `p_6` belongs to `K_6`.  Hence the
coordinate-identity fold to one fixed actual defect is a strict no-go.

There are two different repairs and they must not be conflated.

* Abstract based rotations from the 28 primitive lines to a saturated basis
  of one fixed defect can be written with a fixed controlled isogeny, but
  they are not induced by the actual T2 transition.
* A moving adjacent-window repair would put `p_B^prim` in a residual
  coordinate and then use the block unit lower triangular assembly.  But
  `B` labels different cutoff chains, whereas adjacent residuals belong to
  windows inside one fixed cutoff chain.  The cross-chain based maps `J_s`
  have not been constructed.  This is therefore a conditional candidate,
  not an actual T2 assembly.

The excluded Masullo manuscript is not used, cited or mined.

## 2. Exact finite witness over a prime field

For each `B`, take the literal rational two-column matrix returned by
`boundary_data(B)`, including the mandatory even recovery, and form its 45
Pluecker coordinates.  Reduction modulo

```text
p=1000003
```

is legal for all entries used below.  The projective scalar relating this
rational vector to `p_B^prim` is a `p`-unit: the reduced vector is nonzero,
while a primitive integral vector cannot have every coordinate divisible by
`p`.  Therefore modular rank is unchanged by primitive normalization.

Order columns by `B=5,...,32` and rows by lexicographic pairs in
`Lambda^2 Q^10`.  Rows `0,...,27` form a square minor with residue

```text
741058 mod 1000003.                                  (2.1)
```

It is nonzero.  Consequently the 28 rational lines are independent over
`Q`; this is a proof, not a rank heuristic.

The seven layer minors have residues

```text
607945, 691271, 36779, 629823, 950075, 434581, 991752
mod 1000003,                                         (2.2)
```

and sizes `(4,9,9,13,5,4,1)`.  Hence the joint 28-space has exactly the full
projection ranks (1.1).  The checker records the precise row and column sets
for all eight minors.

This proves that the all-`B` span has dimension at least 28.  It does not
claim that the span of every `B>=5` has dimension exactly 28; the ambient
upper bound is 45.  No uncompleted `B=33,...,49` scan is promoted to a
theorem.

## 3. Fixed-defect identity-fold no-go

Construct the actual rank-eight vector image `W_B` from the literal local
defect:

```text
odd B:  W_B=T_B(ker K_B),
even B: W_B=im R_B,
K_B^ext=Lambda^2 W_B.                                (3.1)
```

For `B=5,6`, the exterior bases in (3.1) each have rank 28 modulo `p`.
Appending the 28 columns spanning `S` gives rank 45 in both cases.  Since 45
is the ambient maximum, the same ranks hold over `Q`, and the dimension
formula proves (1.2).  Appending each selected line separately shows that
exactly one remains in each fixed defect.

Therefore the identity-coordinate map

```text
S -> K_5  or  S -> K_6
```

does not exist.  This corrects, rather than contradicts, the old result:
repeating only `p_5,p_6` has rank two; allowing varying `B` has rank 28 in
the ambient space; neither operation identifies the moving fibres with one
fixed actual defect.

## 4. Saturated abstract rotation and its boundary

Put

```text
L=sum_(B=5)^32 Z p_B^prim,
J=(L tensor Q) intersect Z^45.                       (4.1)
```

Equation (2.1) makes `L` free of rank 28 and `J/L` finite.  Its exponent
`d_J` divides its index, and that index divides the absolute value of the
selected integral `28 x 28` minor.  Thus (4.1) is an explicit saturated
lattice with a fixed controlled-isogeny charge.

Let

```text
K_5^sat=(K_5 tensor Q) intersect Z^45
```

and choose any primitive basis `k_0,...,k_27`.  The based line maps

```text
J_i:Z p_(5+i)^prim -> K_5^sat,
J_i(p_(5+i)^prim)=k_i                              (4.2)
```

are integral isomorphisms on their displayed line lattices and their sum is
saturated.  Equivalently, if `P_I` is the nonzero minor in (2.1), the ambient
rational rotation is

```text
R=K P_I^(-1) E_I,
det(P_I) R=K adj(P_I) E_I integral.                  (4.3)
```

Formula (4.3) exhibits the controlled isogeny.  It is not an actual T2
transport theorem: it is an arbitrary based rotation and does not follow
from colour/mode propagation.  It may be used only after a same-object
endpoint theorem supplies that missing interpretation.

## 5. Conditional moving adjacent-window candidate

The adjacent-window source has coordinates

```text
(c,r_1,...,r_n,h),
z_(s+1)=T_s z_s+r_(s+1).                             (5.1)
```

Its visible matrix `A_n` is block unit lower triangular: every residual
column has an identity block in its first new window.  If based cross-chain
maps

```text
J_s:Z p_(5+s)^prim -> Z r_s subset V_s               (5.2)
```

were supplied, distinct residual slots would be independent even if their
45 ambient coordinate vectors happened to be equal.  With the existing
positive fibre Grams,

```text
G_F=A_n^T diag(G_0,...,G_n) A_n+K                    (5.3)
```

is positive once `K` is positive on the invisible kernel.  Thus (5.2) is a
precise sufficient moving-chain direction provider, unlike the fixed-defect
identity fold.

It is not currently typed.  The parameter `B` in `p_B` changes the entire
cutoff problem and its central defect.  The index `s` in (5.1) moves between
adjacent windows of one fixed cutoff problem, and the existing transfer
`T_s` does not cross from cutoff `B` to cutoff `B+1`.  Equality of the
ambient coordinate labels `Q^45` does not identify these objects.  Therefore
the earliest missing field is exactly (5.2), together with its compatibility
with the two adjacent-chain endpoint maps.

For each emitted unsaturated line write

```text
p_B=g_B p_B^prim.
```

There are `O(B)` fixed-size regular solves before the defect.  Each local
matrix and inverse has fixed-degree rational-function height in parameters
of size `O(B)`.  Stepwise height multiplication therefore gives

```text
log g_B=O(B log(B+1)),
log height(Bezout_B)=O(B log(B+1)).                  (5.4)
```

The Bezout estimate uses the fixed ambient dimension 45.  Consequently,
for `B<=r`, both the product charge and the larger of product/lcm bounds obey

```text
log product_(B<=r) g_B = O(r^2 log(r+1)),
log lcm_(B<=r) g_B <= O(r^2 log(r+1)).               (5.5)
```

At `r=N^rho`, `rho=33/50`, this has exponent

```text
2rho=33/25 < u=27/20.                                (5.6)
```

It is subcritical.  A third independent accumulation would have exponent
`3rho=99/50>u` and is not affordable.  This makes ownership essential:
saturation/Bezout and moving-window transport may be charged at most in the
single quadratic ledger (5.5), not once more per global comparison.

Equations (5.1)--(5.6) do not construct (5.2), the required lift from the
full actual T4 source, or the accumulated metric-defect lower bound.  They
show that after a valid `J_s` provider the residual independence is automatic
and its saturation-height ledger is affordable.

## 6. MovingDefectJetReturn candidate

The 28-point witness admits a sharper parameter-thickening package which
does not pretend that the lines lie in one `Lambda^2 W_B`.  Put

```text
v_i=p_(5+i)^prim,                 0<=i<=27,
c_k=Delta^k v_0.                                      (6.1)
```

Then Newton interpolation gives

```text
v_i=sum_(k=0)^i binom(i,k)c_k.                         (6.2)
```

The `28 x 28` Pascal matrix in (6.2) is integral unit lower triangular and
its inverse is integral, with entries `(-1)^(i-k)binom(i,k)`.  Hence

```text
sum Z v_i = sum Z c_k                              (6.3)
```

exactly, without a Vandermonde denominator.  In particular the finite
differences have the same ambient rank 28, the same saturated lattice `J`,
and the same seven layer projection ranks.  Only the one fixed saturation
`L subset J` from (4.1) remains as an isogeny.

This suggests the precise record

```text
MovingDefectJetReturn:
  values          = (p_5^prim,...,p_32^prim),
  jet_coefficients= (Delta^k p_5^prim)_(0<=k<=27),
  evaluation      = integral Pascal transform,
  jet_lattice     = Sat_Z span(values),
  return_charge   = exp(jet_lattice/span(values)),
  fibre_typing    = coefficient k belongs to the B-parameter thickening,
  actual_transport= J_s and cross-cutoff return still required.  (6.4)
```

Thus ambient rank 28 may be read as a 28-dimensional finite-difference or
osculating span of the moving Pluecker sequence.  This is a candidate
parameter jet, not a theorem that one algebraic Pluecker curve has order 27
at a single point: no all-`B` polynomial/holonomic continuation or actual
T2 jet transport has yet been proved.  The benefit of (6.1)--(6.3) is that
the finite evaluation/jet conversion itself costs no additional isogeny.

## 7. Status

```text
B=5,...,32 ambient primitive-line rank 28             PROVED;
joint seven-layer projection ranks (4,9,9,13,5,4,1)  PROVED;
each selected line lies in its own moving defect      PROVED;
fixed K_5/K_6 identity fold                           STRICT NO-GO;
saturated abstract J and fixed controlled isogeny     CONSTRUCTED;
moving adjacent-window residual provider              CONDITIONAL_ON_J_s;
cross-cutoff J_s:p_(5+s)^prim->r_s                    OPEN_FIRST_TYPE_GAP;
MovingDefectJetReturn finite Pascal package            CONSTRUCTED_CANDIDATE;
quadratic saturation/Bezout ledger                    PROVED_BOUND;
full T4-source exterior lift and endpoint map          OPEN;
accumulated moving-chain metric lower bound            OPEN;
Gate I / Schanuel                                      OPEN;
Masullo 940-page material                    EXCLUDED_FALSE_PROOF.
```

Run

```powershell
python computations/check_t4_allb_postframe_plucker_span_rotation.py
```

for the compact certificate and lattice/assembly identities.  Run

```powershell
python computations/discover_t4_allb_postframe_plucker_span.py
```

for the low-memory reconstruction from the literal actual boundary maps.
