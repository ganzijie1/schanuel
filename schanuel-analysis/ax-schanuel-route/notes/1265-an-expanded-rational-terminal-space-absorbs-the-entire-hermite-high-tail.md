# An expanded rational terminal space absorbs the entire Hermite high tail

The rank-two correction of Notes 1261 and 1264 can be absorbed without
computing its normalized matrix.  Enlarge the rational terminal target by
exactly the two possible Hermite high-tail rows.

## 1. Expanded target

Put

\[
 \mathcal E_s^+=\mathcal E_s\oplus
 \langle(B-1,4s),(B-1,4s+1)\rangle.                \tag{1}
\]

Then

\[
                         \dim\mathcal E_s^+=8s-2.   \tag{2}
\]

The suspension formula (5) of Note 1263 shows that every constructed
level-`v=1` terminal output lies in `\mathcal E_s^+`: its predecessor
polynomials have degrees at most `4s-3`, multiplication by `w^2` stays in
`\mathcal E_s`, and the sole `w^4P/2` correction reaches at most deficits
`4s,4s+1` on `Q=B-1`.

Moreover its projection to `\mathcal E_s` is onto by Note 1263.

## 2. Rational expanded surjectivity

The rational level satisfies

\[
 \boxed{\mathcal E_s^+\subseteq\operatorname{im}V_0}.              \tag{3}
\]

Every representing output is zero outside (1) in the finite target.  The
minimal final source width is `3s+2`, with rank increments

\[
 (2s,2s,1,1,(1,2,1)^{s-2},1,2,0,1),               \tag{4}
\]

whose sum is `8s-2`.

All ordinary slope sectors are the full-rank two-sided blocks of Note
1210.  The final delayed direction lies in the single sector

\[
 \alpha_*=-s^2+s+1,
 \qquad A=\alpha_*+B-1=4s+1.                        \tag{5}
\]

At width `3s+1`, its lower chart cut is `a>=s+1`.  At width `3s+2`, the
new type is the deepest lower arm

\[
 L_s=(a,r)=(s,s),                                   \tag{6}
\]

which pairs with the already present upper arm

\[
 U_s=(s+1,s).                                       \tag{7}
\]

Their cleared polynomials are

\[
 F_{U_s}=z^{2s+1}(2+z)^s(1+z)^s,
 \quad
 F_{L_s}=z^{2s}(2+z)^s(1+z)^{s+1}.                 \tag{8}
\]

On the last zero row `d=4s` and target row `d=4s+1`, their coefficient
matrix is

\[
 \begin{pmatrix}3s&3s+1\\1&1\end{pmatrix},
 \qquad\det=-1.                                    \tag{9}
\]

Thus one can kill `d=4s` and retain a unit at `d=4s+1`, proving the last
`0,1` in (4).  No denominator-tail argument is needed: in sector (5), the
finite condition `Q<B` is exactly `d<=A=4s+1`, so there are no later rows.
Equations (5)--(9), together with Note 1210 for every earlier sector,
prove (3) at all orders.

## 3. Common-image consequence

Let `Y_1` be any first-Hermite terminal output from Note 1263.  By (1),

\[
                         Y_1\in\mathcal E_s^+.
\]

By (3), choose a rational output `Y_0=Y_1`.  Hence `Y_1` is an actual
common image.  Since the projection of these `Y_1` to `\mathcal E_s` is
surjective, their span has dimension at least

\[
                         \dim\mathcal E_s=8s-4.      \tag{10}
\]

This proves the terminal injection of Note 1196.  It bypasses the
normalized rank-two formula of Note 1264; that formula remains an
independent sparse certificate.

## 4. Verification

```text
python tools/check-expanded-v0-terminal-surjectivity-modp.py 2 3 4
python tools/check-expanded-terminal-unit-endpoint.py 2 3 4 5 10 20
```

Full expanded surjectivity was additionally checked through `s=6` using
all rational source columns.  The first checker records the sharper
minimal-width profile (4); the second checks the unit endpoint (9).

