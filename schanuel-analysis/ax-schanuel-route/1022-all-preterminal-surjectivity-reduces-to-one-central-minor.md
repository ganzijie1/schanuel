# All preterminal surjectivity reduces to one central minor

Status: exact reduction.  Ferrers generation at every cutoff `T<=Q_L` is
equivalent to one rank statement at the last preterminal cutoff `Q_L`.
That statement is an explicit central-row minor of the original centered
Stirling--Hermite matrix.  The reduction is proved; nonvanishing of the
minor for arbitrary `L` remains open.

## 1. The exact ledger

Put

```text
B=2L+1,
R_L(T)=sum_(0<=q<T)(B+2q)=BT+T(T-1).              (1.1)
```

This is the number of formal Hermite rows through cutoff `T`.  Let `N_L(T)`
be the independent contracted-survivor count of Note 1021.  At radial order
`q`, set

```text
r=floor(q/B),
delta_r=3r+(r mod 2),
c_r=delta_r/2=floor((3r+1)/2).                    (1.2)
```

The survivor heights with endpoint order exactly `q` are

```text
H=0,1,...,c_r-1                                  (one chart), (1.3)
```

and their reflections.  Hence

```text
N_L(T+1)-N_L(T)=delta_floor(T/B),                 (1.4)
G_L(T):=R_L(T)-N_L(T)
        =sum_(q<T)(B+2q-delta_floor(q/B)).        (1.5)
```

Thus the Ferrers count and the old central-interval count agree by a direct
endpoint enumeration, without using the circular rank assertion of Note 94.

## 2. Boundary pivots leave precisely the central interval

At order `q`, the lower endpoint of height `H` is

```text
n=-L-q+H,                                         (2.1)
```

and the reflected upper endpoint is `L+q-H`.  Formula (1.3) therefore says
that the Ferrers pivots occupy exactly the outer `c_r` formal rows on each
side.  The unpivoted labels are precisely

```text
-L-q+c_r <= n <= L+q-c_r.                         (2.2)
```

There are `B+2q-delta_r` of them.  Descending endpoint elimination by the
relations of Note 1021 expresses all boundary rows in terms of (2.2) and
lower radial orders.  Consequently

```text
rank J_L(T) <= G_L(T),                             (2.3)
```

with equality if and only if the central representatives (2.2), after this
unitriangular elimination, are independent as functionals on the source.

Equivalently, choose any `G_L(T)` source columns and form the corresponding
central-row matrix after the explicit Ferrers elimination.  Ferrers
surjectivity is equivalent to one such square minor being nonzero.

## 3. One cutoff controls every smaller cutoff

### Theorem 3.1 -- last-cutoff reduction

The following are equivalent:

1. `coker(delta_F)->Rel_T` is onto for every `T<=Q_L`;
2. it is onto for `T=Q_L`;
3. `rank J_L(Q_L)=G_L(Q_L)`;
4. the last-preterminal central-row matrix has rank `G_L(Q_L)`.

### Proof

The equivalence of (2)--(4) follows from Notes 1020--1021 and (2.3).  Only
`(2)=>(1)` needs explanation.  Embed a relation supported below `T<Q_L`
into the row space at cutoff `Q_L`.  By (2), write it as a linear combination
of all survivor columns through `Q_L`.  Consider the largest endpoint order
`R>=T` occurring with nonzero coefficient.  The distinct-pivot theorem of
Note 1021 gives a row `(R,n)` belonging to exactly one such survivor among
columns with endpoint `R`, while the embedded relation is zero there.
Its coefficient must vanish, a contradiction.  Descending in `R` removes
every survivor with endpoint at least `T`.  The remaining combination uses
exactly the cutoff-`T` Ferrers source, proving (1).  QED.

## 4. The precise remaining determinant

Write the original centered source columns as

```text
(i,j,a,b),  0<=i,j<=L,  0<=a,b<B.                (4.1)
```

The row `(q,n)` has the explicit Stirling entry

```text
sum_(p>=a,s>=b, p+s<=q)
 binom(i+j,q-p-s)
 a! S(p,a)/p! * b! S(s,b)/s!,
subject to n=i-j+p-s.                             (4.2)
```

Take the labels (2.2) for all `q<Q_L`, perform the rational unitriangular
boundary elimination supplied by the monic Ferrers pivots, and call the
resulting matrix `C_L`.  The remaining universal assertion is exactly

```text
rank C_L=G_L(Q_L).                                (4.3)
```

This is narrower than the former global filtered-chain claim: the overlap
block, Weyl commutator, amplitude lift, Ferrers syzygies, and hidden-kernel
possibility have all been removed.  What remains is a concrete Birkhoff--
Hermite central minor.  The actual calculations through `L=5` prove (4.3)
in those degrees, but they are not an all-degree proof.

## 5. Verification

Run

```text
python tools/check-last-preterminal-reduction.py
```

It verifies (1.3)--(1.5), the exact boundary-label complement (2.2), and
the nesting/count reduction for `1<=L<=500`.  It also records the exact
`L<=5` dimension ledger already certified from the actual matrices in
Note 1020.
