# The determinant-two lifts form a positive band, but not disjoint blocks

Status: the simultaneous first lifts from Note 1099 can be triangularized
globally in the deficit variable: their symbol is a totally nonnegative
bidiagonal path matrix, and its consecutive principal determinant is
`2^m`.  This does **not** give a disjoint `2 x 2` decomposition of the full
honest-source determinant.  The diagonal `2` pivot of a lifted column is
the leading pivot of another honest `A` column.  The first overlap is an
explicit nonzero `3 x 3` block of determinant `-1/2`.  Thus the local
collision is resolved, but the proposed universal factor `2^m V_mu`
does not follow: the full elimination is a source-boundary cascade.

## 1. The whole first-lift family is a positive band

Put

\[
 z={w\over1+tw},\qquad
 A_d=z^d,
 \qquad
 t^{-1}B_d=z^{d-2}{e^{tw^2}-1\over t}.
\]

The exact column difference is

\[
 t^{-1}B_d-A_d=z^{d-2}h(t,w),
 \qquad
 h={e^{tw^2}-1\over t}-z^2,
\]

and

\[
 h=t\left(2w^3+{1\over2}w^4\right)+O(t^2).
\]

Consequently, with columns ordered by `d` and first-lift rows ordered by
the resulting deficit `r`, the associated-graded matrix is

\[
 H_{r,d}=2\,\mathbf 1_{r=d+1}
       +{1\over2}\,\mathbf 1_{r=d+2}.                 \tag{1}
\]

After shifting the row index, this is

\[
 H=2I+{1\over2}S,                                  \tag{2}
\]

where `S` is the one-step shift.  It is the path matrix of a directed
ladder with edge weights `2` and `1/2`.  The LGV lemma, or direct
bidiagonal elimination, shows that every minor of `H` is nonnegative.
Every nonzero minor has a unique noncrossing matching, so it is a positive
monomial in `2` and `1/2`.  In particular, for `m` consecutive columns
and their first `m` pivot rows,

\[
 \det H_m=2^m.                                      \tag{3}
\]

Thus there is no further cancellation **inside the isolated first-lift
family**.  This is stronger than checking the individual determinant-two
blocks one at a time.

## 2. The first pivot is already occupied in the honest source

The obstruction to disjoint blocks comes from the source-position label.
Let the two colliding columns be

\[
 (u,A_d),\qquad (u-1,B_d).
\]

After their common leading term is removed, the coefficient `2` in (1)
lies at the row

\[
 (q,r)=(u+1,d+1).                                  \tag{4}
\]

But the honest source also contains `(u+1,A_(d+1))`, whose leading entry
is in exactly the same row.  Hence the determinant-two lift is not a new
disjoint pivot once all source columns are present.

This is already visible in an exact Newton-coordinate minor.  Use the
three columns

\[
 (u,A_d),\quad (u-1,B_d),\quad (u+1,A_{d+1})
\]

and the three rows

\[
 (u,d),\quad (u+1,d+1),\quad (u+1,d+2).
\]

Since `t=log(1+T)=T+O(T^2)`, their coefficient matrix is exactly

\[
 M_d=
 \begin{pmatrix}
  1&1&0\\
  -d&-(d-2)&1\\
  0&1/2&0
 \end{pmatrix}.                                    \tag{5}
\]

Indeed, the `1/2` is the `ell=2,beta=0` term of
`exp(tw^2)-1`; the other two columns cannot reach the third row at radial
order `u+1`.  Therefore

\[
 \boxed{\det M_d=-{1\over2}}.                       \tag{6}
\]

Equivalently: subtract the first column from the second, then use the
third column to remove the new coefficient `2`.  The next pivot is
`1/2`, not another independent factor `2`.  This occurs already for
`d=2`, hence on the first page for which `A_3` and the indicated source
positions are present.

Equation (6) is not a vanishing obstruction.  It is the first obstruction
to the claimed **block decomposition** and to reading the full leading
factor as a product of local determinant-two exchanges.

## 3. Why the overlap continues to all levels

The phenomenon is structural rather than accidental.  Express `w` in
the `z` coordinate:

\[
 w={z\over1-tz}.
\]

Then

\[
 t^{-1}B_d
 =z^{d-2}\Phi(t,z),
 \qquad
 \Phi(t,z)=
 {\exp\!\left({tz^2\over(1-tz)^2}\right)-1\over t}. \tag{7}
\]

For every `q>=0`, the coefficient `P_q(z)=[t^q]Phi(t,z)` is a finite
polynomial, and

\[
 P_0=z^2,
 \qquad
 P_1=2z^3+{1\over2}z^4.                           \tag{8}
\]

Thus, in the formal untruncated source,

\[
 t^{-1}B_d
 =A_d+t\left(2A_{d+1}+{1\over2}A_{d+2}\right)
   +\sum_{q\ge2}t^q z^{d-2}P_q(z).                \tag{9}
\]

Every successive lift is again a combination of later `A` columns at
later source positions.  Gaussian elimination therefore runs through a
two-dimensional staircase in `(source position, deficit)` until it meets
the finite source boundary.  Only the spill past that boundary can
contribute a genuinely new quotient pivot.

This also explains why the isolated band (1) is well behaved while the
full bordered determinant is not a product of its `2 x 2` pieces.

## 4. Consequence for the 1098 target

The exact conclusion is now:

1. the equal-weight `A_d/B_d` competition has no persistent local
   cancellation;
2. all first lifts across `d` form a totally nonnegative band, so the
   deficit direction alone is completely controlled;
3. the full honest-source matching sum cannot be partitioned into
   disjoint adjacent determinant-two blocks;
4. the first higher overlap is (5), with nonzero determinant `-1/2`;
5. a proof of `AWT(s)` must triangularize the **boundary-truncated
   all-order expansion** (7), including its source-position shifts, and
   not merely the first band (1).

Accordingly, `2^m V_mu` is a correct factor for an isolated consecutive
first-lift band, but it is not yet the leading factor of the full bordered
minor.  The next exact object is the boundary coefficient matrix of the
polynomials `P_q`; its nonvanishing (or total positivity after the Newton
change) is the remaining global question.

## 5. Verification

Run

```text
python tools/check-first-lift-band-and-overlap.py --size 8 --maximum-d 20
```

The checker verifies the common symbol, total nonnegativity of all minors
of the finite band through the requested size, and the exact determinant
`-1/2` of (5).
