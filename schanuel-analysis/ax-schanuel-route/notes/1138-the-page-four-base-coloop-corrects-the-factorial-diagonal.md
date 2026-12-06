# The page-four base coloop corrects the factorial diagonal

## 1. Restricted computation

This note tests only the actual `s=4`, level-zero right wall.  No higher
levels and no full wall determinant are computed.  Here

\[
 B=29,\qquad R=50,
\]

so the actual finite matrix has size `1650 x 1450`.  Source columns are
ordered first by `u`, then by the intrinsic active-chart packet, and finally
by `(v,a,r)`, exactly as in Note 1137.

The calculation is performed independently modulo

\[
 p_1=1000003,\qquad p_2=1000033.                         \tag{1}
\]

Both fields give

\[
 \operatorname{rank}P=870,
 \qquad \dim\ker P=580.                                  \tag{2}
\]

## 2. The target remains a coloop

Reduce every lower row and every boundary row except the target `(29,2)` in
the natural column order.  Over both primes their rank is `1053`.  Adjoining
the target raises the rank to `1054`.  Equivalently, after quotienting by the
lower space, the wall ranks are

\[
 \operatorname{rank}S_0=184,
 \qquad
 \operatorname{rank}(S_0\text{ with target deleted})=183. \tag{3}
\]

Thus the page-four base target is again a coloop.  Direct reduction is
equivalent to first forming a lower-kernel chart and then reducing the Schur
target, but avoids constructing a `580`-column rational kernel basis.

## 3. The surviving coordinate and corrected factor

In both characteristics the reduced target has support one.  Its unique
coordinate is

\[
 \boxed{(B-1,0,0,s-1)=(28,0,0,3),}                       \tag{4}
\]

which belongs to `transition_3s`, as predicted by the `s=2,3` calculations.
However, its coefficient is

\[
 \boxed{3\pmod {p_1},\qquad 3\pmod {p_2}.}               \tag{5}
\]

The common small-integer/CRT reconstruction (among representatives of
absolute value below `min(p1,p2)/2`) is therefore unambiguously

\[
 \boxed{3,}                                               \tag{6}
\]

not `6`.  In particular the proposed exact value `6` is impossible, since
its reductions would be `6` in both characteristics.  Hence the factorial
candidate from Note 1137,

\[
 (-1)^s(s-1)!,                                           \tag{7}
\]

is false at `s=4`.  This is a useful correction rather than a failure of the
right-wall strategy: the stable structural assertions -- coloop, terminal
coordinate, and `transition_3s` packet -- all survive.

The three known natural quotient factors are now

\[
\begin{array}{c|ccc}
s&2&3&4\\ \hline
\text{factor}&1&-2&3.
\end{array}                                               \tag{8}
\]

They support the simpler candidate

\[
 \boxed{(-1)^s(s-1),}                                    \tag{9}
\]

but (9) remains a conjecture until either the terminal-log reduction is
derived symbolically or another page is checked.  In particular, the former
factorial guess should not be used in an induction.

## 4. Verification

Run

```text
python tools/check-s4-base-natural-right-wall-modp.py
```

The checker builds only level zero, verifies all ranks and the one-coordinate
quotient over both primes, and explicitly asserts that the small CRT
representative is `3` and that the factorial candidate `6` fails.  No
unproved rational height bound is used to turn the CRT representative into a
full characteristic-zero reconstruction.
