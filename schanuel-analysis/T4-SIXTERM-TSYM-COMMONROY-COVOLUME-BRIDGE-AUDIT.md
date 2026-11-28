# T4 six-term TSym Hodge--Common--Roy covolume bridge audit

Date: 2026-11-27

## 0. Verdict

The positive Hodge metric on

```text
H_h=Sym^h(V^*)=Hom(TSym^h(V),Z),       rank(H_h)=h+1,
```

and its explicit Tate determinant line do **not** directly imply

```text
log covol(Q_N)=O(h^2)                                  (0.1)
```

for the actual rank-one Common--Roy quotient

```text
Q_N=ker_Z(B_N)/ker_Z(A_N),       A_N=[B_N;c_N].        (0.2)
```

They are presently metrics on different objects.  The TSym audit constructs
the bottom Hodge lattice `H_h`, its Gram and its determinant.  It does not
construct an actual relation-conditioned rank-`h+1` quotient containing
`Q_N`, nor a based map from such a quotient to `H_h`.

Even after a rank-`h+1` vector quotient is supplied, its determinant controls
only the product of its quotient singular values.  It does not control the
zeroth Hasse/Common--Roy factor without an identified transverse rank-`h`
lattice.  The exact missing diagram is

```text
0 -> T_N ---------> Q_N^vec --------p_0--------> Q_N -> 0
     |Theta_T          |Theta_H                      |Theta_0
     v                 v                            v
0 -> H_h^(>0) ----->   H_h   --------ev_0-------> Z e_0 -> 0,   (0.3)
```

where the top row must be built from the **same selected `P_N`, actual
relation prime, saturated Rees/four-face endpoint and actual source
columns** as (0.2).  The vertical arrows must be based integral maps, or
controlled isogenies with every local index recorded, and the pullback Hodge
metric must agree with the actual coefficient metric up to `O(h^2)`.

With quotient metrics, (0.3) would give the determinant identity

```text
det Q_N^vec = det T_N tensor det Q_N,
log covol(Q_N)
 =log covol(Q_N^vec)-log covol(T_N)+Err(Theta).        (0.4)
```

The TSym/Tate formula bounds the first term only after `Theta_H` exists.  It
does not supply the second term or `Err(Theta)`.  In particular, positivity
of the Hodge Gram and the equality of ranks do not construct (0.3).

```text
TSYM_HODGE_GRAM_POSITIVE:                         PROVED
TSYM_TATE_DETERMINANT_COST:                       O(h^2)
SYNCHRONIZED_POWER:                               6/5 < 27/20
ACTUAL_RELATION_CONDITIONED_Q_VEC:                NOT CONSTRUCTED
BASED_MAP_Q_VEC_TO_H_H:                           NOT CONSTRUCTED
ZEROTH_COORDINATE_MAP_TO_COMMONROY_Q_N:           NOT CONSTRUCTED
TRANSVERSE_RANK_h_COVOLUME_COMPARISON:            NOT CONSTRUCTED
DIRECT_TSYM_DETERMINANT_IMPLIES_COVOL_Q_N:         FALSE
MINIMAL_MISSING_MAP:                               DIAGRAM (0.3)
LITERAL_CHART_AFTER_COVOL_Q_N:                     AUTOMATIC BY CAUCHY--BINET
SCHANUEL_PROVED:                                   FALSE
```

Thus the TSym Hodge/Tate determinant supports a viable **new rank-`h+1`
adelic determinant route**, as stated in the pointwise reduction audit.  It
does not yet close the old rank-one Common--Roy/FREA route.

## 1. Why a determinant does not bound the selected quotient

For `r>=2`, consider the positive Gram

```text
G_t=diag(t^2,t^(-2),1,...,1).                         (1.1)
```

Its determinant is one for every `t>0`, but the norm of the first based
coordinate is `t`.  Hence a fixed positive determinant and even a fixed
determinant line allow an arbitrarily large selected quotient direction.

The Hodge Gram is more structured than (1.1), but that structure helps only
after an actual map says which Common--Roy direction corresponds to which
Hodge quotient.  Composing a putative identification with a large
nonorthogonal rational shear keeps the determinant character but changes the
selected quotient norm.  A determinant equality therefore cannot replace a
Gram pullback or a controlled condition-number theorem.

The same failure occurs directly for adjacent integer endpoints.  Put

```text
B_H=[1,-H],                  c=[0,1],
A_H=[B_H;c].                                           (1.2)
```

Then all relevant Smith contents and the Common--Roy integer are one:

```text
Delta_1(B_H)=Delta_2(A_H)=a=1.                        (1.3)
```

But `ker_Z(B_H)=Z(H,1)^T`, so in the displayed coefficient metric

```text
covol(Q_H)=sqrt(H^2+1).                               (1.4)
```

An unrelated fixed TSym/Tate determinant cannot bound (1.4).  This example
proves that ranks, primitive constants, Smith data, positivity and an
external determinant line do not imply (0.1).  A based metric comparison is
logically necessary.

## 2. The exact determinant decomposition needed

Write the Hasse dual basis as

```text
H_h=Z e_0 direct-sum H_h^(>0),
H_h^(>0)=<e_1,...,e_h>.                               (2.1)
```

The decomposition need not be orthogonal.  Give the quotient `Z e_0` the
metric induced from `H_h/H_h^(>0)`.  Then the metrized determinant functor
has the exact identity

```text
det_bar(H_h)=det_bar(H_h^(>0)) tensor det_bar(Z e_0). (2.2)
```

No angle term is missing when the quotient metric is used; with a separately
declared coordinate metric the Schur-complement angle must be included.

Suppose (0.3) is a diagram of saturated lattices and the vertical maps are
isomorphisms.  Pull the Hodge metric back along them.  Then (2.2) gives
(0.4) exactly.  For controlled isogenies, the correction is the signed sum
of their finite indices and Archimedean determinant norms.  A sufficient
bound is

```text
|Err(Theta)|
 +|log covol(Q_N^vec)-log covol(H_h)|
 +|log covol(T_N)-log covol(H_h^(>0))|
 =O(h^2).                                             (2.3)
```

Together with the explicit Hodge determinant this would prove (0.1).  The
same statement can be expressed as a commutative determinant square:

```text
det Q_N^vec  ----------------det(Theta_H)------------> det H_h=Lambda_h
     | canonical                                               | canonical
     v                                                         v
det T_N tensor det Q_N --det(Theta_T) tensor det(Theta_0)-->
                         det H_h^(>0) tensor det(Z e_0).        (2.4)
```

Both squares (0.3) and (2.4) are required.  A map only after exteriorization
can hide a nonintegral shear and does not prove preservation of the constant
certificate or the actual Roy columns.

## 3. What the current TSym and production bridges actually provide

The current files prove:

1. the perfect integral pairing
   `TSym^h(V) x Sym^h(V^*) -> Z`;
2. the unitriangular production-Hasse coordinate matrix at `T=3`;
3. the full-rank action `TSym^h(C)^T` with Smith factors
   `(1,168,...,168^h)`;
4. the positive Hodge Gram on `H_h` and its `O(h^2)` determinant;
5. the external raw-to-top arrow into the corrected Gamma/Rees carrier at
   fixed depth.

These data construct the bottom and middle algebra of (0.3), but not its top
row.  Specifically, the raw-to-top arrow is external to the arbitrary-
relation differential; the production Hasse rows have not been proved to
kill the returned relation/four-face boundaries; and the zeroth Hasse row
has not been identified by a based chain map with the actual constant-row
quotient (0.2).

The earliest missing map can be typed as

```text
Theta_H,N:Q_N^vec -> H_h                              (3.1)
```

where `Q_N^vec` must first be defined as a saturated homology quotient of the
actual vector-augmented endpoint.  It must satisfy

```text
ev_0 Theta_H,N = Theta_0 p_0,                         (3.2)
Theta_H,N([q,Zq,...,Z^h q])
 = the certified production-Hasse/TSym section,       (3.3)
```

and it must extend to `Theta_T,N` on the kernels in (0.3).  Equations
(3.2)--(3.3), finite saturation and the Gram pullback are not consequences
of the existing unitriangular Hasse matrix.

## 4. Homogeneity confirms that the two current routes are distinct

Under an integral coefficient rescaling `P_N -> dP_N`, the rank-one
Common--Roy generator has weight one, while the full `h+1` top exterior has
weight `h+1`:

```text
a_N(dP_N)=d a_N(P_N),
s_N^top(dP_N)=d^(h+1)s_N^top(P_N).                    (4.1)
```

Therefore a functorial direct comparison between the present rank-one line
and the full TSym determinant must carry a compensating factor of weight
`h`.  Diagram (0.3) explains exactly where such a factor would live: in the
transverse determinant `det T_N`.  Omitting `T_N` is the same homogeneity
error as identifying the full Wronskian determinant directly with `a_N`.

This does not obstruct the new pointwise rank-`h+1` route.  That route keeps
the full top section and its weight `h+1`, and seeks an adelic product
formula on `Lambda_h`.  It only obstructs using that determinant as a direct
bound for the old weight-one quotient without the transverse exact sequence.

## 5. Consequence for literal FREA

If (0.3) and (2.3) were proved, then (0.1) would feed directly into the
Cauchy--Binet selector:

```text
min_(E_J!=0) log(a_N ||x_J||_2/|E_J|)
 <=log covol(Q_N)+(1/2)log(n-s).                      (5.1)
```

The ordinary multiplier-evaluation comparison adds only
`O_G(E+log n)=N^(6/5+o(1))`.  Hence `O(h^2)=N^(6/5+o(1))` would be safely
subcritical and would close the literal one-chart contradiction.

At present (5.1) is a proved implication whose premise is absent.  The
Hodge determinant alone cannot be inserted as `log covol(Q_N)` because that
would silently set both the transverse determinant and the comparison error
in (0.4) to zero.

The two legitimate next targets are therefore:

1. **rank-one route:** construct (0.3), including the transverse based
   lattice and Gram pullback, then use (5.1);
2. **rank-`h+1` route:** construct the pointwise adelic identification of the
   full Roy/Rees top exterior with the Tate line `Lambda_h`, without
   descending it to `Q_N`.

The second route requires fewer quotient maps and is the interface proposed
by `T4-SIXTERM-POINTWISE-ADELIC-DETERMINANT-REDUCTION.md`.  It still lacks
the actual relation/four-face based attachment at every place.

## 6. Reproduction

Run

```text
python computations/check_t4_sixterm_tsym_commonroy_covolume_bridge.py
```

The checker verifies the fixed-determinant/variable-coordinate obstruction,
the unit-Smith adjacent family with unbounded Common--Roy covolume, exact
metrized determinant factorization in a nonorthogonal Gram, the homogeneity
weights and the synchronized exponent margin.

