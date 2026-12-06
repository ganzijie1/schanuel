# Later coupled pages split into a central shell and two endpoint bands

Status: an exact linear-algebra reduction valid in every degree, explicit
primitive two-column circuits in the new shell, and a finite combinatorial
audit for `L=2,3,4,5`.  Prefix surjectivity was already certified for
`L<=4`; a new full-rank computation modulo `1000003` certifies it also for
`L=5`.  This note still does not claim a new all-`L` right inverse.

## 1. The new shell has an explicit splitting

Retain the notation of Note 1038.  For a column

```text
c=(i,j,u,v),  q0(c)=min(i,j)+u+v,
n0(c)=i-j+u-v,  r(c)=min(i,j).
```

On page `q`, the diagonal block is

```text
A_(q,q)e_c = q! 2^r(c) e_n0(c).                 (1.1)
```

Let `D_q` be the span of the row labels occurring among the `n0(c)` for
`c in C_q`, and choose one representative column for each such label.
Equation (1.1) gives a diagonal right inverse

```text
e_n |-> (q! 2^r(c_n))^(-1) e_c_n               (1.2)
```

on `D_q`.  Thus, after quotienting the page target by `D_q`, the only
remaining map is

```text
bar d_q : B_(q-1) -> E_q := R_q/D_q.            (1.3)
```

This proves the following reduction without any rank experiment:

**Endpoint reduction.**  The coupled page `d_q` is onto if and only if
the old-boundary map (1.3) is onto.  Once a right inverse of (1.3) is
known, adjoining (1.2) gives a right inverse of the whole page.

This is the useful later-page recursion: new columns solve the central
labels exactly, and the old boundary is responsible only for the labels
missing from the new shell.  It does not yet construct the latter right
inverse.

## 2. Every leading collision gives a primitive two-column circuit

If two distinct new columns `c,c' in C_q` have the same leading label,
put `r=r(c)`, `r'=r(c')`.  After division by the common power of two,

```text
2^(r'-min(r,r')) e_c - 2^(r-min(r,r')) e_c'    (2.1)
```

(with the second sign negative) is killed by (1.1).  Both columns vanish
on all earlier row degrees, so (2.1) belongs to `B_q`.  Choosing one
representative in each label fibre and joining it to every other column
gives

```text
dim K_q = c_q-a_q,                              (2.2)
```

independent two-column circuits, where `a_q=dim D_q`.  These circuits
span the kernel internal to the new shell.  Their support two is minimal:
no standard column is zero in (1.1), so no nonzero one-column circuit
exists.

This is a genuine sparse part of the boundary basis.  It does not span
the whole coupled boundary after the first few pages; the remaining state
contains cross-shell corrections.

## 3. A uniform clean range after the first defect

The checker finds the following exact combinatorial pattern for every
`L=2,3,4,5` and every

```text
2L+2 <= q <= 4L-1.                              (3.1)
```

The target labels and new-shell labels are respectively the intervals

```text
R_q labels:       [-(q+L-2), q+L-2],
D_q labels:       [-(5L-q), 5L-q].              (3.2)
```

Consequently `E_q` consists of two endpoint bands and

```text
dim E_q = 4(q-2L-1).                            (3.3)
```

Thus the first defective page has endpoint dimension four, and every
subsequent page in the clean range adds two labels on each side.  Formula
(3.3) explains the observed sequence

```text
4,8,12,16,...                                   (3.4)
```

without computing a kernel or choosing an RREF chart.  At the final
lexicographic truncation the new-shell label set can become asymmetric;
the checker then uses the actual set difference rather than (3.3).

The interval assertion (3.2) is at present a finite audit for the four
listed values of `L`, not an all-`L` theorem.  Proving it uniformly should
be straightforward staircase combinatorics, but it would not by itself
prove surjectivity of (1.3).

## 4. Page, kernel, and sparse-circuit ledgers

Write

```text
S_q=sum_(s<=q)(c_s-r_s),  S_(-1)=0.             (4.1)
```

If the prefix map is onto, then the actual page rank is `r_q`, the actual
boundary dimension is `S_q`, and its growth is

```text
dim B_q-dim B_(q-1)=c_q-r_q.                    (4.2)
```

Independently of this assumption, the checker constructs the
`c_q-a_q` circuits (2.1).  Under prefix surjectivity, the dimension left
after removing this pure-new circuit space is

```text
S_q-(c_q-a_q).                                  (4.3)
```

For `L=2,3,4`, all pages were already certified onto in Note 1038.  For
`L=5`, the `4240`-square integer matrix has rank `4240` modulo `1000003`.
A nonzero determinant modulo one prime proves that its integer determinant
is nonzero; the prefix lemma therefore certifies every `L=5` page as well.
Thus all entries derived from (4.1)--(4.3) below are actual dimensions for
the five tested values.  (A second prime would be useful as an implementation
cross-check, but is not logically required.)

Some compact landmarks are:

```text
L   first defect q   clean endpoint ranks       max S_q   terminal q
2          6         4,8                         119          13
3          8         4,8,12,16                   538          26
4         10         4,8,12,16,20,24            1582          43
5         12         4,8,12,16,20,24,28,32      3610          63
```

The last row is now backed by the full modular-rank certificate just stated.

## 5. What this changes in the missing theorem

The desired all-degree right inverse need not attack the full row block at
once.  It is enough to construct, for every `L,q`, a controlled right
inverse

```text
E_q -> B_(q-1)                                  (5.1)
```

for two endpoint bands, then append the diagonal central inverse (1.2).
In the clean range the target size of (5.1) is exactly (3.3).  The natural
next object is therefore a pair of left/right boundary jets whose depth
grows by two per page.  The present computation does **not** show that a
fixed-width state suffices, nor does it identify a Smith recursion.

## 6. Verification

Run

```text
python tools/check-coupled-page-endpoint-recursion.py 2 3 4 5
```

The fast checker verifies the centre/endpoint set decomposition, constructs
and checks every primitive collision circuit, records `c_q,r_q,S_q`, and
asserts (3.2)--(3.3) throughout the clean ranges.  It labels the ranks as
`page_rank_if_onto` because this script itself is purely combinatorial.
The separate, heavier `L=5` rank certificate is reproduced by

```text
python tools/check-coupled-newton-shell-elimination.py 5 --primes 1000003
```

and returns modular rank `4240`.
