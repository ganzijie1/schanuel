# Conditional missing-edge reflection and the global gluing gap

## 0. Audit status

The local ingredients in this note are proved in notes 204 and 208--211, but
the original version promoted their global assembly to a theorem without
constructing the required filtered chain map on overlaps.  Local exactness,
vanishing of the ordinary punctured-cone `H^1`, and preservation of the
duality shift do **not** by themselves exclude Rees torsion in the totalized
comparison complex.  Accordingly, Lemma 1.1 below is now a `TARGET`, and all
later conclusions are stated conditionally.  Note 213 gives an alternative
Artinian-quotient criterion suggested by Lin's arXiv:2611.01273.

## 1. The paired comparison complex

Let `B=2L+1`.  Combine the following finite filtered complexes:

1. the two opposite-parity checkerboard Hilbert--Burch complexes of note
   211;
2. the `B by B` Cartesian frequency grid and its two-generator
   complete-intersection resolution;
3. the asymmetric amplitude Koszul complex `K_(L,L+1)` of note 204;
4. the lower/upper Weyl--Veronese chart complexes of notes 73--75.

The binomial spectral transform, cone gauges, hyperbola coordinates, and
Weyl--Appell transform give filtered chain maps between the actual Appell
complex and this model.  On the checkerboard source their associated
graded map is Theorem 3.1 of note 211.

### TARGET 1.1 -- EXISTENCE AND SELF-DUALITY

These maps assemble to a finite filtered comparison complex `C_L` with the
following properties:

```text
gr C_L = two parity copies of the order-L fat-grid complex,   (1.1)
C_L^vee isomorphic to C_L((L+1)B-2),                         (1.2)
```

where the duality exchanges the two parity copies.

### Proposed construction and missing check

On each frequency primary component, Theorem 2.2 of note 211 supplies an
explicit filtered free resolution and hence a chain map to the fat-point
Hilbert--Burch resolution.  Chinese remainder glues these maps over the
distinct grid nodes, proving (1.1).

The lower and upper chart maps are the finite unitriangular maps of notes
75 and 88.  Their overlap is the chain automorphism of note 204, so they
assemble rather than merely agree on associated graded.  Note 74 removes
punctured-cone `H^1`; the arbitrary-rectangle Koszul resolution of note 204
is the complete vertex correction.

The frequency power resolution has last shift `(L+1)B` by note 208, hence
the quotient duality shift `(L+1)B-2`.  The opposite checkerboard
reflection of Theorem 2.3 in note 211 and the odd amplitude socle of note
204 exchange parity.  Finally, note 209 proves that every gauge used above
transports the Frobenius pairing without changing its shift or character.
This proves the local statements and the expected shift.  What remains is an
explicit overlap chain map showing that the Rees deformation, the Weyl--Appell
transition, and the selected row filtration commute before passing to
associated graded.  Until that square is constructed, (1.1)--(1.2) are not a
proved global assertion.

## 2. Exactness at the reflected order

Put

```text
q_*=H_L-1,
q_0=(L+1)B-2-q_*=B-r_L-1.                                 (2.1)
```

For `L>=3`, note 210 proves

```text
L<=q_0<B.                                                    (2.2)
```

### CONDITIONAL LEMMA 2.1 -- REFLECTED COMPARISON ACYCLICITY

Assuming Target 1.1 and strict compatibility with the row filtration, for every
`L>=3`,

```text
H(C_L)_(q_0)=0.                                              (2.3)
```

### Proof

Because `q_0<B`, no frequency annihilator `P(D)` occurs.  The tensor
Vandermonde argument in Theorem 2.1 of note 210 makes the actual frequency
rows independent on the complete Cartesian grid.

Because `q_0>=L`, the reflected slice contains the entire amplitude
Wronskian range.  Equivalently, the checkerboard Hilbert--Burch complex
(2.8) of note 211 has reached its saturated coordinate algebra: its
regularity is `L-1`, and the degree-`L` generators and their filtered
relations are all visible.  Thus the local comparison on every frequency
primary component is a quasi-isomorphism.

Tensoring with a finite frequency packet preserves exactness.  The two
angular charts glue without `H^1` by note 74, and the only vertex term is
the exact asymmetric Koszul correction of note 204.  Therefore no local,
overlap, or vertex homology remains, proving (2.3).  QED.

## 3. Reflection to the terminal layer

### CONDITIONAL LEMMA 3.1 -- TERMINAL COMPARISON ACYCLICITY

Under the hypotheses of Conditional Lemma 2.1, for every `L>=3`,

```text
H(C_L)_(q_*)=0.                                              (3.1)
```

### Proof

By Lemma 1.1, homology at order `q_*` is perfectly dual to opposite-parity
homology at order `(L+1)B-2-q_*=q_0`.  The latter vanishes by Theorem 2.1.
QED.

Consequently all three targets isolated in notes 206--208 hold for
`L>=3`:

1. the last pre-crossing kernel has natural cohomology;
2. its constant-amplitude corner pairing is nondegenerate;
3. the consecutive endpoint minor is nonzero.

The second statement is the socle-separation form of Theorem 2.3 in note
207; the third is its row-dual form.

## 4. Missing-edge saturation

### CONDITIONAL THEOREM 4.1 -- MISSING-EDGE RECTANGLE SATURATION

Assuming Target 1.1, for every `L>=1`, the coefficient map on

```text
1<=i<=L,       0<=j<=L,       0<=c,d<=2L                     (4.1)
```

has full column rank using radial orders

```text
q<H_L,
H_L=2L(L+1)+1-floor((L+1)/4).                               (4.2)
```

In particular it has full column rank at the terminal cutoff `Q_L`.

### Proof

For `L>=3`, Theorem 3.1 identifies the actual terminal comparison with the
exact fat-grid model.  The reflected first-block map is injective by note
210, so its dual terminal map kills the complete residual kernel.  Lemma
2.1 of note 206 then gives full column rank at `H_L`.

The cases `L=1,2` are the exact characteristic-zero certificates in notes
169 and 206; `L=2` includes the two-dimensional finite fold-back correction
and is intentionally not inferred from Theorem 2.1.

Finally, note 205 proves `H_L<=Q_L`, with margin `L` or `L-1`.  Hence rank
at `H_L` implies rank at `Q_L`.  QED.

## 5. Consequence for the terminal comparison

Once Target 1.1 is proved, the first item in Reduction 4.1 of note 169 closes.
Full terminal nonvanishing would then reduce to the two remaining one-edge
statements:

```text
EDGE SPECTRAL-BAND IDENTIFICATION
 + ENDPOINT-JACOBI-VANDERMONDE.                               (5.1)
```

The second item is the filtered identification between the observed edge
kernel and the consecutive Hahn/Jacobi primary band; note 156 proves the
endpoint determinant once that identification is made.  No further
missing-edge rank hypothesis is needed.

## 6. Claim boundary

The finite computations through `L=5` and all local comparison statements are
unconditional.  Universal finite-source missing-edge saturation still depends
on Target 1.1, or on the Artinian residual-quotient substitute in note 213.  It
therefore remains open, as do the full terminal determinant, pointed anchor
estimate, arithmetic height inequality, and Schanuel's conjecture.
