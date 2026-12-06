# Closed terminal cutoff and the missing-edge row surplus

## 1. The central-row Hilbert function

Put `B=2L+1`.  At radial order `q`, the selected preterminal central
interval has cardinality

```text
a_L(q)=B+2q-3 floor(q/B)-(floor(q/B) mod 2).    (1.1)
```

This is the increment used by the exact terminal selector.  Write

```text
R_L(Q)=sum_(q=0)^(Q-1) a_L(q),
D_L=(L+1)^2 B^2.                               (1.2)
```

The terminal cutoff is the unique integer `Q_L` such that

```text
R_L(Q_L)<D_L<=R_L(Q_L)+a_L(Q_L).               (1.3)
```

### THEOREM 1.1 -- CLOSED TERMINAL CUTOFF

For every `L>=1`,

```text
Q_L=floor((8L^2+11L+4)/4).                     (1.4)
```

Equivalently, if `L=4k+s`, then

```text
s=0: Q_L=32k^2+11k+1,
s=1: Q_L=32k^2+27k+5,
s=2: Q_L=32k^2+43k+14,
s=3: Q_L=32k^2+59k+27.                        (1.5)
```

### Proof

For each candidate (1.5), Euclidean division by `B` has the particularly
simple form

```text
Q_L=L B+r_s,
r_0=7k+1, r_1=7k+2, r_2=7k+4, r_3=7k+6.       (1.6)
```

Thus there are exactly `L` complete relation blocks and one partial block.
On block `c`, the last two terms in (1.1) are the constant
`3c+(c mod 2)`.  Since

```text
sum_(c=0)^(L-1)(3c+(c mod 2))
 =3L(L-1)/2+floor(L/2),                         (1.7)
```

direct summation gives

```text
R_L(Q)=QB+Q(Q-1)
 -B(3L(L-1)/2+floor(L/2))
 -r_s(3L+(L mod 2)).                            (1.8)
```

Substitute the four pairs `(Q,r_s)` from (1.5)--(1.6).  The deficits are
exactly (2.1), hence positive; substituting once more in (1.1) gives
`g_L<=a_L(Q_L)`.  This is precisely (1.3), and positivity of the increments
makes this crossing cutoff unique.  Formula (1.4) is the four cases (1.5).
QED.

## 2. Exact terminal deficit

Let

```text
g_L=D_L-R_L(Q_L).
```

The same block sum gives

```text
L=4k:   g_L=11k^2+2k,
L=4k+1: g_L=59k^2+48k+9,
L=4k+2: g_L=43k^2+54k+17,
L=4k+3: g_L=27k^2+50k+23.                     (2.1)
```

These formulas also recover the terminal quotas in the selector: their
sum is `g_L`.

## 3. Surplus for a missing amplitude edge

Deleting the amplitude side `i=0` leaves

```text
D_edge=L(L+1)B^2                               (3.1)
```

columns.  Therefore the number of preterminal central rows in excess of
the missing-edge column count is exactly

```text
Sigma_L=R_L(Q_L)-D_edge
       =(L+1)B^2-g_L.                          (3.2)
```

There is also a closed form for the first cutoff at which full column rank
is dimensionally possible.

### THEOREM 3.1 -- DIMENSION CROSSING IS `L` LAYERS EARLIER

Let `P_L` be the least integer with `R_L(P_L)>=D_edge`.  Then

```text
P_L=Q_L-L.                                     (3.3)
```

### Proof

Put `L=4k+s`.  Subtracting `L` from (1.5) and dividing by `B` gives `L`
complete blocks and a final partial block of length

```text
s=0: 3k+1,   s=1: 3k+1,
s=2: 3k+2,   s=3: 3k+3.                       (3.4)
```

Use (1.8), with this new partial length and with `D_edge` in place of
`D_L`.  The overshoots `R_L(P_L)-D_edge` are

```text
s=0: 61k^2+10k+1,
s=1: 13k^2+10k+2,
s=2: 29k^2+34k+10,
s=3: (5k+4)(9k+8),                            (3.5)
```

while the deficits `D_edge-R_L(P_L-1)` are

```text
s=0: 3k^2,
s=1: 51k^2+32k+3,
s=2: 35k^2+40k+11,
s=3: (k+1)(19k+11).                           (3.6)
```

They are nonnegative and positive in every admissible case, so (3.3) is
the first dimensionally possible cutoff.  QED.

### COROLLARY 3.2 -- STRICT CUBIC ROW SURPLUS

For every `L>=1`, `Sigma_L>0`, and

```text
Sigma_L=4L^3+O(L^2).                           (3.7)
```

### Proof

Insert the four quadratic polynomials (2.1) into (3.2).  Positivity follows
in each residue class, and expansion of `(L+1)(2L+1)^2` gives (3.7).  QED.

Thus `MISSING-EDGE RECTANGLE SATURATION` is not dimensionally critical at
the full terminal cutoff.  There are cubically many surplus rows, whereas
the terminal full-source deficit is only quadratic.

## 4. Remaining issue

Row surplus does not imply rank.  The infinite family is independent by
note 170, but one still has to show that the coupled angular-deficit lower
set uses the surplus before order `Q_L`.  The precise remaining statement
is therefore a finite regularity bound:

```text
regularity of the missing-edge Appell module <= Q_L-1.               (4.1)
```

Formula (1.4) turns this from an algorithmically defined cutoff into an
explicit quadratic target.  Any proposed Groebner, Birkhoff, or
Castelnuovo--Mumford argument can now be checked against the exact bound
rather than against numerical terminal data.

The certificates of note 169 reach full rank at `P_L` or `P_L+1` for
`L<=5`.  This is a useful stronger pattern, but it remains computational
evidence; Theorem 3.1 itself is only the dimension crossing.
