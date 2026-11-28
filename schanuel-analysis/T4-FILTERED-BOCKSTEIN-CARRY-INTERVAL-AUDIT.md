# T4 filtered Bockstein carry and interval audit

## 0. Outcome

This audit returns the numerical carry of the moving-cyclic recurrence to the
actual nested relation-lattice square.  It proves an exact signed interval
formula for the carry and rules out the tempting identification of that carry
with the rank of one Bockstein connecting map.

The logarithmic half-rank estimate is not proved.  The remaining gap is
compressed to a compatible-minor, or equivalently determinantal-ideal Monge,
lemma for the actual confluent Hasse matrix.

## 1. The canonical complex of the relation-lattice square

Put

```text
A=R_B(T),       B'=R_(B+1)(T),
C=R_B(T-1),     D=R_(B+1)(T-1).
```

The inclusions from the log-Toeplitz realization give

```text
A subset B',  A subset C,  B' subset D,  C subset D.  (1.1)
```

The square therefore has the canonical two-term complex

```text
C/A  --->  D/B'.                                      (1.2)
```

Its homology is not conjectural:

```text
ker(1.2)=(C intersect B')/A,
coker(1.2)=D/(B'+C),                                  (1.3)
```

and there is a canonical exact sequence

```text
0 -> (C intersect B')/A -> C/A -> D/B'
  -> D/(B'+C) -> 0.                                   (1.4)
```

The two chain groups are the vertical cyclic quotients of lengths
`epsilon_B(T)` and `epsilon_(B+1)(T)`.  Equations (1.2)-(1.4) are the genuine
Bockstein owner supplied by the nested square.

## 2. The moving cyclic groups are not its homology

Let

```text
k=g_(B-1)(T-1),  a=epsilon_B(T),
b=epsilon_(B+1)(T),  c=g_B(T).                        (2.1)
```

The length recurrence is

```text
c-k=b-a.                                              (2.2)
```

Length equality alone does not identify the moving cyclic groups of lengths
`k,c` with the kernel and cokernel in (1.4).  The exact half-rank example

```text
(q,B,T,p)=(9,6,22,2)                                  (2.3)
```

has, by integer Smith normal form,

```text
(k,a,b,c)=(2,1,0,1).                                  (2.4)
```

Here (1.2) is a map from a cyclic group of length one to zero.  Its kernel has
length one and its cokernel length zero.  They cannot be the proposed moving
groups of lengths two and one.  Thus the actual vertical square is necessary
but not sufficient; the factorial/Newton comparison must be included before
one can obtain the moving cyclic complex.

## 3. Explicit carry and its signed interval normal form

For `s>=0`, define

```text
tau_s=min(s,k)+min(s,b)-min(s,c)-min(s,a).             (3.1)
```

Then `tau_0=0`, `tau_s=0` for all sufficiently large `s`, and (2.2) gives the
exact layer recurrence

```text
1_(s<=c)
 =1_(s<=k)+1_(s<=b)-1_(s<=a)
   +tau_(s-1)-tau_s.                                  (3.2)
```

After adjoining the Legendre layers `F_s`, equation (3.2) is exactly

```text
h_s(B,T)-h_s(B-1,T-1)
 =kappa_(B,T;s)+tau_(s-1)-tau_s.                      (3.3)
```

There is a complete interval description.  Put

```text
N=k+b=c+a,
x=min(k,b),  y=min(c,a),
Phi_x(s)=min(s,x)+min(s,N-x).                         (3.4)
```

Then

```text
tau_s=Phi_x(s)-Phi_y(s).                              (3.5)
```

Moreover, for `0<=j<N/2`,

```text
Phi_(j+1)(s)-Phi_j(s)=1_(j<s<N-j).                    (3.6)
```

Consequently `tau` is a signed sum of nested interval indicators:

```text
x<y: tau_s=-sum_(x<=j<y) 1_(j<s<N-j),
x>y: tau_s=+sum_(y<=j<x) 1_(j<s<N-j).                (3.7)
```

This is the exact interval-reordering interpretation.  It also shows why one
connecting-rank interpretation is impossible: `tau` can be negative.  In
(2.3), `tau_1=-1`.  In the finite half-rank window `q<=12,B<=10`, the exact
record `-2` occurs at

```text
(q,B,T,p,s;k,a,b,c)=(11,9,45,3,2;4,2,0,2).           (3.8)
```

Thus even the absolute carry need not be binary.  At best it is the
difference of two filtered connecting-image profiles after the Newton part
has been added.

## 4. Determinantal-ideal formulation of the remaining theorem

Let `H_B(n)` be the degree `<n` confluent Hasse evaluation matrix on the first
`B` nodes, and let

```text
D_B(n)=v_p(gcd of all n by n minors of H_B(n)).        (4.1)
```

Then

```text
alpha_B(T)=D_B(T+1)-D_B(T),                           (4.2)
g_B(T)=D_B(T+1)-D_B(T)
       -D_(B+1)(T+1)+D_(B+1)(T).                     (4.3)
```

The desired half-rank estimate is exactly the mixed Monge-defect bound

```text
D_B(T+1)+D_(B+1)(T)
-D_B(T)-D_(B+1)(T+1)
 <= v_p(r!/u!)+ceil(log_p T),                         (4.4)

r=floor(T/B),  u=floor(T/(B+1)),
q>=2 ceil(T/B).                                       (4.5)
```

This is now the sharp checkable lemma.  A proof must choose compatible minors,
not four unrelated minimizers.

### Compatible p-ordering minor lemma

For every tuple in (4.5), construct one common saturated minor anchor and its
four adjacent extensions realizing the four determinantal ideals in (4.4),
such that the quotient of the two cross-products is the product of:

1. the Newton pivots `u+1,...,r`, whose valuation is `v_p(r!/u!)`; and
2. one boundary pivot whose valuation is at most `ceil(log_p T)`.

The Newton factors are exactly the ordinary `p`-ordering inventory.  The
single boundary pivot is where the signed intervals (3.7) must be assembled
into an actual filtered extension.  This same-anchor assertion would prove
(4.4), hence the half-rank gain bound.  Rational balanced Padé anchors and
the vertical exact sequence (1.4) do not yet prove its integral compatibility.

## 5. What has and has not been proved

Proved here:

```text
- the canonical kernel/cokernel sequence of the actual nested square;
- the exact carry identity (3.1)-(3.3);
- the signed interval normal form (3.4)-(3.7);
- an exact Smith counterexample to the single connecting-rank model;
- equivalence of the desired estimate with (4.4).
```

Open:

```text
- the compatible p-ordering minor lemma;
- the half-rank logarithmic gain estimate in general;
- Schanuel's conjecture.
```

The bounded computations in the checker certify identities and the stated
counterexample.  They are not used as a proof of (4.4).

## 6. Reproduction

Run:

```powershell
python computations/check_t4_filtered_bockstein_carry_interval.py
```

