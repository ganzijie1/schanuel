# T4 deletion-contraction and Pascal-tail Monge audit

## 0. Outcome

Deletion coupling does not need compatible minimizing minors.  At the column
lattice level it is a canonical short exact sequence, and the moving gain is
exactly the length of its cyclic kernel.

General valuated-matroid exchange, tropical Plucker relations, and even strict
real total positivity do not bound that kernel: an explicit family has
arbitrarily large mixed defect.  The additional structure required from the
confluent Hasse matrix is its consecutive-node Pascal-tail identity.  The open
half-rank estimate is compressed to a kernel-index bound for that explicit
tail extension.

## 1. Canonical deletion-contraction exact sequence

Let

```text
L_B(n)=column lattice of H_B(n) in Z_p^n,              (1.1)
rho_n:Z_p^(n+1) -> Z_p^n                               (1.2)
```

where `rho_n` deletes the last degree coordinate.  Truncating every Hasse
column gives

```text
rho_n(L_B(n+1))=L_B(n).                                (1.3)
```

Define the one-dimensional kernel lattice

```text
J_B(n)=L_B(n+1) intersect Z_p e_n.                     (1.4)
```

The index identity for the exact row

```text
0 -> J_B(n) -> L_B(n+1) -> L_B(n) -> 0                (1.5)
```

gives

```text
J_B(n)=p^(alpha_B(n)) Z_p e_n.                        (1.6)
```

After adjoining endpoint `B`, the inclusions of the two rows in (1.5) and the
snake lemma give

```text
0 -> J_(B+1)(n)/J_B(n)
  -> L_(B+1)(n+1)/L_B(n+1)
  -> L_(B+1)(n)/L_B(n) -> 0.                          (1.7)
```

Consequently

```text
length(J_(B+1)(T)/J_B(T))
 =alpha_B(T)-alpha_(B+1)(T)
 =delta_B(T+1)-delta_B(T)=g_B(T).                     (1.8)
```

This proves the deletion-coupled statement categorically.  Minors realizing
the four determinantal ideals need not be compatible because (1.7) compares
the lattices themselves.

## 2. General valuated matroids are insufficient

Fix `p=2` and any `K>=2`.  Consider the strictly totally positive rank-two
integer matrix with columns `(1,s_j)^t`, where

```text
(s_1,s_2,s_3,s_4)=(1,1+2^K,2+2^K,3+2^K).             (2.1)
```

Take the first two columns as the old matrix and append the last two.  Every
entry is positive and every ordered `2 by 2` minor is a positive slope
difference.  At rank one, both determinantal valuations are zero.  At rank
two,

```text
D_old(2)=K,  D_new(2)=0.                              (2.2)
```

Thus the mixed defect is `K`, with no uniform logarithmic bound.

This is a representable valuated matroid, so its Plucker valuations satisfy
the tropical four-point relation.  Explicitly,

```text
v_2(P_12 P_34)=K,
v_2(P_13 P_24)=1,
v_2(P_14 P_23)=1,                                    (2.3)
```

and the minimum is attained twice.  Hence none of the following is sufficient:

```text
- ordinary or valuated basis exchange;
- Cauchy-Binet deletion/contraction alone;
- tropical Plucker four-point relations;
- strict real total positivity.
```

The Hasse proof must use more than its underlying representable valuated
matroid.

## 3. Hasse-specific consecutive-node identity

Let `v_(a,i)^(n)` be the Hasse column at node `a`, derivative order `i`,
truncated to degrees `0,...,n-1`:

```text
(v_(a,i)^(n))_m=binom(m,i) a^(m-i).                   (3.1)
```

Hasse Taylor translation gives the exact Pascal identity

```text
v_(a+1,i)^(n)
 =sum_(j=i)^(n-1) binom(j,i) v_(a,j)^(n).             (3.2)
```

Only the jets `j<q` at node `a=B-1` already belong to `L_B(n)`.  Therefore,
modulo the old lattice, adjoining the new endpoint is exactly adjoining the
`q` tail columns

```text
w_i^(n)=sum_(j=q)^(n-1) binom(j,i) v_(B-1,j)^(n),
0<=i<q,                                               (3.3)

L_(B+1)(n)=L_B(n)+sum_(0<=i<q) Z_p w_i^(n).           (3.4)
```

These tails are compatible with deletion:

```text
rho_n(w_i^(n+1))=w_i^n.                               (3.5)
```

Equations (3.2)-(3.5) are absent from the counterfamily in Section 2.  They
encode an osculating flag of the rational normal curve, a fixed Pascal
translation operator, and the derivative-order truncation at `q`.

## 4. Exact remaining lemma

Put

```text
r=floor(T/B),  u=floor(T/(B+1)),
ell=ceil(log_p T).                                    (4.1)
```

By (1.8) and (3.4), the desired theorem is exactly the following.

### Half-rank Pascal-tail kernel-index lemma

If `q>=2 ceil(T/B)`, then

```text
length_Zp(
 ((L_B(T+1)+sum_i Z_p w_i^(T+1)) intersect Z_p e_T)
 /(L_B(T+1) intersect Z_p e_T))
 <= v_p(r!/u!)+ell.                                   (4.2)
```

This is stronger information than tropical Plucker: it bounds the change of
the last-coordinate kernel under the particular Pascal-tail extension, not
the exchange distance between arbitrary minimum bases.

A prospective proof has two explicit tasks:

1. reduce the high jets `v_(B-1,j)`, `j>=q`, through the preceding consecutive
   node flags using confluent divided differences; the completed blocks
   `u<j<=r` must contribute exactly the Newton cost `v_p(r!/u!)`;
2. show that the one incomplete tail contributes at most one integer of size
   `T`, hence at most `ceil(log_p T)`.

The balanced Pade determinant does not establish either task, because it need
not generate `J_B(T)`.  The correct object is the saturation of the kernel in
(4.2).

## 5. Status

Proved:

```text
- canonical deletion-contraction sequence (1.7);
- cyclic identification of the moving gain (1.8);
- general valuated matroids, tropical Plucker, and total positivity are
  insufficient;
- exact Pascal-tail presentation (3.2)-(3.5).
```

Open:

```text
- the half-rank Pascal-tail kernel-index lemma (4.2);
- the mixed Monge logarithmic bound;
- Schanuel's conjecture.
```

The checker verifies the algebraic identities and finite exact examples.  No
finite scan is used as a proof of (4.2).

## 6. Reproduction

Run:

```powershell
python computations/check_t4_deletion_contraction_pascal_tail_monge.py
```

