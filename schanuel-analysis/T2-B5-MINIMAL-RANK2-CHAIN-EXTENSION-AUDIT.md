# T2 B=5 minimal rank-two chain extension audit

Date: 2026-11-27

## 1. Verdict

The fixed `B=5` second Pluecker direction can be propagated through the
entire existing post-defect chain without an intermediate rank loss.  At
`B=5` the central defect is already at the last post-defect fibre, so there
is no changing-mode arrow between the defect output and the bottom cap.

The first exact obstruction is the bottom return.  On the primitive
rank-two lattice

```text
P_*=[p_5^prim,q_*]:Z^2 -> Lambda^2 Z^10,             (1.1)
```

the primitive actual bottom row `beta_5` restricts to a row of content
exactly `72`.  Consequently, for every integral second alternating row
`ell`,

```text
det [beta_5 P_*; ell P_*] is divisible by 72.         (1.2)
```

No second row can make a primitive rank-two return while retaining the
literal `beta_5`.  This is a strict all-row no-go, not a failed search.

The bound is sharp.  An explicit integral row `ell_*` gives restriction
Smith form `(1,72)`.  Saturating the restricted `beta_5` direction produces
an integral ambient row `beta_5^sat` and

```text
det [beta_5^sat P_*; ell_* P_*]=1.                   (1.3)
```

Thus the minimal finite repair is a once-paid bottom index `72`, in addition
to the previously identified new top exterior source line.  The local
weighted Gram remains positive throughout.

This still does not close the T4 interface.  The T2 top lines are
`tau_5,sigma_*`, whereas the `q=1` Gamma quotient has top-colour labels and
the actual T4 grade packet has labels `E_0,E_1`.  No label-preserving chain
map among these objects is emitted.  Moreover the T2 bottom return has Smith
`(1,72)`, while the `{3,6}` node matrix has Smith `(1,3)`; they are not
integrally equivalent.

```text
B5_POST_DEFECT_CHANGING_MODE_STEPS: ZERO
B5_RANK2_DEFECT_IMAGE_NONVANISHING: PROVED
B5_ACTUAL_BOTTOM_RESTRICTION_CONTENT: 72
B5_LITERAL_BETA_PLUS_ANY_ROW_PRIMITIVE_RETURN: IMPOSSIBLE
B5_SHARP_LITERAL_BOTTOM_RETURN_SMITH: (1,72)
B5_SATURATED_BOTTOM_RETURN_SMITH: (1,1)
B5_BOTTOM_SATURATION_INDEX: 72
B5_LOCAL_WEIGHTED_CHAIN_GRAM: POSITIVE_DEFINITE
T4_TWO_NODE_RETURN_SMITH: (1,3)
T2_T4_RETURN_RELATIVE_DETERMINANT_FACTOR: 24
Q1_GAMMA_TO_T2_TOP_LABEL_MAP: NOT_CONSTRUCTED
ACTUAL_T4_GRADES_TO_T2_TOP_LABEL_MAP: NOT_CONSTRUCTED
MINIMAL_COMPLETE_EXTENSION: ONE_TOP_LINE_PLUS_BOTTOM_INDEX_72_AND_ONE_ROW
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

## 2. The extended top and defect map

Keep the fixed `B=5` data from
`T2-FIXED-B5-SECOND-PLUCKER-DIRECTION-AUDIT.md`.  The actual determinant
line has generator `tau_5` and defect image `p_5`.  The new rational line is

```text
sigma_*=R_5e_0 wedge R_5e_1 wedge u_0 wedge u_1,
D_5 sigma_*=q_raw,
q_*=11439000 q_raw.                                   (2.1)
```

After saturating both image lines, (2.1) gives the rank-two target (1.1),
whose Smith form is `(1,1)`.  The first line uses the already declared
post-frame content

```text
g_5=2450378146600784085576833106186448422904424       (2.2)
```

once.  The explicit standard-source comparison for the second line has
denominator

```text
d_sigma=49298=2*157^2.                                (2.3)
```

The factor `11439000` in (2.1) selects the primitive target basis and is
part of the based height; it is not charged again as an independent
cokernel after (2.3).

The top rank extension is minimal: the old source is one line, and one new
line makes the defect image rank two.  It is an extension of the full defect
chain, not a new role inside `Gamma^2(Mat_2)`, whose image remains rank one.

## 3. There is no intermediate propagation loss

For `B=5`, the defect colour is `3` and the bottom starts at colour `4` on
incoming mode `4`.  The boundary recursion therefore has no regular
post-defect transition.  The extended chain segment is simply

```text
Z<tau_5,sigma_*> --D_5--> Z<p_5^prim,q_*>
                              --bottom rows--> Z^2.    (3.1)
```

The first arrow is rank two after the declared saturations.  The local
transported exterior Gram restricted to its target is the positive matrix
already computed:

```text
det G_wt
=884346698842033782775226214420356430724326825444563530717629690685531691269261014198230362132143111425315490342955445158959/715822
>0.                                                       (3.2)
```

Thus neither propagation nor weighted positivity is the first failure.  At
larger `B`, a second direction would have to be transported through actual
changing-mode maps and rechecked; no such extrapolation is made here.

## 4. Exact bottom obstruction

The two actual bottom vector covectors at `B=5` are

```text
c_0=(0,0,-61/27,0,-1/144,-1/36,-1/9,0,0,-4/9),
c_1=(0,0,0,3584/9,2/3,8/3,32/3,128/3,-3584/9,0).
```

Their exterior row is `beta_5=c_0 wedge c_1`.  Clearing denominator `243`
and dividing content `2` makes `beta_5` primitive in the ambient integral
dual.  Its restriction to (1.1) is

```text
b=beta_5 P_*
 =(92870746128082648078624681843378474556399010528,
   -990880947720).                                    (4.1)
```

The exact gcd is

```text
gcd(b_0,b_1)=72.                                     (4.2)
```

For every integral row `ell`, the row `ell P_*` is integral.  Expanding the
`2x2` determinant against (4.1) proves (1.2).  Hence the literal bottom row
cannot belong to a primitive rank-two return.

The result is sharp.  Extended Euclid gives

```text
-6100475881 b_0
-571769745001634505115864357772747310671123717 b_1
=72.                                                  (4.3)
```

Set

```text
l_*=(571769745001634505115864357772747310671123717,
     -6100475881).                                    (4.4)
```

Then

```text
det [b;l_*]=72,
SNF([b;l_*])=(1,72).                                  (4.5)
```

Because `P_*` is primitive, it has an integral left inverse `L_*`.  The
checker constructs one exactly from a Bezout combination of its `2x2`
minors.  Therefore

```text
ell_*=l_* L_*                                         (4.6)
```

is an ambient integral alternating row realizing the sharp bound.

## 5. Saturated return and once-paid cost

Since both entries of `b` are divisible by 72, put

```text
b_sat=b/72
 =(1289871474001147889980898358935812146616652924,
   -13762235385),
beta_5^sat=b_sat L_*.                                 (5.1)
```

Then `beta_5^sat` and `ell_*` are ambient integral rows and

```text
[beta_5^sat;ell_*]P_*=[b_sat;l_*] in GL_2(Z).         (5.2)
```

On the selected rank-two target,

```text
(beta_5-72 beta_5^sat)P_*=0.                          (5.3)
```

Thus (5.1) is the saturation of the **restricted return**.  It is not an
identity `beta_5=72 beta_5^sat` on all 45 ambient directions.  The once-paid
bottom Smith cost is exactly 72.

The constructed left inverse is intentionally a proof witness, not a
coefficient-height optimum: the largest displayed ambient row coefficient
has 703 decimal digits.  This is still `O(1)` at fixed `B=5`.  A future
all-parameter provider would need a polynomial-height Hermite/Smith basis,
as supplied abstractly by the fixed-dimensional primitive-lattice theorem,
rather than reuse this unoptimized witness.

The complete fixed-packet ledger is:

| Item | Once-paid owner |
|---|---|
| existing `p_5` line saturation | `g_5`, existing post-frame owner |
| new `sigma_*` standard-source comparison | `49298` |
| joint target `P_*` | no cost, Smith `(1,1)` |
| bottom literal return | index `72`, Smith `(1,72)` |
| local weighted Gram | one archimedean restriction, positive |

The factor 72 is not copied into each top line or each metric coordinate.

## 6. T4 two-node and Gamma interfaces

On the actual T4 grade basis `E_0,E_1`, the nodes `{3,6}` give

```text
C_(3,6)=[1 3;1 6],       SNF(C_(3,6))=(1,3).         (6.1)
```

The literal T2 return (4.5) has Smith `(1,72)`.  Smith invariance rules out
a primitive based identification of these two returned lattices.  Their
determinant ratio is

```text
72/3=24.                                               (6.2)
```

This factor 24 is a relative-index diagnostic, not an additional charge to
be summed with both 72 and 3.  Any actual comparison must choose one
factorization and assign each prime factor once.

There is also an earlier label gap.  The current objects have bases

```text
q=1 Gamma quotient:  top-colour rows (2,0,0),(2,1,0);
actual T4 packet:     production grades E_0,E_1;
extended T2 top:      exterior lines tau_5,sigma_*.
```

No emitted map identifies these labels while intertwining the Gamma chain,
`3I_2` production packet, two-node evaluation, defect map and saturated
bottom return.  Hence the fixed-`B=5` extension closes the local T2 rank-two
linear algebra but not the T4/Gamma same-object interface.

## 7. Reproduction

Run:

```powershell
python computations/check_t2_b5_minimal_rank2_chain_extension.py
```

The checker reconstructs the fixed rank-two lattice and weighted Gram,
proves the gcd-72 universal obstruction, constructs the sharp second row and
an exact integral left inverse, and verifies the T4 Smith mismatch.  No
growing totalization is formed.

The excluded Masullo manuscript is not used, cited, or mined.
