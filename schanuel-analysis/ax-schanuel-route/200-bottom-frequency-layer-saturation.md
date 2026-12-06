# Exact saturation of the bottom frequency layer

## 1. The bottom collision fibres

In the normalized columns of note 199, set `c=d=0`.  For a fixed amplitude
difference

```text
s=i-j,
```

the common lowest exponent pair is

```text
(P,Q)=(L+s,L-s).                                (1.1)
```

After removing this common monomial, the fibre consists of

```text
(1+ab)^r,       r=i+j,                         (1.2)
```

where the `N_s` distinct values of `r` are given by formula (2.3) of note
199.

### THEOREM 1.1 -- BOTTOM-FIBRE BINOMIAL VANDERMONDE

The coefficient rows

```text
(ab)^h,       0<=h<N_s,                        (1.3)
```

are an isomorphism on the fibre (1.2).  Its matrix is

```text
(binom(r,h))_(0<=h<N_s, r in R_s),             (1.4)
```

and has determinant

```text
product_(r<r' in R_s)(r'-r) /
product_(h=0)^(N_s-1) h! !=0.                  (1.5)
```

### Proof

The coefficient of `(ab)^h` in (1.2) is `binom(r,h)`.  As a polynomial in
`r`, this has degree `h` and leading coefficient `1/h!`.  Evaluation of
the consecutive-degree polynomial basis at the distinct nodes `R_s` is a
Vandermonde matrix, giving (1.5).  QED.

## 2. Global disjointness of the bottom allocation

Returning to `(t,z)` coordinates, multiplication by `(ab)^h=t^h` does not
change the angular character.  Thus the fibre with difference `s` uses

```text
(q,n)=(h,s),       0<=h<N_s.                   (2.1)
```

### THEOREM 2.1 -- BOTTOM FREQUENCY LAYER SATURATION

All missing-edge columns with `c=d=0` admit pairwise disjoint pivots among
the rows `q<L`.  Consequently the complete bottom frequency layer, of
dimension `L(L+1)`, is saturated before radial order `L`.

### Proof

Within one `s`-fibre, Theorem 1.1 gives distinct pivots (2.1).  Fibres with
different `s` have different angular label `n`, so their row sets are
disjoint.  Formula (2.3) of note 199 gives `N_s<=L`, hence every used row
has `q<L`.  Finally

```text
sum_s N_s=L(L+1),                               (2.2)
```

the number of amplitude columns in the layer.  QED.

This is the first global, rather than fibrewise, saturation statement for
the direct missing-edge Appell system.

## 3. Why a single shell cannot replace the radial band

At a fixed radial increment `h`, the bottom fibre (1.2) has only the one
angular row `n=s`; its coefficient vector is

```text
(binom(r,h))_(r in R_s).                       (3.1)
```

Hence its rank is at most one.  Whenever `N_s>1`, no single radial shell
can separate that fibre, regardless of how large the shell order is.

### BARRIER 3.1 -- ONE-SHELL COLLISION ALLOCATION

A proposed global proof which assigns every collision fibre to one radial
order is false already on `c=d=0`.  Consecutive radial Jacobi/Newton strings
are structurally necessary, not merely convenient.

This explains the failures reported by

```text
tools/analyze-missing-edge-collision-shells.py. (3.2)
```

Through `L=4`, its only fibres which never reach full rank on one shell are
the nontrivial bottom fibres `P+Q=2L`; Theorem 2.1 supplies their correct
multi-shell replacement.

## 4. Next induction layer

For `c+d>0`, the factors `Phi(a^2)^c Phi(b^2)^d` introduce the polynomial
`s`-symbols of note 199 in addition to the radial binomial string in `r`.
The remaining global target may therefore be sharpened to:

### TARGET FREQUENCY-LAYER BAND ALLOCATION

Order the source by `c+d`.  Extend the disjoint bottom pivots (2.1)
inductively so that the layer `c+d=C` uses consecutive radial bands and the
polynomial `s`-symbols to avoid all pivots used by lower layers, while
remaining below `Q_L`.

The edge Jacobi operator of notes 147 and 195 is exactly the transfer along
the radial `r`-strings appearing in this induction.  Note 199 supplies the
transverse `s`-symbols.  What remains is their global two-dimensional band
packing.
