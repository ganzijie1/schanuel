# Checkerboard coordinate algebras degenerate to fat points

## 1. Degree filtration on a checkerboard

Let `A_epsilon` be either full amplitude checkerboard of note 202 and put

```text
N=|A_epsilon|=binom(L+1,2).                                  (1.1)
```

Let `I_epsilon subset K[s,r]` be its vanishing ideal and

```text
C_epsilon=K[s,r]/I_epsilon.                                  (1.2)
```

Filter `C_epsilon` by images of total-degree polynomial spaces:

```text
F_d C_epsilon=image K[s,r]_(degree<=d).                       (1.3)
```

### THEOREM 1.1 -- CHECKERBOARD FAT-POINT INITIAL ALGEBRA

For every `L>=1`,

```text
gr_F C_epsilon isomorphic to K[s,r]/(s,r)^L.                 (1.4)
```

Equivalently, the degree initial ideal of `I_epsilon` is

```text
in_degree(I_epsilon)=(s,r)^L.                                (1.5)
```

### Proof

Theorem 1.1 of note 202 says that evaluation induces an isomorphism

```text
K[s,r]_(degree<=L-1) -> K^(A_epsilon).                       (1.6)
```

Consequently, for `0<=d<L`, the restriction to degree at most `d` is
injective and

```text
dim F_d C_epsilon=binom(d+2,2).                              (1.7)
```

At `d=L-1` this dimension is `N=dim C_epsilon`, so the filtration has
already saturated.  Hence

```text
dim gr_d C_epsilon=d+1       for 0<=d<L,
dim gr_d C_epsilon=0         for d>=L.                       (1.8)
```

The associated graded is a quotient of `K[s,r]`.  Its homogeneous kernel
has no element of degree `<L`, while in every degree `>=L` it is the whole
homogeneous component.  The unique homogeneous ideal with these components
is `(s,r)^L`.  This proves (1.4)--(1.5).  QED.

This conclusion is stronger than equality of Hilbert functions: it
identifies the complete associated-graded multiplication algebra.

## 2. Flat Rees family

Form the Rees algebra

```text
Rees_F(C_epsilon)=direct_sum_(d>=0) F_d C_epsilon tau^d.    (2.1)
```

### COROLLARY 2.1 -- CHECKERBOARD-TO-FAT-POINT DEGENERATION

The Rees family is flat over `K[tau]`; its generic fibre is the reduced
checkerboard coordinate algebra and its special fibre is the length-`N`
fat point

```text
K[s,r]/(s,r)^L.                                              (2.2)
```

### Proof

The Rees module embeds in `C_epsilon[tau,tau^(-1)]`, so it is torsion-free
over the PID `K[tau]` and hence flat.  The generic and special fibres are
the standard Rees fibres, with the latter identified by Theorem 1.1.  QED.

Thus each checkerboard is a concrete flat deformation of the standard
two-variable jet triangle; no generic-position argument is involved.

## 2A. Explicit triangular Cartesian resolution

Order the selected anti-diagonals by their lengths `m=1,...,L`, and denote
their `r`-coordinates by `rho_m`.  Their `s`-coordinate sets are nested:

```text
X_m={xi_1,...,xi_m},       X_m subset X_(m+1).                (2.3)
```

More explicitly, one may take

```text
epsilon=0: xi_1,xi_2,... =0,2,-2,4,-4,...,
epsilon=1: xi_1,xi_2,... =1,-1,3,-3,5,-5,...,                (2.4)
```

truncated after `L` terms.  The line coordinates are

```text
epsilon=0: rho_m=m if m even,  2L-m+1 if m odd,
epsilon=1: rho_m=m if m odd,   2L-m+1 if m even.             (2.5)
```

Hence

```text
A_epsilon={(xi_a,rho_m):1<=a<=m<=L}.                         (2.6)
```

### THEOREM 2.2 -- EXPLICIT CHECKERBOARD HILBERT--BURCH MATRIX

For `0<=k<=L`, put

```text
g_k(s,r)=product_(a=1)^k(s-xi_a)
         product_(m=k+1)^L(r-rho_m).                         (2.7)
```

Then `I_epsilon=(g_0,...,g_L)`.  With the total-degree filtration it has
the filtered resolution

```text
0 -> K[s,r](-L-1)^L
  -> K[s,r](-L)^(L+1)
  -> I_epsilon ->0,                                          (2.8)
```

whose column `k`, `0<=k<L`, has the two nonzero entries

```text
s-xi_(k+1),       -(r-rho_(k+1)).                            (2.9)
```

in adjacent rows.

### Proof

Formulae (2.4)--(2.6) follow directly from `s=i-j`, `r=i+j`: a selected
anti-diagonal of length `m` consists of `m` consecutive integers of the
fixed parity, and the new endpoint alternates left and right as `m`
increases.

At a point `(xi_a,rho_m)` with `a<=m`, the polynomial `g_k` vanishes: if
`m>k`, its second product contains `r-rho_m`; if `m<=k`, then `a<=k` and
its first product contains `s-xi_a`.  Thus all `g_k` lie in `I_epsilon`.
The adjacent identity

```text
(s-xi_(k+1))g_k=(r-rho_(k+1))g_(k+1)                       (2.10)
```

gives the bidiagonal matrix (2.9).  Its maximal minors are exactly the
`g_k`, up to sign, and they have no common factor, so their ideal has grade
two.  Hilbert--Burch proves exactness of (2.8).  Its quotient has length
`binom(L+1,2)`, equal to the number of checkerboard points.  The inclusion
`(g_0,...,g_L) subset I_epsilon` is therefore equality.  QED.

The shifts in (2.8) refer to this filtration; the affine factors are not
homogeneous before Rees homogenization.  Homogenize (2.9) with a Rees
parameter by replacing its entries with

```text
s-tau xi_(k+1),       -(r-tau rho_(k+1)).                    (2.11)
```

At `tau=1` this is the checkerboard resolution; at `tau=0` it is the
standard Hilbert--Burch matrix of `(s,r)^L`.  Thus Corollary 2.1 has an
explicit free resolution over `K[tau]`: there is no hidden local Rees
torsion and no Betti jump.

### THEOREM 2.3 -- OPPOSITE-CHECKERBOARD REFLECTION

The affine involution

```text
jmath(s,r)=(1-s,2L+1-r)                                     (2.12)
```

maps `A_0` bijectively to `A_1`.  With the orderings (2.4)--(2.5),

```text
xi_a^(1)=1-xi_a^(0),
rho_m^(1)=2L+1-rho_m^(0).                                   (2.13)
```

It carries the Hilbert--Burch resolution of one checkerboard to the
reflected resolution of the other and extends over the Rees parameter.

### Proof

After extracting the common missing-edge factor, an amplitude monomial is
indexed by `0<=i'<=L-1`, `0<=j<=L`.  Its Gorenstein complement is

```text
(i',j)->(L-1-i',L-j).                                      (2.14)
```

In the original checkerboard coordinates `s=i'+1-j` and `r=i'+1+j`, this
is exactly (2.12).  Direct substitution in (2.4)--(2.5) gives (2.13).
Each factor in (2.7) is therefore carried, up to sign and reversed
coordinate labels, to the corresponding factor for the opposite parity.
The same statement holds for the homogenized entries (2.11), proving the
resolution and Rees claims.  QED.

Thus the flat degeneration retains the odd-socle parity exchange of note
204 at chain level; the two fat-grid copies are paired, not independent.

## 3. Frequency-grid globalization

After the binomial spectral transform, the `B by B` frequency nodes are
distinct.  The Chinese remainder decomposition separates their local
amplitude coefficient algebras.  Apply Corollary 2.1 at every node and in
both parity sectors.

### THEOREM 3.1 -- TWO-PARITY FAT-GRID ASSOCIATED GRADED

The associated graded of the missing-edge collision algebra is the direct
sum of two parity copies of the order-`L` fat-point scheme supported on the
`B by B` frequency grid.  Its length is

```text
2 B^2 binom(L+1,2)=L(L+1)B^2.                               (3.1)
```

### Proof

Chinese remainder is exact for the distinct grid nodes and commutes with
the finite Rees construction.  Theorem 1.1 identifies every local special
fibre with `(s,r)^L`; summing over the two checkerboards and all `B^2`
nodes gives the asserted module and length.  QED.

This proves the local/source associated-graded clause of the fat-grid
comparison in note 208.  The two-copy complete-intersection-power model is
therefore canonical at the Rees special fibre, even though the actual
filtered Hilbert function can differ after global frequency relations
enter.

## 4. Resolution consequence

The special fibre has the Hilbert--Burch resolution of note 208 at each
parity, while the generic checkerboard fibre has the Newton line-factor
basis from note 202.  Since the Rees family is flat, their free resolutions
have the same Euler characteristic and total length.  The only possible
failure of a filtered resolution lift is homology supported at the Rees
parameter `tau=0`, equivalently a differential in the comparison spectral
sequence.

At the reflected order `q_0<B`, note 210 proves that the actual frequency
grid has no annihilator relation and that the complete amplitude Wronskian
fits in the available depth for `L>=3`.  Therefore the Rees comparison has
no local torsion there.  Combined with note 209, the remaining terminal
problem is reduced to whether this locally trivial Rees family acquires a
global cone-chart Cech torsion class.

### TARGET REES-CECH TORSION VANISHING

For `L>=3`, prove that the checkerboard Rees family remains torsion-free
after gluing the lower and upper cone charts at the paired orders
`(q_*,q_0)`.  By notes 74 and 204, any failure must be supported at the cone
vertex and compatible with the opposite-parity Gorenstein pairing.

This is now a statement about one explicit flat family and its chart
gluing, rather than an unspecified analogy with powers of a complete
intersection.
