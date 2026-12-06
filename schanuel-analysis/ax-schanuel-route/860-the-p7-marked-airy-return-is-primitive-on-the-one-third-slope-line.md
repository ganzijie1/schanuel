# The `p=7` marked Airy return is primitive on the one-third-slope line

## Status

- **THEOREM:** at the symmetric fibre `a=0` and `p=7`, the marked inverse
  Dwork Frobenius is diagonal on the two cubic character channels.
- **THEOREM:** its return coefficient on the slope-`1/3` channel has
  `pi`-valuation two, exactly the valuation of that primitive Frobenius
  channel.  Their normalized ratio is `1/2` modulo `pi`.
- **CONSEQUENCE:** the good-fibre primitivity gate left open in Notes
  800--804 is satisfied explicitly.  It gives a unit return pivot, not an
  additional Smith divisor.

## 1. Symmetric fibre and exact reduction

Take

\[
 p=7,
 \qquad \pi^6=-7,
 \qquad a=0.
\]

Writing `t=z^3`, the inverse Dwork kernel is

\[
 F(0,z)^{-1}=\exp(-\pi t+\pi t^7)
             =\sum_{m\ge0}h_m t^m.                         \tag{1.1}
\]

Because `7=1 mod 3`, the two monomial channels do not mix.  The marked
reduction rule is

\[
 z^{n+3}=-\frac{n}{3\pi}z^n-\frac1{3\pi}e_0.              \tag{1.2}
\]

Let

\[
 7F(0,z)^{-1}z^{7i}equiv c_i e_0+G_{ii}e_i,
 \qquad i=1,2.                                             \tag{1.3}
\]

All off-diagonal primitive entries vanish by the cubic character grading.

## 2. The constant-kernel contribution

The term `h_0=1` is enough modulo `pi^6`.  Applying (1.2) gives

\[
 z^7=\frac4{9\pi^2}z
     +\left(\frac4{9\pi^2}-\frac1{3\pi}\right)e_0,       \tag{2.1}
\]

and

\[
 z^{14}=\frac{880}{81\pi^4}z^2
 +\left(
 \frac{440}{81\pi^4}-\frac{88}{27\pi^3}
 +\frac{11}{9\pi^2}-\frac1{3\pi}
 \right)e_0.                                               \tag{2.2}
\]

Since `7=-pi^6`, these imply

\[
 \begin{aligned}
 G_{11}&\equiv-\frac49\pi^4,\\
 c_1&\equiv-\frac49\pi^4+\frac13\pi^5
 \end{aligned}
 \pmod {\pi^6},                                            \tag{2.3}
\]

and

\[
 \begin{aligned}
 G_{22}&\equiv-\frac{880}{81}\pi^2,\\
 c_2&\equiv-\frac{440}{81}\pi^2
       +\frac{88}{27}\pi^3
       -\frac{11}{9}\pi^4
       +\frac13\pi^5
 \end{aligned}
 \pmod {\pi^6}.                                            \tag{2.4}
\]

## 3. Why the infinite tail cannot change (2.3)--(2.4)

The standard Dwork coefficient estimate for the splitting function and its
inverse gives

\[
 v_\pi(h_m)\ge \frac{(p-1)^2}{p^2}m=\frac{36}{49}m.        \tag{3.1}
\]

A contribution inserted after `ell` further applications of (1.2) loses
`ell+1` powers of `pi`.  Its arithmetic-progression numerator contains at
least `floor(ell/7)` multiples of `7`, because `3` is invertible modulo
`7`.  Therefore its valuation is at least

\[
 6+\frac{36}{49}m-(\ell+1)+6\left\lfloor\frac\ell7\right\rfloor.
                                                                    \tag{3.2}
\]

Here `ell<=m+3` for the two channels.  For `m>=12`, (3.2) is bounded below
by

\[
 \frac{29m-28}{49}>6.                                     \tag{3.3}
\]

The finitely many terms `1<=m<=11` are evaluated exactly in the checker;
each is divisible by `pi^6`.  Thus the entire nonconstant tail vanishes
modulo `pi^6`, proving (2.3)--(2.4).

## 4. Exact slope and return conclusions

Equations (2.3)--(2.4) give

\[
 v_\pi(G_{11})=v_\pi(c_1)=4,
 \qquad
 v_\pi(G_{22})=v_\pi(c_2)=2.                              \tag{4.1}
\]

Since `v_pi(7)=6`, these are the Airy slopes `2/3` and `1/3`.  On the
minimal-slope line,

\[
 \boxed{
 \frac{c_2}{G_{22}}\equiv\frac12\pmod\pi.}                \tag{4.2}
\]

Hence the marked return row has primitive nonzero projection to the
slope-`1/3` line.  This proves the finite good-fibre condition requested in
Note 800, item 3 of its finite computation, at the explicit prime `7`.

But (4.2) is a unit.  After charging the Airy slope itself, the return row
has no residual positive valuation.  This agrees with the determinant
conservation correction in Note 556 and the unit-pivot calculation in Note
857: the first Airy return layer supplies transversality, not the missing
residual-dependent divisor.

## 5. Next calculation

Because the first normalized return is now explicitly a unit, the next
candidate is the derivative of the normalized return splitting in the
parameter `a`, combined with the Kummer residual direction.  It must be
computed after eliminating (4.2), not by counting either `c_2` or `G_22`
separately.  This is the concrete second-page Schur complement targeted in
Note 859.

