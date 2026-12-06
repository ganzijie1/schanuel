# Proper subrectangles reflect only to the second frequency block

## 1. Delete a second amplitude edge

Inside the missing-edge source, delete the adjacent edge `i=1`.  After
removing the common power of `U`, the remaining amplitude rectangle has

```text
P=L-1,       Q=L+1,       B=2L+1,                         (1.1)
```

and source dimension

```text
D_L^-=(L^2-1)B^2.                                          (1.2)
```

Let `J_L^-(T)` be its coefficient map through radial orders `q<T`.
Injectivity of the terminal kernel on the deleted edge is equivalent to
full column rank of `J_L^-(H_L-1)`.

## 2. Exact checkerboard Hilbert functions

Split the `P by Q` amplitude points by the parity of `i-j`.  Let `N_epsilon`
be the size of one checkerboard and put

```text
m_epsilon=N_epsilon-binom(L,2).                            (2.1)
```

### THEOREM 2.1 -- ONE-EDGE-DELETED CHECKERBOARD HILBERT FUNCTION

For either checkerboard, evaluation of polynomials in `(s,r)` has filtered
Hilbert function

```text
h_d=d+1,                    0<=d<=L-2,
h_(L-1)=m_epsilon,
h_d=0,                      d>=L.                          (2.2)
```

The top dimensions are

```text
L odd:   m_0=m_1=(L-1)/2,
L even:  {m_0,m_1}={L/2-1,L/2}.                            (2.3)
```

### Proof

Delete additionally the last `j`-column.  After translating
`(s,r)->(s-1,r-1)`, the remaining points are exactly a full checkerboard of
parameter `L-1`.  Note 202 therefore makes evaluation in degree at most
`L-2` injective on this core, and hence on the larger proper checkerboard.

In the other direction, the proper checkerboard is a subset of a full
parameter-`L` checkerboard.  Evaluation in degree at most `L-1` on the full
checkerboard is an isomorphism, so coordinate projection makes evaluation
onto the proper subset surjective.  Counting that subset gives (2.3), and
(2.2) follows. QED.

Let `C_epsilon` be the associated graded coordinate algebra.  Its Hilbert
numerator is

```text
(1-t)^2 H_C(t)
 =1-(L-m)t^(L-1)+(L-1-2m)t^L+m t^(L+1).        (2.4)
```

### COROLLARY 2.2 -- REGULARITY AND THE LAST-SHIFT BOUND

For either checkerboard associated graded algebra and its homogeneous ideal,

```text
reg(C_epsilon)=L-1,       reg(I_epsilon)=L.       (2.5)
```

Consequently every minimal generator of `I_epsilon` has degree at most `L`
and every first syzygy has degree at most `L+1`.

### Proof

For a finite-length graded algebra, regularity is the largest degree with a
nonzero graded component, which is `L-1` by (2.2).  The exact sequence
`0->I_epsilon->S->C_epsilon->0` gives `reg(I_epsilon)=L`.  The standard
shift characterization of regularity in a minimal free resolution gives the
two bounds. QED.

Formula (2.4) predicts the sharper Betti tables seen in exact calculations,
but the Hilbert numerator alone does not exclude a generator--syzygy pair of
the same degree; no such cancellation is assumed here.  The proved last-shift
bound is all that the subsequent comparison needs.  After substitution by
the degree-`B` Cartesian grid polynomials, the comparison model has last
shift at most `(L+1)B`.

## 3. The proper-rectangle dimension crossing

Before finite-source saturation, the candidate increment at order `q` is

```text
h_L^-(q)=2L-1+2q-2 floor((3 floor(q/B)+1)/2).                (3.1)
```

Let `T_L^-` be the first integer for which

```text
sum_(q<T_L^-) h_L^-(q) >= D_L^-.                            (3.2)
```

### THEOREM 3.1 -- CLOSED PROPER CROSSING

For `L>=2`,

```text
T_L^-=L(2L+1)-1-floor((L-2)/4)-1_(L=5).                    (3.3)
```

### Proof

The proposed `T` consists of `L-1` complete blocks and a final segment of
length `B-1-floor((L-2)/4)`, with the stated one-step correction at `L=5`.
Summing (3.1) blockwise and writing `L=4k+s` gives, respectively, the
nonnegative overshoots

```text
s=0: 37k^2+12k+1,
s=1: 53k^2+42k+9       (k>=2),
s=2: 5k^2+16k+8,
s=3: (3k+4)(7k+6),                                     (3.4)
```

while removing the last order gives positive deficits

```text
s=0: 27k^2-10k-2,
s=1: 11k^2-8k-4        (k>=2),
s=2: 59k^2+50k+7,
s=3: 43k^2+52k+13.                                    (3.5)
```

The finite cases `2<=L<=5` are direct substitutions; at `L=5` the
uncorrected preceding order already crosses, producing the indicator in
(3.3).  This proves minimality. QED.

## 4. Reflection lands before the first grid overlap

Use the comparison-model duality shift

```text
S_L=(L+1)B-2.                                             (4.1)
```

The reflected order paired with the last proper-rectangle layer is

```text
q_L^-=S_L-(T_L^--1)
     =B+floor((L-2)/4)+1_(L=5).                            (4.2)
```

Hence, for every `L>=2`,

```text
B<=q_L^-<2B.                                               (4.3)
```

This is the decisive improvement over the full finite-source crossing:
the reflected class lies in the second frequency block.  By note 86, the
grid ideal there splits uniquely as

```text
P_B(u)A direct_sum P_B(v)C,                                (4.4)
```

because the first overlap `P_B(u)P_B(v)` begins only at order `2B`.

## 5. Exact finite evidence

The script

```text
tools/analyze-proper-subrectangle-saturation.py              (5.1)
```

computes actual characteristic-zero certificates modulo `1000003`.  For
the width `L-1` rectangle it gives

```text
L                         2    3    4    5
candidate T_L^-           9   20   35   53
actual saturation        10   20   35   53
margin below H_L-1        2    3    4    6.                 (5.2)
```

Thus the only small fold-back is `L=2`; every tested degree `L>=3` is
maximal rank at the first dimension crossing.

## 6. Reduced universal target

### TARGET PROPER-RECTANGLE SECOND-BLOCK COMPARISON

For `L>=3`, extend the checkerboard Rees comparison of Section 2 over the
two canonical summands (4.4) and prove that its mapping cone has no homology
at the paired orders

```text
(T_L^--1,q_L^-).                                           (6.1)
```

This target is narrower than the full missing-edge comparison:

1. the local amplitude regularity and all Betti shifts are explicit;
2. `q_L^-<2B`, so no lower/upper grid-overlap class can exist;
3. the arbitrary-rectangle cone transition is already a chain
   automorphism by note 204;
4. second-block strictness on each chart is proved in note 87.

Only compatibility of the proper-checkerboard Rees resolution with those
two chart summands remains.  Once it is proved, duality gives full rank of
`J_L^-(T_L^-)`, hence also at `H_L-1`.  By note 169 this proves single-edge
observability of the last kernel.  The `L=1,2` cases remain covered by their
exact certificates.

This route avoids the unknown mixed Rees--Cech torsion of note 212: the
degree bound (4.3) places the proper rectangle strictly before the first
possible mixed grid term.
