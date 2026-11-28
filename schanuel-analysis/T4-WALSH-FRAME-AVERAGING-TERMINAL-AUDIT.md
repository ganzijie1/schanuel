# Walsh, signature, and permutation averaging terminal audit

Date: 2026-11-27

## 1. Verdict

Let

```text
P_L=[1 L],                  L=(ell_1,...,ell_r),
    [0 tI_r]
t=2*pi,
R^2=sum_i |ell_i|^2.
```

Finite signature averaging can improve the condition of the raw
branch-conjugated Gram, but it does not produce a free label-sensitive
near-tight CommonRoy terminal.

There are four exact cases.

1. **Output signatures do nothing.**  If `U_u` is orthogonal and
   `B_u=U_u P_L`, then

   ```text
   sum_u B_u^*B_u=|U| P_L^*P_L.                         (1.1)
   ```

   Thus signs or permutations applied only to output rows cannot improve the
   condition number.

2. **Weight-preserving Walsh averaging improves condition but radializes the
   labels.**  There is an explicit Walsh family of order

   ```text
   r+1 <= m=2^ceil(log_2(r+1)) < 2(r+1)                 (1.2)
   ```

   and `r` cyclic toric permutations.  For the resulting `M=mr<2r(r+1)`
   input-coordinate family,

   ```text
   (1/M) sum_u B_u^*B_u
     =diag(1,(t^2+R^2/r)I_r).                           (1.3)
   ```

   Its condition number is

   ```text
   kappa=t^2+R^2/r.                                     (1.4)
   ```

   This is much better than the unaveraged branch Gram's `Theta(R^4)`, but
   all linear labels and all cross-products `ell_i ell_j`, `i!=j`, have been
   erased.  Only the single quadratic invariant `R^2` remains.

3. **Hyperbolic averaging still has rank growth.**  Apply the same family to
   `P_H=diag(P_L,tP_L^(-T))`, then also average with the dual-half swap.  The
   two relevant eigenvalues are

   ```text
   a_0=(1+t^2+R^2)/2,
   a_1=(1+t^2+R^2/r)/2,                                 (1.5)
   ```

   so

   ```text
   kappa_hyp=(1+t^2+R^2)/(1+t^2+R^2/r) -> r             (1.6)
   ```

   as `R` grows.  This removes height growth but not rank growth, and still
   keeps only `R^2`.

4. **Full coordinate averaging is tight but type- and direction-blind.**
   Averaging over permutations of all `2(r+1)` hyperbolic coordinates gives

   ```text
   (1/|G|) sum_g g^* A g
    =((1+t^2)/2+R^2/(r+1))I.                            (1.7)
   ```

   This is exactly tight.  It mixes the source, toric, original, and dual
   weight coordinates, so it is not a family of morphisms of the original
   labelled 1-motive.  Directionally it remembers only the trace/radius.

Keeping one distinguished unaveraged channel repairs formal label recovery.
For `A=P_L^*P_L` and the radial average `D` in (1.3),

```text
A_bias=(M D+A)/(M+1).                                   (1.8)
```

Every linear logarithm occurs in (1.8), but with coefficient exactly
`1/(M+1)=O(r^-2)`.  Recovering it multiplies by `M+1`, returning the family
size and height cost.  More generally, after balancing the radial part, a
distinguished weight `alpha` bounded below preserves directional labels but
leaves condition at least of order `1+alpha r` for large `R`.  Uniform
near-tightness forces `alpha=O(1/r)`, hence at least an `Omega(r)` inverse
label-recovery cost.

The family transformations are integral signed permutations of the graded
lattice.  However, a generic labelled Kummer point has trivial stabilizer:
signs and permutations send `(c_i)` to permuted/inverted nodes.  They give
isomorphic relabelled objects, not automorphisms fixing the same labelled
object.  If every channel is transported back to the fixed labelled owner,
the apparent averaging improvement disappears.  If the channels are kept
separate, the target has been enlarged to a direct sum of `M` labelled
copies.

Normalized averaging introduces denominator `M`.  Using the integral sum
instead merely moves `1/M` to synthesis.  The full label-preserving return
also retains the old Frobenius/Verschiebung cost:

```text
F_u V_u=pI,
(Lambda^(r+1)F_u)(Lambda^(r+1)V_u)=p^(r+1)I            (1.9)
```

in every channel.  No averaging changes (1.9).

Thus:

> A finite weight-preserving Walsh family gives a useful radial analytic
> preconditioner, not a completed arithmetic terminal.  Exact tightness is
> available only after forgetting labelled directions or mixing weight
> types.  Quantitative retention of all labels preserves a rank loss or pays
> the inverse family/height factor.

```text
OUTPUT_SIGNATURE_AVERAGING_IMPROVES_GRAM: FALSE
MINIMAL_WALSH_ORDER: 2^ceil(log2(r+1))
WALSH_CYCLIC_FAMILY_SIZE: <2r(r+1)
P_L_AVERAGED_GRAM: diag(1,(t^2+R^2/r)I_r)
P_L_AVERAGED_CONDITION: t^2+R^2/r
LINEAR_LOG_LABELS_AFTER_UNBIASED_AVERAGE: LOST
QUADRATIC_INVARIANT_RETAINED: R^2
HYPERBOLIC_SWAP_AVERAGE_CONDITION_LIMIT: r
FULL_COORDINATE_AVERAGE: EXACT_TIGHT
FULL_COORDINATE_AVERAGE_PRESERVES_WEIGHT_TYPE: FALSE
BIASED_LINEAR_LABEL_STRENGTH: 1/(M+1)
NORMALIZED_AVERAGE_DENOMINATOR: M
INTEGRAL_SUM_SYNTHESIS_DENOMINATOR: M
F_V_RETURN_CHANGED: FALSE
SAME_LABELLED_OBJECT_AUTOMORPHISM_FAMILY: FALSE_GENERICALLY
RADIAL_ANALYTIC_PRECONDITIONER: EXISTS
LABEL_SENSITIVE_NEAR_TIGHT_ARITHMETIC_TERMINAL: NOT_CONSTRUCTED
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. Which side may be averaged?

For a linear map `B:V->W`, a signature or permutation of output coordinates
is an orthogonal `U:W->W`.  Therefore

```text
(UB)^*(UB)=B^*B.                                         (2.1)
```

Any useful Gram averaging must instead use

```text
B_u=B R_u,                                               (2.2)
```

where `R_u` acts on the input/certificate coordinates, or it must genuinely
vary the branch-labelled map.  This distinction is essential.  Left Walsh
signs can reorganize rows computationally but cannot cure a small singular
value.

For

```text
A_L=P_L^*P_L
   =[1       L]
    [L^* t^2I+L^*L],                                    (2.3)
```

take `R_epsilon=diag(1,epsilon_1,...,epsilon_r)`.  Then
`R_epsilon^* A_L R_epsilon` changes the signs of linear entries and of the
off-diagonal quadratic products.  This is the mechanism behind (1.3).

## 3. Minimal Walsh family

Choose

```text
q=ceil(log_2(r+1)),                  m=2^q.              (3.1)
```

Index rows by `x in F_2^q` and choose `r` distinct nonzero characters
`chi_j`.  Put

```text
epsilon_j(x)=(-1)^<chi_j,x>.                             (3.2)
```

Character orthogonality gives

```text
sum_x epsilon_i(x)=0,
sum_x epsilon_i(x)epsilon_j(x)=m delta_ij.               (3.3)
```

The constant column together with the `r` sign columns are mutually
orthogonal, so every equal-weight exact sign design needs at least `r+1`
rows.  The power-of-two construction (3.1) is therefore optimal up to a
factor less than two; when a suitable Hadamard order exists, `m=r+1` is
possible.

Using (3.3),

```text
(1/m)sum_x R_x^* A_L R_x
 =diag(1,t^2+|ell_1|^2,...,t^2+|ell_r|^2).              (3.4)
```

Now average over the cyclic group on the `r` toric coordinates.  It acts
transitively, so (3.4) becomes (1.3).  Only `M=mr=O(r^2)` channels are
required; the full group of size `2^r r!` is unnecessary.

## 4. Invariant ledger

The successive averages preserve precisely:

```text
Walsh signs only:
  1, t^2, and the individually labelled |ell_i|^2;

Walsh plus toric permutations:
  1, t^2, and R^2=sum_i |ell_i|^2;

hyperbolic half swap:
  the same R^2, distributed between dual blocks;

all-coordinate permutations:
  only trace=(r+1)(1+t^2)+2R^2;

one biased identity channel:
  all linear ell_i and all quadratic ell_i conjugate(ell_j),
  but suppressed by 1/(M+1).
```

Thus an exactly tight group-averaged Gram can still depend on a label
invariant, but it does not distinguish the ordered branch-labelled tuple.
Two tuples on the same radius sphere have identical averaged Gram.

This is the required distinction between “not numerically constant” and
“label-sensitive enough for the terminal”.  Dependence on `R^2` alone is
radial, not full label preservation.

## 5. Hyperbolic completion

For

```text
P_H=diag(P_L,tP_L^(-T)),                                (5.1)
```

Walsh and toric permutation averaging gives the diagonal entries

```text
P side:       1, (t^2+R^2/r)^r;
dual side:    t^2+R^2, 1^r.                             (5.2)
```

Before a half swap, the condition remains `t^2+R^2`.  Averaging with the
half swap pairs the two blocks and gives (1.5)--(1.6).  This is the strongest
natural averaging that respects the decomposition into source/toric
positions up to Cartier duality.

It changes `Theta(R^4)` condition growth into an at-most-rank-scale loss.
That is a genuine analytic improvement.  It does not yield a uniform
near-tight theorem as `r` grows.

Permuting all `2n` coordinates invokes the elementary identity

```text
(1/|S_(2n)|) sum_sigma sigma^* A sigma
 =(tr A/(2n))I                                           (5.3)
```

after sign averaging has removed off-diagonal entries.  Formula (1.7)
follows.  Such permutations exchange weight-zero and weight-minus-two
coordinates and generally do not commute with the graded Frobenius.  Hence
the exact tight frame is not typed as a 1-motive or crystalline terminal.

## 6. Retaining directional labels

The simplest label-retaining modification is (1.8).  Differentiating its
source/toric entries gives

```text
partial (A_bias)_(0,i)/partial ell_i=1/(M+1).            (6.1)
```

The checker verifies (6.1) exactly.  The full ordered tuple is algebraically
recoverable from the biased Gram, but its recovery map has norm at least
`M+1` in these coordinates.

This is not an artifact of equal weights.  Suppose the radial part has first
been rescaled to an approximately scalar form `dI`, where
`d~R^2/r` for large `R`, and retain an unaveraged component with weight
`alpha`.  Along the `L` direction, `A_L` has size `Theta(R^2)`; in toric
directions orthogonal to `L`, it has size `t^2`.  Hence the relative largest
eigenvalue contribution is

```text
alpha R^2/d=Theta(alpha r).                              (6.2)
```

A uniform condition bound requires `alpha=O(1/r)`.  Recovering the linear
labels then costs `Omega(r)`.  If `alpha` is bounded below, the condition
remains `Omega(r)`.

Keeping every individual Walsh channel rather than only its sum also keeps
the labels in the raw output vector.  But the target rank and family size
grow by `M`, and return must remember the channel index.  The radial frame
operator does not provide a label-sensitive lower bound by itself.

## 7. Same-object audit

The signed permutation matrices are integral and preserve the abstract
decomposition `Z(0) direct-sum Z(1)^r`.  For a fixed labelled Kummer map they
act by

```text
(c_1,...,c_r) |->
(c_(pi(1))^epsilon_1,...,c_(pi(r))^epsilon_r).           (7.1)
```

For generic distinct nodes, only the identity fixes the ordered tuple.
Therefore the Walsh family is naturally a family of isomorphisms among
relabelled/inverted motives.  It is not an automorphism group of one fixed
branch-labelled motive.

There are two honest interpretations:

```text
transport every channel back to the fixed labels:
  same object is preserved, but the coordinate conjugations cancel and the
  original Gram condition returns;

retain all relabelled targets:
  the improved redundant frame is real, but the terminal owner is enlarged
  to a direct sum of M copies with a channel label.
```

A same-object theorem would have to justify the second interpretation as a
single framed owner and prove that synthesis back to the original label
sector is integral and height-controlled.

## 8. Denominators, height, and family size

Every `R_u` is unimodular, so analysis before normalization is integral on
the graded lattice.  The average uses

```text
1/M,                 M=mr<2r(r+1).                      (8.1)
```

At primes dividing `M`, normalized averaging is not integral.  Using the
unnormalized sum replaces the average by `M D`; its canonical synthesis
contains `1/M` and the inverse radial factor
`1/(t^2+R^2/r)`.  The latter is archimedean and contains logarithms, not an
algebraic finite-place denominator.

One can add repeated source or coordinate projection channels to equalize
the diagonal entries within a constant factor.  The required redundancy is
of order

```text
M(t^2+R^2/r).                                            (8.2)
```

For the smallest distinct positive integer nodes this is
`Omega(r^2 log^2 r)`.  This produces an analytic near-tight redundant frame,
but its family size depends on logarithmic height, and its synthesis still
has the corresponding normalization and same-object gaps.

The family metadata itself costs at least `log M=Theta(log r)` bits per
selected channel; keeping all raw channels costs rank `M(r+1)`.  These are
not fatal analytically, but cannot be omitted from a multiplicity budget.

## 9. Frobenius/Verschiebung return

On the graded Kummer lattice,

```text
F_0=diag(1,pI_r),             V_0=diag(p,I_r).           (9.1)
```

Toric signs and permutations commute with (9.1).  For a nonzero extension
row, conjugation relabels that row in exactly the same way as the logarithm
tuple.  In every channel,

```text
F_u V_u=pI.                                               (9.2)
```

The return on the relevant exterior power is still `p^(r+1)`.  Stacking
`M` channels multiplies both forward and returned ranks by `M`; normalized
synthesis adds `1/M`.  It does not create a new p-adic slope or net
divisibility increment.

Full coordinate permutations that make (1.7) tight do not preserve (9.1):
they mix unit and p slopes.  This is the finite-place version of their Hodge
weight-type failure.

## 10. Smallest surviving candidate and gaps

The strongest surviving analytic candidate is:

```text
owner:
  direct sum of the M Walsh/cyclic relabelled branch-framed copies;

analysis:
  the unnormalized integral stack of B_u=P_L R_u;

frame_operator:
  M diag(1,(t^2+R^2/r)I_r), or its hyperbolic half-swap version;

label_channel:
  retain every raw channel, or add one distinguished identity channel;

synthesis:
  explicitly declared inverse frame operator and channel return.
```

It is not yet a CommonRoy terminal.  The minimum missing fields are:

```text
same_object_descent:
  descent of the relabelled direct sum to the original ordered Kummer owner;

label_recovery_bound:
  a bound charging M+1 or 1/alpha rather than treating averaged radial
  dependence as full label preservation;

integral_synthesis:
  control of primes dividing M and of the nonalgebraic radial inverse;

height_budget:
  family rank, branch heights, radial scaling, and coordinate repetitions;

certificate_map:
  the actual returned CommonRoy certificate rows into this redundant family;

typed_FV_return:
  channelwise F/V and exterior return without mixing weight slopes;

net_gain:
  an inequality exceeding M-normalization, label recovery, frame height,
  Vandermonde cost, and p^(r+1) return.
```

No current result supplies these fields together.

## 11. Reproduction

Run

```text
python computations/check_t4_walsh_frame_averaging_terminal.py
```

The low-memory checker verifies:

```text
minimal power-of-two Walsh orthogonality;
the exact signed and cyclic averaged Grams;
family size M<2r(r+1);
the hyperbolic half-swap eigenvalues;
the scalar full-coordinate tight average;
output-action invariance;
1/(M+1) biased label strength;
normalization denominator M;
commutation with graded F/V and unchanged return.
```
