# T4 weight-three one-third coproduct and owner audit

## 0. Result

For the path on

```text
P1 - {0,1,infinity}, tangent(0) -> 1/3,
```

the classical/motivic trilogarithm gives real weight-three data, but it does
not yet provide the new two-label terminal required to escape the existing
same-owner no-go.

The exact structural reason is a dichotomy.

1. The nonprimitive trilogarithm class has nonzero cobracket

   ```text
   delta {1/3}_3 = {1/3}_2 tensor (1/3).
   ```

   Its weight-two factor contains the old primitive `log(2) wedge log(3)`
   Heisenberg bracket, while its new weight-one factor is only the
   `log(3)` line.  Thus the single class has label rank one at the new cut.

2. The genuinely new rational weight-three primitive has the `K5(Q)` or
   `zeta(3)` owner.  It lies in the kernel of the cobracket.  It is therefore
   new, but the coproduct supplies no incidence from it to either logarithmic
   label.

The six `S_3` transforms of `1/3` do span both label directions in their
cobrackets.  However, every row is the old weight-two bracket tensored with
an S-unit.  When these automorphic rows are returned to one labelled path
owner, their exact support-normalized bound is `beta^2=3/7<1`.  Declaring
them independent owners would require a new comparison/descent ledger; the
symbol calculation does not establish that independence.

Finally, the most direct nonlinear cubic contraction of the classical symbol
has an indefinite Hessian.  Hence it is not the missing positive terminal
form.  This audit closes the naive `Li_3(1/3)` pivot, but it does not exclude a
different weight-three height or regulator construction and does not prove
Schanuel's conjecture.

## 1. Exact coproduct, with conventions separated

Let `Li^M(x|t)` be Goncharov's generating series for classical motivic
polylogarithms.  Corollary 6.2 of *Galois symmetries of fundamental
groupoids and noncommutative geometry* gives

```text
Delta Li^M(x|t) = Li^M(x|t) tensor x^t + 1 tensor Li^M(x|t).
```

Expanding `x^t=exp(t log^M x)` in weight three yields the reduced Hopf
coproduct

```text
Delta' Li_3^M(x)
 = Li_2^M(x) tensor log^M(x)
   + Li_1^M(x) tensor (log^M(x))^2/2.          (1.1)
```

The second term is essential in the Hopf algebra.  After passing to the
indecomposable Lie coalgebra (products removed), (1.1) becomes, up to the
standard orientation convention,

```text
delta ell_3^M(x) = ell_2^M(x) wedge log^M(x). (1.2)
```

The corresponding exact differential in Goncharov's weight-three
polylogarithmic complex is

```text
B_3(F) -> B_2(F) tensor F^* -> Lambda^3 F^*,
{x}_3  -> {x}_2 tensor x,
{x}_2 tensor y -> (1-x) wedge x wedge y.       (1.3)
```

Formula (1.3) is the differential defining the complex.  The broad statement
that this complex computes motivic cohomology for every field is conjectural
in the cited formulation and is not used here.  The motivic iterated-integral
coproduct (1.1) and the elementary S-unit calculation below are enough.

## 2. The one-third calculation

Write S-units in the exponent basis `(2,3)`:

```text
z=1/3       -> b=(0,-1),
1-z=2/3     -> a=(1,-1).
```

The weight-two boundary is

```text
partial {z}_2 = (1-z) wedge z
              = det(a,b) e_2 wedge e_3
              = - e_2 wedge e_3.              (2.1)
```

It is primitive.  Applying this boundary to (1.3) gives

```text
(partial tensor 1) delta {z}_3
 = -(e_2 wedge e_3) tensor (0,-1).             (2.2)
```

Once the old bracket line

```text
kappa = e_2 wedge e_3
```

is fixed, (2.2) is one row on the two-dimensional label space.  It has rank
one.  Both primes occur inside `kappa`, but the new tensor leg is only the
`3`-direction.  This is not a second independent mixed owner.

There is no contradiction with `d^2=0`: the next differential gives

```text
(1-z) wedge z wedge z = 0
```

because the last factor repeats.

## 3. Classical symbol and the full Hopf boundary

The maximally iterated classical symbol is, up to the common sign convention,

```text
S(Li_3(z)) = -(1-z) tensor z tensor z.          (3.1)
```

At `z=1/3`, its only nonzero entries in the `(2,3)` basis are

```text
S_233=-1,  S_333=1.
```

Every mode flattening of (3.1) has rank one because it is a pure tensor.
The presence of both labels in its first leg does not make it a rank-two
terminal measurement.  It records the old mixed boundary followed by two
copies of the same `log(3)` direction.

Equation (1.1) also explains why retaining only `{z}_2 tensor z` is not a
complete Hopf-owner ledger.  The term

```text
Li_1^M(z) tensor (log^M z)^2/2
```

contains the same `log(1-z)` first leg and repeated `log(z)` legs.  It is a
decomposable lower-weight term, not an additional primitive owner.

## 4. The six automorphic arguments

Permuting `{0,1,infinity}` sends `1/3` through

```text
1/3, 2/3, 3, 3/2, -1/2, -2.
```

The sign `-1` is torsion in `Q^* tensor Q` and is discarded.  For each
argument `r`, map

```text
{r}_3 -> {r}_2 tensor r
```

and identify the boundary of `{r}_2` with its signed coefficient on
`kappa=e_2 wedge e_3`.  The six resulting label rows are

```text
M = [ 0  1]
    [ 1 -1]
    [ 0  1]
    [ 1 -1]
    [-1  0]
    [-1  0].                                    (4.1)
```

Exact invariants are

```text
rank(M)=2,
SNF(M)=(1,1),
M^t M = [[4,-2],[-2,4]],
eigenvalues(M^t M)=(2,6).                       (4.2)
```

Thus the orbit really can see both labels.  What it does not supply is a new
owner: every row in (4.1) is `kappa tensor (an old S-unit)`.  The two pairs
of repeated rows also expose the automorphic replication directly.

If the orbit is transported back to the fixed labelled path and charged as
one owner, stacking it below the original `I_2` label terminal gives

```text
I_2 + M^t M = [[5,-2],[-2,5]],
raw squared singular values=(3,7),
support cost squared=1+||M||_op^2=7,
beta_orbit^2=3/7<1.                              (4.3)
```

This is an instance of the support-normalized stacking theorem in
`T4-P1-SAME-OWNER-STRICT-TERMINAL-NOGO.md`.

There are only two honest interpretations of (4.1).

* Same owner: (4.3) applies and there is no strict gain.
* Independent path owners: a comparison theorem, integral return, support
  normalization, and no-double-charge proof are required.  None follows
  from the functional equations or from the symbol rank.

Consequently the orbit rank-two fact is useful structural information, but
not a constructed escape from the no-go.

## 5. Why the K5 direction does not repair the coupling

Borel's rank theorem gives

```text
rank K_5(Q) = 1.
```

The same rational rank holds over `Z[1/6]`: localization contributes only
finite-field terms, which add no rational rank in the relevant degree.  In
the mixed-Tate language this is the one-dimensional primitive weight-three
Ext direction, represented period-theoretically by a `zeta(3)`-type class.

A primitive class lies in the kernel of the reduced cobracket.  Therefore
its structural profile is

```text
new owner:                  YES,
incidence to kappa/logs:    ZERO FROM COPRODUCT. (5.1)
```

Conversely, the part of `Li_3^M(1/3)` visible in (2.2) has profile

```text
incidence to old labels:    YES, RANK ONE,
new primitive owner:        NOT CERTIFIED BY THAT INCIDENCE. (5.2)
```

A choice of splitting can write a framed trilogarithm as a primitive part
plus bracket/product parts, but that splitting cannot turn the zero
cobracket of the primitive into label incidence.  Nor does nonvanishing of a
Borel regulator prove algebraic independence of its real period from
`log(2),log(3)`; using that as an independence input would assume the kind of
period statement the Schanuel project is trying to prove.

## 6. Nonlinear contraction audit

The simplest scalar cubic encoded by (3.1), with label variables `(x,y)`, is

```text
f(x,y)=-(x-y)y^2.
```

Its Hessian is

```text
H_f = [[0, -2y],[-2y, -2x+6y]],
det(H_f) = -4y^2.                                (6.1)
```

At the actual label `y=log(3)`, (6.1) is strictly negative.  Hence this
natural nonlinear second variation is indefinite, not a positive form on
the two labels.  Squaring it to obtain `H_f^t H_f` would restore positivity,
but then it is an ordinary same-owner contraction and its operator/support
norm must be charged; the linear stacking no-go applies.

This does not prove that every nonlinear weight-three height is indefinite.
It rules out the direct Hessian of the classical symbol and identifies what
a successful replacement must add: an independently normalized positive
height pairing, not merely the cubic symbol tensor.

## 7. Verdict and next admissible target

```text
SINGLE_LI3_COBRACKET_NEW_LEG_RANK: 1
CLASSICAL_LI3_SYMBOL_TENSOR_RANK: 1
S3_ORBIT_COBRACKET_LABEL_RANK: 2
S3_ORBIT_COBRACKET_SMITH: (1,1)
S3_ORBIT_SAME_OWNER_BETA_SQUARED: 3/7
DIRECT_SYMBOL_CUBIC_HESSIAN: INDEFINITE
K5_Q_PRIMITIVE_RANK: 1
K5_PRIMITIVE_COBRACKET_TO_LOG_LABELS: 0
WEIGHT3_NEW_TWO_LABEL_OWNER: NOT_CONSTRUCTED
SAME_OWNER_STRICT_TERMINAL_NOGO_BROKEN: FALSE
SCHANUEL_PROVED: FALSE
```

The next admissible weight-three target is narrower than just
"use a trilogarithm".  It must construct a regulator or height pairing that

1. is positive on a rank-two label packet;
2. retains every term of (1.1);
3. has an integral good-prime return on its own lattice;
4. proves whether its support is independent from the old path owner; and
5. yields a strict normalized lower bound after return and descent costs.

Neither the ordinary classical symbol nor the primitive `K5` line satisfies
all five conditions.

## 8. References and theorem conditions

* A. B. Goncharov, *Galois symmetries of fundamental groupoids and
  noncommutative geometry*, Theorem 1.2 and Corollary 6.2 (motivic
  iterated-integral coproduct over a number field):
  https://arxiv.org/abs/math/0208144
* A. B. Goncharov, *Polylogarithms and motivic Galois groups* (primary
  construction of the weight-three complex and its conjectural comparison
  with K-theory):
  https://sasha-goncharov.github.io/SeattleMotives.pdf
* Goncharov's weight-three polylogarithmic complex, recalled with its exact
  differentials in Section 3 of Brunault et al.:
  https://hal.science/hal-04114343/document
* A. B. Goncharov, *Geometry of the trilogarithm and the motivic Lie
  algebra*, especially the indecomposable projector formula and its
  coproduct-controlled differential:
  https://citeseerx.ist.psu.edu/document?doi=8c91c1d94de0e028d4a8b69aefa23f0f2d47b710&repid=rep1&type=pdf
* P. Deligne and A. B. Goncharov, mixed Tate motives over rings of
  S-integers:
  https://arxiv.org/abs/math/0302267
* A. Borel, *Stable real cohomology of arithmetic groups* (rank theorem
  source):
  https://www.numdam.org/item/?id=ASENS_1974_4_7_2_235_0

## 9. Reproduction

Run

```text
python computations/check_t4_weight3_one_third_coproduct.py
```

The checker verifies the S-unit vectors, primitive weight-two boundary,
single-class rank, all entries and flattening ranks of the classical symbol,
the six orbit rows, rank, Smith factors, Gram spectra, the exact `3/7`
same-owner bound, and the negative Hessian determinant.
