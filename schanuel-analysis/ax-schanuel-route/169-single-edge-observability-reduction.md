# Single-edge observability of the terminal kernel

## 1. Restriction to an amplitude edge

Use the rectangular Appell source

```text
A_L=span{U^i V^j exp(kX+ell Y):
         0<=i,j<=L, 0<=k,ell<=2L}.             (1.1)
```

Let `A_<Q` be the complete coefficient map in radial orders `q<Q`.  Its
kernel agrees with the kernel of the selected central rows by preterminal
saturation.  Denote it by

```text
K_Q=ker A_<Q.                                   (1.2)
```

For example, restriction to the amplitude edge `i=0` is the coordinate
map

```text
rho_0:K_Q -> span{U^0V^j exp(kX+ell Y)}.        (1.3)
```

### THEOREM 1.1 -- MISSING-EDGE EQUIVALENCE

The following are equivalent:

1. `rho_0` is injective;
2. the restriction of `A_<Q` to the complementary columns `1<=i<=L`
   has full column rank;
3. no nonzero preterminal relation is divisible by `U` in its amplitude
   coefficient rectangle.

### Proof

A vector in `ker rho_0` has zero coordinates on every `i=0` column, so it
is exactly a vector supported on the complementary columns.  It belongs to
`K_Q` precisely when it is in the kernel of the restricted matrix.  This
proves the equivalence of 1 and 2.  Factoring the common amplitude monomial
`U` identifies complementary support with statement 3.  QED.

The same statement holds for all four sides `i=0,L` and `j=0,L` by the
rectangle reflections.

## 2. Exact certificates through degree five

The script

```text
tools/analyze-terminal-boundary-basis.py        (2.1)
```

computes `K_Q`, restricts it to each side separately, and also finds the
first radial cutoff at which the missing-edge matrix has full column rank.
Over `F_1000003` the result is

```text
L   Q_L   dim K_Q   rank on each single side   missing-edge saturation
1    5       9                 9                          5
2   14      17                17                         13
3   27      23                23                         24
4   44      13                13                         40
5   64     116               116                         60.              (2.2)
```

Every displayed rank is an exact characteristic-zero certificate.  In
particular, any one amplitude side already detects the complete terminal
kernel in all five tested degrees; the union of three sides is unnecessary
for injectivity.

The pure Hilbert count predicts missing-edge saturation orders

```text
4,12,24,40,59,                                  (2.3)
```

so it is sharp for `L=3,4` and early by one order for `L=1,2,5`.  Hence an
unqualified assertion that the rectangular map always saturates at the
first dimensionally possible order is false.  The required theorem is the
weaker strict inequality `S_edge(L)<=Q_L`, which all certificates satisfy.

## 3. Rectangular maximal-rank target

Deleting one side leaves

```text
L(L+1)(2L+1)^2                                 (3.1)
```

columns.  The coefficient rows are still given by the elementary Appell
formula of note 152; only the amplitude rectangle changes from
`(L+1) by (L+1)` to `L by (L+1)`.

### TARGET MISSING-EDGE RECTANGLE SATURATION

For every `L>=1`, the Appell coefficient map on

```text
1<=i<=L, 0<=j<=L, 0<=k,ell<=2L                (3.2)
```

has full column rank using rows of radial order `<Q_L`.

Equivalently, every single-side restriction `rho_0` is injective on the
terminal kernel.

This target is strictly narrower than the former global terminal incidence
identity.  It is a rectangular Birkhoff interpolation theorem with no
corner sign gluing: one may choose any one side and discard the other
three.

## 4. Consequence for the Jacobi comparison

Assume `MISSING-EDGE RECTANGLE SATURATION`.  Then `K_Q` is canonically
realized as a subspace of the data on one amplitude edge.  On that edge:

1. the amplitude Wronskian is unimodular by note 146;
2. the induced amplitude transfer has the simple spectrum `0,...,L` by
   note 147;
3. the spectral frequency operator has the boundary commutator computed
   in note 167;
4. every formal gauge changes its conormal class only by a unit by note
   168.

Thus the global Cech incidence problem can be replaced by a one-sided
filtered comparison: identify the image `rho_0(K_Q)` with the consecutive
Hahn/Jacobi spectral band and identify the first quota character with its
endpoint cyclic vector.  The endpoint determinant of note 156 then proves
the pointed terminal minor.

### REDUCTION 4.1 -- ONE-SIDED TERMINAL COMPARISON

Full terminal nonvanishing follows from:

```text
MISSING-EDGE RECTANGLE SATURATION
  + EDGE SPECTRAL-BAND IDENTIFICATION
  + ENDPOINT-JACOBI-VANDERMONDE.                (4.1)
```

The first item is now an explicit rectangular rank theorem; the second is
a one-edge filtered statement.  No alternating three-edge Cech sign
identity is needed if the single-edge injection is proved.

## 5. Boundary

The computations (2.2) do not prove the all-degree rectangular theorem.
They do prove that single-edge observability is the correct stronger
pattern through every currently accessible exact degree and that it has
positive radial margin from degree two onward.  A proof must retain the
finite Hahn fold-back; an unreduced leading-monomial matching is ruled out
by note 106.

### Later exact cutoff ledger

Note 198 proves

```text
Q_L=floor((8L^2+11L+4)/4)
```

It also proves that the pure Hilbert crossing in (2.3) is exactly
`P_L=Q_L-L` for every `L`, and that at the full terminal cutoff the central
rows exceed the missing-edge column count by
`(L+1)(2L+1)^2-g_L=4L^3+O(L^2)`.  Hence the remaining obstruction is finite
regularity, not a dimension count.
