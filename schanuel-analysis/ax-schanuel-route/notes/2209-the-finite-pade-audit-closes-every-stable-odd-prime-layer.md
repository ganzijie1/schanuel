# Note 2209. The finite Padé audit closes every stable odd-prime layer

## 1. Terminal minors and their exceptional primes

Continue the Frobenius descent of Note 2208.  For every terminal state
((h,M)) not in

\[
 (1,3),(2,4),(2,5),(3,7),                           \tag{1.1}
\]

take the gcd of the numerators of all full-column minors of
(mathcal P_{h,M}).  After discarding primes (p<M), for which that
terminal state cannot occur with (M\le p), the complete list is

\[
 \boxed{11,19,23,523,15373,4619269,682424663093.}   \tag{1.2}

The corresponding states are

\[
\begin{array}{c|c}
(h,M)&p\\ \hline
(1,4)&19\\
(2,6)&11,23\\
(3,8)&523,4619269\\
(4,10)&15373,682424663093.
\end{array}                                         \tag{1.3}

At each entry of (1.3), the new kernel with nonzero constant denominator
coefficient is one-dimensional.  Its numerator and denominator both
have exact degree (h), and the denominator is coprime to
(R=1-6X+X^2).

## 2. Lifting a terminal approximant

Let a reduced terminal approximant be (A/B), with
(a=\deg A), (b=\deg B).  Reversing all Frobenius descents gives

\[
 Y(X)=H_q(X)\frac{A(X^q)}{B(X^q)}.                  \tag{2.1}

If (c) is the degree cancelled between (H_q) and (B(X^q)), the
reduced numerator and denominator degrees are

\[
 n=q-1+qa-c,
 \qquad d=qb-c.                                     \tag{2.2}

Since (H_q=R^{(q-1)/2}), one has

\[
 c\in\left\{0,\frac{q-1}{2},q-1\right\},           \tag{2.3}

according as (B) shares zero, one, or both roots of (R).  The
original effective row relation has numerator and denominator degrees at
most (r-1), while its terminal height satisfies

\[
 r-1\le hq.                                         \tag{2.4}

For every state in (1.3), (a=b=h) and (c=0).  Hence
(n=(h+1)q-1>hq\ge r-1), a contradiction.  Thus none of the exceptional
minor primes in (1.2) lifts to a row relation.

## 3. The three one-dimensional normal Padé states

The terminal kernels at ((1,3),(2,5),(3,7)) have rank exactly one at
every relevant prime.  Away from the resultant primes in Note 2208,
(c=0), and (2.2)--(2.4) immediately contradict one another.

At a resultant prime, the denominator shares exactly one root of (R),
not both.  Hence (c=(q-1)/2), while (a=b=h).  Therefore

\[
 n=(h+1)q-1-\frac{q-1}{2}>hq\ge r-1,               \tag{3.1}

again impossible.  This also disposes of the large primes
(219577,6481,2132279); their size is irrelevant after the exact degree
comparison.

## 4. The two-dimensional state ((2,4))

Only this state needs a short case split.

* If (b=2) and there is no cancellation, (d=2q), so (r\ge2q+1).
  Since (m\ge r), its contact order is at least
  (lceil(r+2m)/q\rceil\ge7), contradicting (M=4).
* If (b=2) and exactly one root cancels, then
  (d=(3q+1)/2), whereas (M=4) and (m\ge r) imply
  (3r\le4q).  These inequalities are incompatible.
* Cancellation of both roots requires (B) to be a multiple of (R).
  The Padé equation permits this only at (p=5).  Its numerator has
  degree two, so (2.2) gives (n=2q), forcing (r\ge2q+1), again
  incompatible with (M=4).
* If (b\le1), the Padé equation forces (a=2), except at (p=19),
  where (a=b=1).  The former violates (2.4).  In the latter case the
  linear denominator is coprime to (R), so (n=2q-1), while (M=4)
  forces (r\le4q/3), again impossible.

Thus ((2,4)) also cannot lift.

## 5. Stable-layer theorem

Combining Notes 2206--2209 gives

> **Stable odd-prime beta saturation.** Let (q=p^e\le m) and suppose
> the next (p)-power (Q=pq) satisfies (Q\ge3m).  Then
> 
> \[
> \operatorname{rank}_{\mathbf F_p}
> (A_{(1+i+j)\bmod q}B_{\lfloor(1+i+j)/q\rfloor})_{
> 0\le i<m,\ 0\le j<2m}=m.                          \tag{5.1}
> \]

This is an all-order theorem, including every partial (q)-block.  The
only remaining ODBS cases are now

\[
 \boxed{p=5,7,\qquad2m<Q<3m,\qquad d=Q-2m>q.}       \tag{5.2}

The (p=3) crossing case and every (p\ge11) crossing case were already
closed in Note 2206.  Hence ODBS has been reduced to two fixed-prime
Cartier boundary recursions.

## 6. Verification

Run

```text
python tools/check-note2209-finite-pade-audit.py
```

The checker computes all terminal determinantal divisors, factors every
exceptional integer, verifies the modular kernel degrees and root gcds,
and checks the ((2,4)) exceptional subcases.

