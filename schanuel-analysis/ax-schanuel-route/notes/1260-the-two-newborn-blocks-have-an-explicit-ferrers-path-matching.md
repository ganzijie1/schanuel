# The two newborn blocks have an explicit Ferrers path matching

Notes 1257--1259 reduce the persistent terminal blocks to collision
transport.  The only new blocks on page `s` occur at

\[
                         u_k=s^2+3+k,
 \qquad                  k=0,1.                    \tag{1}
\]

Their source and target labels can be written without row reduction.

## 1. Collision-split source labels

The two columns in the arm pair at `u` have the same first low label

\[
                         H(u)=2u-2s-4.              \tag{2}
\]

The monic collision cancellation of Notes 1197--1199 removes that first
coordinate and has its next nonzero coordinate at `H(u)+2`.  Thus the
effective ordered source labels are

\[
                         H(u),\quad H(u)+2.          \tag{3}
\]

This is also what the exact terminal sections give on every audited page:
after cancelling the proportional leading `v=1` vectors, the residual
minimum label rises by exactly two for every `2 x 2` component.

For (1), put

\[
 H_k=2s^2-2s+2+2k.                                  \tag{4}
\]

The two effective source labels are `H_k,H_k+2`.

## 2. Matched target labels

The matching of Note 1257 sends the next arm at `u` to

\[
 (Q,d)=(B-2,s^2+4s-u)
\]

and its deepest lower partner at `u-1` to

\[
 (Q,d)=(B-1,s^2+4s-u+1).
\]

Using the row label `H_r=2Q-2s-d`, their labels are

\[
 R_0(u)=s^2+u-2,
 \qquad
 R_1(u)=s^2+u-1.                                    \tag{5}
\]

For the newborn blocks,

\[
 R_0(u_k)-H_k=2s-1-k,
 \qquad
 R_1(u_k)-(H_k+2)=2s-2-k.                           \tag{6}
\]

Hence, for every `s>=3` and `k=0,1`,

\[
 H_k < H_k+2 \le R_0(u_k)<R_1(u_k).                \tag{7}
\]

These are exactly the two-source/two-target Hall inequalities one would
need after passing to a complementary high-tail minor.  The identity
matching gives two ordered boundary paths at the level of labels.

They do **not** yet allow a direct invocation of Note 1243.  The terminal
rows here have `2<=d<=4s-1`, whereas the explicit interior pivot rows of
Note 1236 have `4s+2<=d<6s` and survive the rational quotient unchanged.
Our terminal rows lie inside the rational base which the slope-Popov
projection removes.  Thus the low terminal intersection is dual to, rather
than literally contained in, the high-tail composed network.

## 3. Remaining comparison

Equation (7) proves the label part of newborn nonvanishing.  Two comparison
steps remain:

1. the monic collision basis `(H_k,H_k+2)` obtained from Notes 1197--1199
   must be identified with the corresponding filtered missing-chart basis;
2. a complementary-minor (Jacobi/Schur) identity must transfer the low-row
   terminal intersection minor to the high-tail quotient minor on which
   Notes 1242--1243 apply.

Both constructions use the same exact `v=1` Hankel tensor of Note 1208,
and Note 1206 identifies their quotient classes.  Nevertheless the second
step is essential: applying high-tail positivity directly to the low rows
would be circular.

Once this dual comparison is written, Note 1106 proves both newborn blocks,
Note 1259 transports them across all persistent distances, and the base
terminal injection follows.

## 4. Verification

```text
python tools/check-newborn-terminal-labels.py --max-s 20
python tools/check-base-terminal-schur-exact.py 1 2 3 4 5
```

The first command verifies the closed labels and inequalities.  The second
checks that the actual exact terminal sections split at `H,H+2` and that
their determinants obey the predicted suspension recurrence.
