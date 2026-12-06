# Artin stability fails exactly by the four boundary defects

## 1. The truncated missing-edge source

Use the missing-edge functions

```text
F_(i,j,c,d)=a^(L+i-j)b^(L-i+j)
             (exp(a^2)-1)^c(exp(b^2)-1)^d(1+ab)^(i+j),
1<=i<=L, 0<=j<=L, 0<=c,d<=2L.                 (1.1)
```

Let `S_L` be their abstract coordinate space and let `R_T` be the span in
`S_L^*` of all coefficient rows `lambda_(q,n)` with `q<T`.  Define the four
truncated source shifts by increasing `i,j,c,d` by one and sending the top
edge to zero.  Denote them by `M_i,M_j,M_c,M_d`.

On the untruncated family put

```text
U=(a/b)(1+ab)=a/b+a^2,
V=(b/a)(1+ab)=b/a+b^2,
A=exp(a^2)-1,
B=exp(b^2)-1.                                  (1.2)
```

Then increasing the corresponding label is exactly multiplication by
`U,V,A,B`.

## 2. Exact coefficient lowering

### LEMMA 2.1 -- FULL-SOURCE PULLBACKS LOWER THE RADIAL ORDER

For every formal series `H`,

```text
[UH]_(q,n)=h_(q,n-1)+h_(q-1,n-1),
[VH]_(q,n)=h_(q,n+1)+h_(q-1,n+1),              (2.1)
[AH]_(q,n)=sum_(r=1)^q h_(q-r,n-r)/r!,
[BH]_(q,n)=sum_(r=1)^q h_(q-r,n+r)/r!.         (2.2)
```

Consequently the pullback of `R_T` by each *untruncated* multiplication in
(1.2) is contained in `R_T`.

### Proof

The two monomials of `U` and `V` give (2.1) by matching the exponents
`a^(L+q+n)b^(L+q-n)`.  Expanding `A` and `B` gives (2.2).  Every row on the
right has radial order at most `q`, proving the filtration statement. QED.

## 3. Boundary commutator

Let `E_i,E_j,E_c,E_d` denote coordinate restriction to the four top edges
`i=L,j=L,c=2L,d=2L`.  If `mu_g` is the matching full-source multiplication,
then for every coefficient row `lambda` one has

```text
M_g^* lambda = mu_g^* lambda
               - E_g^*(E_g mu_g^* lambda).                 (3.1)
```

### THEOREM 3.1 -- ALL FAILURE OF ARTIN STABILITY IS ON THE EDGES

Modulo `R_T`,

```text
[M_g^* lambda]=-[E_g^*(E_g mu_g^* lambda)].                 (3.2)
```

In particular,

```text
(R_T+M_g^*R_T)/R_T
```

is the image of one explicit top-edge defect map.  There is no interior
failure of multiplicative stability.

### Proof

For a non-boundary basis vector, the truncated shift agrees with full
multiplication.  On the top edge the former is zero and the latter is the
formal next column, which gives (3.1).  Lemma 2.1 puts the first term on the
right in `R_T`, proving (3.2). QED.

This is the source-shift version of the Newton boundary commutator in note
167.  It also shows why ordinary Macaulay growth is unavailable: `R_T` is a
filtered linear space with a nonzero boundary curvature, not an ideal or a
submodule.

## 4. Exact characteristic-zero certificates

Set

```text
T=H_L-1,
H_L=2L(L+1)+1-floor((L+1)/4).                  (4.1)
```

The script

```text
tools/check-missing-edge-artin-stability.py                    (4.2)
```

computes the quotient ranks in (3.2).  Over `F_1000003` it gives

```text
L    dim(S_L/R_T)    gain from each of i,j,c,d    gain from i+j+c+d
1          2                     0                         0
2          4                     4                         4
3         34                    34                        34
4         42                    42                        42
5         34                    34                        34.             (4.3)
```

The entries for `L=2,3,4` are unchanged over `F_1000033`.  Since all
factorial denominators are units at these primes, every full modular minor
in (4.3) is a characteristic-zero nonzero-minor certificate.

Thus for `2<=L<=5`, any one natural source multiplication generates the
entire missing quotient in one step:

```text
R_T+M_g^*R_T=S_L^*.                              (4.4)
```

The `L=1` exception is finite and already handled directly.

## 5. Consequence for Lin's Artinian strategy

The natural candidate `S_L^*/R_T` cannot be a quotient module for any of
the four source coordinate algebras.  Closing it under even one generator
annihilates the quotient in all tested nontrivial degrees.  Therefore the
standard graded Artin quotient proposed in note 213 cannot be obtained by
declaring `R_T` to be an ideal, nor by saturating it under the natural
source multiplications.

Lin's argument can still control an interior associated-graded model, but
Theorem 3.1 shows that its relative correction is exactly an edge module.
Accordingly, a relative Artin/Macaulay proof encounters the same boundary
map as the one-sided route.  Linear duality gives

```text
all edge-supported functionals surject onto S_L^*/R_T
  <=> the residual kernel is observed on that edge
  <=> the complementary rectangle is saturated.              (5.1)
```

The specific commutator defect in (3.2) factors through the edge-supported
map in (5.1).  Its surjectivity therefore implies edge observability; the
converse additionally requires showing that the rows
`E_g mu_g^*R_T` generate the necessary edge functionals.  That extra edge
generation holds in the certificates (4.3), but is not asserted universally.
Thus Lin's theorem reorganizes the interior Hilbert ledger but does not
bypass the universal edge-observability theorem.

## 6. Next viable target

The boundary defect maps in (3.2) are compatible with the explicit edge
Jacobi operator of notes 147, 156, and 195.  The next step is not to force an
Artin algebra on the quotient, but to identify one defect map, after the
checkerboard/Hilbert--Burch resolution, with the consecutive Hahn/Jacobi
endpoint band.  This simultaneously proves edge observability and supplies
the integral Smith factors needed later for the height bound.
