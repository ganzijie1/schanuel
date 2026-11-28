# T4 two-node / B=5 T2 actual integral comparison audit

Date: 2026-11-27

## 1. Verdict

Using the actual matrices, not only their Smith forms, gives a sharp
two-part answer.

In the category of unlabelled integral rank-two lattices, an exact commuting
diagram exists.  A unimodular shear of the T2 top basis makes the comparison
integral, and the bottom comparison has Smith form `(1,24)`.  Thus the
abstract relative index `72/3=24` is attained by an actual matrix.

In the labelled category required by the current Schanuel construction, the
diagram is not constructed.  The identity comparison from production grades
`(E_0,E_1)` to T2 lines `(tau_5,sigma_*)` gives a nonintegral bottom matrix;
all signed permutations fail as well.  The successful shear replaces the
second T2 line by `-tau_5+sigma_*`, so it does not preserve the three declared
label systems.

Saturating the T2 bottom return produces a primitive bottom comparison, but
only by replacing the literal ambient row `beta_5` by `beta_5^sat`.  The two
rows agree after restriction up to the factor 72; they are not equal in the
ambient 45-dimensional dual.  Saturation therefore does not preserve literal
`beta_5` ownership.

```text
ACTUAL_LITERAL_COMMUTING_DIAGRAM_AFTER_GL2_SHEAR: CONSTRUCTED
IDENTITY_LABEL_COMPARISON_INTEGRAL: FALSE
SIGNED_PERMUTATION_LABEL_COMPARISON_INTEGRAL: FALSE
MINIMAL_RELATIVE_COMPARISON_SMITH: (1,24)
RELATIVE_2_PRIMARY_INDEX: 8
RELATIVE_3_PRIMARY_INDEX: 3
LITERAL_INDEX_FACTORIZATION: 72=3*24
SATURATED_BOTTOM_PRIMITIVE_COMPARISON: CONSTRUCTED
SATURATED_TOP_COMPARISON_SMITH: (1,3)
SATURATED_BOTTOM_COMPARISON_SMITH: (1,1)
SATURATION_PRESERVES_LITERAL_BETA5_OWNERSHIP: FALSE
LABEL_PRESERVING_E_T_T2_CHAIN_MAP: NOT_CONSTRUCTED
FIRST_REMAINING_OBSTRUCTION: LABEL_OWNERSHIP
SCHANUEL_PROVED: FALSE
```

## 2. The three actual bases and maps

Use column coordinates throughout.  The production grade lattice is

```text
Y=Z<E_0,E_1>.
```

Evaluation at the Gamma/Kummer toric labels `(t_3,t_6)` is the actual matrix

```text
             E_0 E_1
C_(3,6) = [   1   3 ]   : Y -> Z<t_3,t_6>,
          [   1   6 ]
det C_(3,6)=3.                                           (2.1)
```

For the fixed `B=5` T2 packet, the top basis is
`(tau_5,sigma_*)`, transported to `(p_5^prim,q_*)`.  The literal bottom rows
`(beta_5,ell_*)`, restricted to this target, give

```text
R = [ 92870746128082648078624681843378474556399010528   -990880947720 ]
    [   571769745001634505115864357772747310671123717     -6100475881 ]

  : Z<tau_5,sigma_*> -> Z<beta_5,ell_*>,                 (2.2)
```

with `det R=72` and `SNF(R)=(1,72)`.  These entries are reconstructed from
the actual 45-by-2 primitive target `P_*`, not chosen from a Smith normal
form.

We seek integral matrices `A,B` in

```text
 Z<E_0,E_1>       --C-->       Z<t_3,t_6>
      | A                         | B
      v                           v
 Z<tau_5,sigma_*> --R--> Z<beta_5,ell_*>

                      R A = B C.                       (2.3)
```

Here `A` is the top label comparison and `B` is the returned-lattice
comparison.

## 3. Why the direct label comparison fails

For `A=I_2`, equation (2.3) forces

```text
B=R C^(-1),       C^(-1)=1/3 [ 6 -3; -1 1 ].          (3.1)
```

The second row of `R` is `(2,2)` modulo 3.  Hence the second row of (3.1)
contains thirds.  Explicitly its nonintegral entries are

```text
3430618470009807030695186146636483870127218183/3,
-1715309235004903515347593073318241938113847032/3.
```

This is stronger than a Smith mismatch: the unique direct comparison is not
an integral map.

Write `A=[[a,b],[c,d]]`.  Since the second column of `B C` is divisible by
3, reduction of (2.3) gives the exact condition

```text
b+d = 0 (mod 3).                                      (3.2)
```

The first row of `R` vanishes modulo 3, while its second row is `(2,2)`, so
(3.2) is also sufficient for `R A C^(-1)` to be integral.  The second column
of every signed permutation matrix is `+/-e_0` or `+/-e_1`; it never satisfies
(3.2).  Thus relabelling and sign changes cannot repair the diagram.

## 4. Minimal integral comparison after a top shear

The smallest unimodular repair is the shear

```text
A = [1 -1; 0 1],      det A=1.                       (4.1)
```

It sends

```text
E_0 -> tau_5,
E_1 -> -tau_5+sigma_*.
```

Now `B=R A C^(-1)` is the integral matrix

```text
B = [216698407632192845516790924301216440961891340472
     -123827661504110197438166242457837966405492329944]
    [  1334129405003813845270350168136410393599447300
       -762359660002179340154485810363663082928323583]. (4.2)
```

Exact multiplication verifies `R A=B C`, and

```text
det B=24,             SNF(B)=(1,24).                  (4.3)
```

Minimality is immediate from determinants.  If `A` is unimodular, (2.3)
forces

```text
72 det A = 3 det B,
```

so every such comparison has `|det B|=24`.  Equation (4.2) attains it.

This resolves the finite-lattice obstruction after allowing a `GL_2(Z)`
basis change.  It does not resolve label ownership: the shear mixes the two
T2 top lines and no current Gamma/T4/T2 construction declares that mixture
to be the image of the grade `E_1`.

## 5. Exact primary decomposition without double counting

The literal determinant identity is

```text
det R = det B * det C / det A = 24*3=72.              (5.1)
```

Therefore the local allocations are

| prime | node `C` | relative comparison `B` | literal T2 return `R` |
|---|---:|---:|---:|
| `2` | `0` | `3` | `3` |
| `3` | `1` | `1` | `2` |

Equivalently,

```text
24=2^3*3,              72=2^3*3^2.                   (5.2)
```

There are only two valid ledgers:

```text
literal endpoint owner:       72;
factored comparison owners:   3 * 24.
```

One must not charge `72`, `3`, and `24` simultaneously.  The factor 3 in
the node determinant is exactly one of the two 3-primary factors already
inside 72; the other 3-primary factor belongs to the relative comparison.
All three 2-primary factors belong to the relative comparison.

## 6. What saturation changes

Divide the first restricted row of `R` by 72.  With

```text
S = [1289871474001147889980898358935812146616652924  -13762235385]
    [ 571769745001634505115864357772747310671123717   -6100475881],
```

one has `det S=1`.  This is the restriction of the saturated ambient rows
`(beta_5^sat,ell_*)`.

A label-diagonal primitive-bottom diagram is now possible.  Put

```text
A_sat=diag(1,3),
B_sat=S A_sat C^(-1)

 = [2579742948002295779961796717871624306995541233
    -1289871474001147889980898358935812160378888309]
   [1143539490003269010231728715545494627442723315
    -571769745001634505115864357772747316771599598]. (6.1)
```

Then

```text
S A_sat = B_sat C,
SNF(A_sat)=(1,3),       SNF(B_sat)=(1,1).             (6.2)
```

Thus saturation can make the bottom comparison primitive, but determinant
balance forces an index 3 at the top.  No diagram with `S`, `C`, and both
vertical maps unimodular can exist, because `det S=1` and `det C=3`.

More importantly,

```text
(beta_5 - 72 beta_5^sat) P_* = 0,
beta_5 - 72 beta_5^sat != 0                           (6.3)
```

in the ambient 45-dimensional dual.  Hence `beta_5^sat` is a valid owner of
the saturated **restricted** return, not of the literal ambient bottom row.
Using (6.2) after paying the saturation index 72 is legitimate; claiming
that it preserves literal `beta_5`, or then adding a new factor 24, is not.

## 7. Constructed versus still open

Constructed exactly:

- the actual-matrix unlabelled integral diagram (4.1)--(4.3);
- the minimal relative index and its `2`/`3` primary allocation;
- a primitive-bottom saturated diagram with a top index 3;
- the no-go for identity and signed-permutation label maps.

Not constructed:

- a map preserving the individual labels
  `E_0,E_1 -> t_3,t_6 -> tau_5,sigma_*`;
- compatibility of the shear with the Gamma differential, production
  continuation, T2 defect map, and weighted metric;
- preservation of literal ambient `beta_5` after saturation.

The earliest remaining obstruction is therefore semantic/chain ownership,
not abstract integral rank-two comparison.

## 8. Reproduction

Run:

```powershell
python computations/check_t4_two_node_b5_t2_actual_integral_comparison.py
```

The checker reconstructs `P_*`, `beta_5`, `ell_*`, `R`, and `S` from the
existing exact B=5 implementation; verifies both commuting diagrams; checks
all signed permutations; computes Smith factors and primary valuations; and
proves that the saturated ambient row is not the literal `beta_5`.

