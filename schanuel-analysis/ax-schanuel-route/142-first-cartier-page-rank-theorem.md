# Rank theorem for the first Cartier page

## 1. Cumulative Bernstein flags

Fix a cover residue `i` and an allowed amplitude exponent `d`.  Let `X_d^i`
be the one-variable frequency fibre in note 141 and put

```text
F_d^i=sum_(d'>=d, d'=i mod 2) X_(d')^i.         (1.1)
```

Write

```text
epsilon_i(d)=((i-d) mod 4)/2 in {0,1},
p_i(d)=(d+2 epsilon_i(d)-i)/4.                  (1.2)
```

### LEMMA 1.1 -- CARTIER ENDPOINT FLAG

In increasing monomial order, `F_d^i` has a consecutive pivot interval
whose left endpoint is `p_i(d)`.  If `d_max` is the largest allowed `d`,
the successive quotient dimensions are

```text
dim F_(d_max)^i=L+1-epsilon_i(d_max),
dim(F_d^i/F_(d+2)^i)=2-epsilon_i(d)             (1.3)
```

for `d<d_max`.

### Proof

By note 141, each fibre is

```text
S^a(1-S)^b K[S]_(<=L-epsilon).                  (1.4)
```

As `d` increases by two, `epsilon` alternates and the two endpoint
vanishing orders change by one and then two.  Use the exact polynomial
identities

```text
(1-S)K[S]_(<=n)+S K[S]_(<=n)=K[S]_(<=n+1),
(1-S)K[S]_(<=n)+S K[S]_(<=n-1)=K[S]_(<=n+1).   (1.5)
```

after removing the common endpoint factors.  Downward induction on `d`
shows that the pivot interval stays consecutive.  In the even-frequency
step both endpoints expand, adding two pivots; in the odd-frequency step
only one endpoint expands.  The top fibre is a complete Bernstein basis of
size `L+1-epsilon`.  This proves (1.3).  The argument is characteristic
free because every displayed Bernstein change has diagonal coefficient
one.

Choose a complement

```text
E_d^i subset X_d^i,
F_d^i=E_d^i direct_sum F_(d+2)^i.               (1.6)
```

Its pivot degrees are exactly the difference of the two consecutive
intervals in Lemma 1.1.

## 2. Ferrers tensor decomposition

### LEMMA 2.1 -- TRIANGULAR TENSOR FLAGS

For residues `(i,j)`, the leading Cartier source image is

```text
direct_sum_(d_x+d_y>=2L) E_(d_x)^i tensor E_(d_y)^j.  (2.1)
```

### Proof

The source condition is the parity triangle of note 141.  Since
`X_d^i` maps surjectively to `E_d^i` and is contained in
`direct_sum_(d'>=d)E_(d')^i`, tensor products are triangular with respect
to decreasing `(d_x,d_y)`.  Starting at the northeast corner and descending
the Ferrers boundary isolates every summand in (2.1).  Conversely every
term occurring in an original tensor has indices no smaller than its source
indices, so it still satisfies `d_x+d_y>=2L`.  This proves equality and
directness.

Combining (1.3) and (2.1) gives the exact block rank

```text
sum_(d_x+d_y>=2L) delta_i(d_x) delta_j(d_y),    (2.2)
```

where `delta` is the quotient dimension in (1.3).  The elementary sums are
the eight formulas (4.1)--(4.2) of note 141.

## 3. Terminal rows contain the standard pivots

For a standard pivot `(a,b)` in residue `(i,j)`, its cover exponents and
terminal labels are

```text
I=4a+i,       J=4b+j,
q=(I+J-2L)/2,       n=(I-J)/2.                 (3.1)
```

The central terminal row criterion is exactly

```text
q<T_L,
min(I,J)>=floor((3 floor(q/(2L+1))+1)/2).       (3.2)
```

The endpoint intervals in Lemma 1.1 give

```text
0<=q<=7L.                                       (3.3)
```

They also give the following boundary implications, symmetrically in
`I,J`:

```text
I<2  => q<2L+1,
I<3  => q<4L+2,
I<5  => q<6L+3.                                (3.4)
```

On the four possible blocks
`floor(q/(2L+1))=0,1,2,3`, the required depths in (3.2) are respectively
`0,2,3,5`; hence (3.4) proves the angular interval condition.

For `L>=6`, the number of rows accumulated through order `7L` is at most

```text
(7L+1)(16L+1)<(L+1)^2(2L+1)^2,                 (3.5)
```

so the definition of `T_L` gives `T_L>7L`.  Direct substitution in the
same exact rank sum handles `L=3,4,5`.  At `L=2`, `T_L=7L`; its terminal
parity quota contains the remaining top pivots.  Thus every standard pivot
is a selected terminal row for all `L>=2`.

The changes `U<->S` and `V<->T` have identity linear term.  Restricted to
any finite standard-pivot set, their coefficient matrices are triangular
with diagonal one.  Therefore row selection in the original Cartier
coordinates has the same rank.

## 4. The all-degree first-page theorem

### THEOREM 4.1 -- FIRST CARTIER PAGE RANK

For every `L>=2`, the leading ramified terminal matrix has rank

```text
rank_F3 A_0=41L^2-10L+5.                        (4.1)
```

Equivalently, the number of positive ramified Smith exponents is

```text
(L+1)^2(2L+1)^2-(41L^2-10L+5).                 (4.2)
```

For `L=1`, the rank is `30`; the full Bernstein source rank is `36`, and
the six omitted terminal pivots are exactly the six exponent-one Smith
strings.

### Proof

Lemmas 1.1 and 2.1 give the block dimensions.  Their sum is (4.1) by the
even and odd formulas in note 141.  Section 3 proves that the selected
terminal rows realize all these pivots.  The `L=1` statement follows from
the same flag calculation and its explicit terminal quota.

## 5. Verification

The closed-form generator

```text
tools/verify-cartier-flag-formula.py             (5.1)
```

constructs the complement pivot degrees without matrix arithmetic, checks
the eight block sums against (4.1), and tests (3.2).  It reproduces the
exact matrices through `L=10` and the formula/coverage conditions through
`L=100` in the recorded run.  These checks support the symbolic proof; they
are not used in place of Lemmas 1.1--2.1.

The remaining terminal problem begins on the kernel counted by (4.2): one
must prove that all of its mixed-characteristic Bockstein strings terminate.
