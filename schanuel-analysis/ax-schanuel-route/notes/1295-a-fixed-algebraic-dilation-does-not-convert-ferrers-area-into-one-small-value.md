# A fixed algebraic dilation does not convert Ferrers area into one small value

## 1. The tempting displaced value

Let an actual auxiliary polynomial have radial pullback

\[
 f(w)=P\bigl((1+w)\log2,(1+w)\log3,
             2e^{w\log2},3e^{w\log3}\bigr).       \tag{1.1}
\]

At `w=1`, this is

\[
 f(1)=P(2\log2,2\log3,4,9).                       \tag{1.2}
\]

Thus it is the value at the original point of the algebraic-coefficient
polynomial

\[
 Q(X_1,X_2,Y_1,Y_2)=P(2X_1,2X_2,2Y_1,3Y_2).      \tag{1.3}
\]

Unlike evaluation at `w=1/N`, this introduces no growing radical field.
It is therefore a valid way to turn a nonzero analytic tail into a
Philippon-type value, provided the tail is sufficiently small.

## 2. Schwarz gain uses radial order, not the number of Ferrers cells

If `ord_0 f>=T`, then for every `R>1`,

\[
 |f(1)|\le R^{-T}\max_{|w|=R}|f(w)|.              \tag{2.1}
\]

For an exponential polynomial of degree/type `Delta` and coefficient
height `Sigma`, the standard bound has the shape

\[
 \log\max_{|w|=R}|f(w)|
 \le \Sigma+O(\Delta\log(1+R)+\Delta R).          \tag{2.2}
\]

Optimizing at `R` of order `T/Delta` certifies

\[
 -\log|f(1)|
 \ge T\log(T/\Delta)-O(T+\Sigma).                 \tag{2.3}

The all-height stable construction has ordinary radial truncation

\[
 T\le J=s^2+4s+1.                                 \tag{2.4}

Its Ferrers/Smith count

\[
 F_s=s^4+O(s^3)                                   \tag{2.5}

counts many angular/packet coefficient conditions.  It is not the order of
vanishing of one scalar function (1.1).  Vanishing of all rows with radial
degree `<J` still implies only `ord_0 f>=J` after the angular variable is
specialized.

Consequently radial order alone certifies only the scale

\[
                         O(s^2\log s),             \tag{2.6}

not `F_s log s=O(s^4 log s)`.  The actual value could be smaller because
of additional structure, but that would require a new estimate not implied
by the jet order.

## 3. Consequence for the stable Philippon route

Note 1285 correctly labels `F_s log s` only as an optimistic target.  The
present calculation shows that it cannot be obtained merely by evaluating
one stable RGL polynomial at a fixed algebraic dilation.  The defect-one
Philippon cost remains

\[
                         O(s^4\log s),             \tag{3.1}

after the height compression of Note 1286, so (2.6) is two powers short.

To revive the stable route one needs a genuine aggregation theorem: for
example an exterior-power/determinant construction which converts the
`F_s` independent packet conditions into values while keeping each
generator's degree and height at the stable scale.  A determinant whose
degree and height grow by the same packet count does not help.

Thus fixed displacement solves the elementary `value=0` problem but not
the arithmetic scale problem.  Until an aggregation theorem is supplied,
the critical `L=O(s)` anchor route remains the route with the correct
single-value scale.
