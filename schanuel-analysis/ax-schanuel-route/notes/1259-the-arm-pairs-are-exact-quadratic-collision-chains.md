# The arm pairs are exact quadratic collision chains

The `2 x 2` feedback components of Note 1257 are forced by two elementary
identities between the rational arm symbols.  This identifies the local
operator before any row reduction.

Put `z=tw` and write the rational column symbol as

\[
 G_{u,a,r}(t,w)
 =t^u w^a\frac{z^r(2+z)^r}{(1+z)^a}.               \tag{1}
\]

## 1. Regular next-arm pair

For every regular next-arm source at `u`,

\[
 \boxed{
 G_{u-1,s,s}=(1+z)(2+z)G_{u,s+1,s-1}.}             \tag{2}
\]

Indeed the quotient of the two sides before substituting `z=tw` is

\[
 t^{-1}w^{-1}z(1+z)(2+z)=(1+z)(2+z).               \tag{3}
\]

Thus the deepest lower arm at `u-1` and the next arm at `u` are one
quadratic collision chain.  If `S` denotes the simultaneous coefficient
shift

\[
                         (Q,d)\mapsto(Q+1,d+1),
\]

their scalar transition is

\[
                         2I+3S+S^2.                 \tag{4}
\]

## 2. Upper replacement

At the exceptional source `u=s^2+2s-1`, the next arm is replaced by the
upper type `(s+1,s)`.  The exact identity becomes

\[
 \boxed{
 zG_{u-1,s,s}=(1+z)G_{u,s+1,s}.}                   \tag{5}
\]

This is the unique linear, rather than quadratic, boundary collision and
explains why that source must be replaced in Note 1256.

Both (2) and (5) remain true after multiplication by `e^(tw^2)-1`.
Therefore they hold simultaneously on the rational and first-Hermite
sides of the common-image equation.

## 3. Terminal quotient

Modulo rows `Q<B-2`, only the two radial fibres `B-2,B-1` remain.  On this
quotient `S^2=0`, so the regular collision operator is

\[
 2I+3S=
 \begin{pmatrix}2&0\\3&2\end{pmatrix},
 \qquad \det(2I+3S)=4.                              \tag{6}
\]

This supplies the local scalar behind the factor-four recurrence of Note
1258.  Higher-shift terms cannot return to an earlier distance, so once
the rational Popov section is ordered by distance, (4) is lower
unitriangular apart from the diagonal factor `2`.

Equation (6) does **not** by itself prove the first appearance of a chain:
one still needs a nonzero initial terminal coefficient.  For the two
newborn chains on each page, that coefficient is the boundary
reciprocal-factorial minor singled out in Note 1258.  For every persistent
chain, (6) transports its nonvanishing and multiplies its determinant by
four.

Thus the terminal theorem is now separated cleanly into:

1. the exact collision transport (2), proved here;
2. the one exceptional boundary transport (5);
3. the two newborn initial Hankel minors on each page.

## 4. Verification

```text
python tools/check-terminal-arm-collision-identities.py
```

The checker verifies (2), (5), the nilpotence `S^2=0` on the terminal
two-fibre quotient, and determinant (6).

