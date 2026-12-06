# The canonical wedge covers every actual high-tail row

The Pascal-chain relation of Notes 1232--1234 is not merely an associated
graded relation.  Its triangular wedge is exactly the complete set of
possibly nonzero high-tail rows in the actual slope-Popov quotient.  This
closes the bridge left open in Note 1216.

## 1. Target-window coordinates

Recall

\[
 B=s^2+3s+1,
 \qquad K=s(s+1),
 \qquad T=4s+2,                                     \tag{1}
\]

and

\[
 \alpha_0=-(s-2)(s+1),
 \qquad \alpha=\alpha_0+r.                          \tag{2}
\]

A high-tail coefficient has degree `d=T+t`.  The finite target condition
`0<=d-alpha<B` becomes

\[
 T+t-(\alpha_0+r)=B-1-r+t\le B-1,                  \tag{3}
\]

or simply

\[
                         t\le r.                    \tag{4}
\]

Thus, for `r<0`, there is no high-tail quotient row at all.  For `r>=0`,
the high-tail rows are exactly

\[
                         0\le t\le r,               \tag{5}
\]

the triangular wedge used in Note 1215.

## 2. The far end vanishes automatically

For a current column of type `b`, its Hermite level is

\[
                         n=2s+2+r-b,
\]

so its lowest polynomial degree is

\[
 2n+b=4s+4+2r-b\ge2s+7+2r,                         \tag{6}
\]

because `b<=2s-3`.

For an old source at distance `j`, Note 1234 proves that only types

\[
                         a\le2s-2j-3                \tag{7}
\]

can occur.  Its level is `n=2s+2+r-j-a`, and therefore

\[
 2n+a=4s+4+2r-2j-a\ge2s+7+2r.                     \tag{8}
\]

The top of the target high window is `T+r=4s+2+r`.  If

\[
                         r\ge2s-4,                  \tag{9}
\]

then

\[
 2s+7+2r>4s+2+r.                                   \tag{10}
\]

Hence every current term and every supported old term lies strictly above
the target window.  All high-tail entries vanish automatically for
`r>=2s-4`.

## 3. Exhaustion of the quotient rows

Combining Sections 1--2, the only possibly nonzero quotient rows are

\[
 0\le r\le2s-5,
 \qquad0\le t\le r.                                \tag{11}
\]

These are contained in the canonical wedge of Note 1217, which also
included the harmless zero boundary `r=2s-4` to obtain a square minor.
Notes 1232--1234 prove that the constructed relation vanishes on every row
of that wedge.

Below degree `T`, Note 1209 gives

\[
                         V_0=z^2\mathbb Q[z]_{\le4s-1},              \tag{12}
\]

so all degrees `2,...,4s+1` vanish in the rational quotient.  There are no
additional lower quotient coordinates to check.

Therefore the canonical-wedge relation vanishes on every row of the
actual slope-Popov compressed interior module.

## 4. Consequences

The full comparison now has no missing step:

1. Note 1232 proves the canonical old-source minor invertible at every
   order;
2. Note 1233 proves the omitted wedge rows;
3. Note 1234 proves source support, block rank, and the
   Leibniz--Hasse diagonal;
4. equations (3)--(12) show that the wedge exhausts the actual quotient
   rows.

Thus the terminal relation, its zero preterminal coefficient blocks, its
support, ranks, and Leibniz--Hasse diagonal hold in the complete
slope-Popov quotient, not only in its high-tail associated graded.  The
separate assertion that all packets through source `K-1` are independent
is a minimality statement and is not supplied by this window-exhaustion
argument; it remains the next step toward the full prefix/Smith theorem of
Note 1213.

The exact finite comparison of every coordinate block with the actual
compressed quotient is reproduced by

```text
python tools/check-wedge-to-popov-coordinate-bridge.py 3 4 5 --prime 1009
```

The linear identities and support inequalities (3), (6), (8), and (10)
are independently checked in
`lean_checks/PrimitiveWedgeWindowBridgeCheck.lean`.
