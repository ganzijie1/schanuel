# Note 1691. Small Hermite residual ideals have short pair certificates, but no uniform theorem yet

## 1. Exact residual ideal in one economical chart

Use the standard centres \(n=0,\ldots,S-1\), put

\[
A_{(n,t),(i,j)}=(i+j\alpha)^t b^{in}\Theta^{jn},
\qquad 0\leq t<T,
\tag{1.1}
\]

and order the economical columns by the real frequencies
\(\beta_{ij}=i+j\alpha\). Fix an \(N=ST\)-column base \({\cal B}\), write

\[
D_{\cal B}(\Theta)=\det A_{\cal B}(\Theta),
\tag{1.2}
\]

and append one Ferrers row \(v\). For every \(e\notin{\cal B}\), the
fundamental-circuit residual of Note 1686 is exactly

\[
G_e(\Theta)
=\det\begin{pmatrix}A_{\cal B}&A_e\\v_{\cal B}&v_e\end{pmatrix},
\qquad
R_e^{\cal B}={G_e\over D_{\cal B}}.
\tag{1.3}
\]

Thus the family in Note 1689 is the concrete bordered-minor ideal

\[
I_{{\cal B},v}=(G_e:e\notin{\cal B})\subset K_0[\Theta].
\tag{1.4}
\]

Because \(K_0[\Theta]\) is a PID, let

\[
\gamma=\gcd_{e\notin{\cal B}}G_e,
\qquad h=\gcd(\gamma,D_{\cal B}).
\tag{1.5}
\]

Only \(h\) is automatically legal projective content:

\[
{G_e\over D_{\cal B}}={G_e/h\over D_{\cal B}/h}.
\tag{1.6}
\]

A nonconstant factor of \(\gamma/h\) does not cancel from the chart
denominator; bounding its value at \(\theta\) would reintroduce the
selected-place problem. Hence the exact unit-ideal condition after
justified normalization is

\[
\gcd_e(G_e/h)=1,
\qquad\hbox{equivalently}\qquad \gamma\mid D_{\cal B}.
\tag{1.7}
\]

This criterion is proved. It is not proved that (1.7) holds for every
economical base and every first surviving Ferrers edge.

## 2. Exact quadratic-field experiment

The checker works over

\[
K_0=\mathbf Q(\sqrt2),\qquad \alpha=\sqrt2,\qquad b=2,
\tag{2.1}
\]

uses the first \(N\) columns in real-frequency order as \({\cal B}\), and
takes \(v=(n=0,t=T)\). Determinants are computed exactly by the Berkowitz
algorithm. After dividing only the legal common factor (1.5), each
polynomial is independently put in primitive
\(\mathbf Z[\sqrt2][\Theta]\) form.

The complete finite output is:

| \((S,T,r)\) | \(\gamma\) | primitive residual degrees | input bit height \(B_{\rm bit}\) | best two-term certificate: bits / degree / pair |
|---|---:|---|---:|---|
| \((2,1,2)\) | \(1\) | \(1,1\) | 2 | \(2/0/(0,1)\) |
| \((2,2,3)\) | \(1\) | \(2,3,2,3,3\) | 5 | \(8/1/(0,2)\) |
| \((2,3,3)\) | \(1\) | \(4,5,5\) | 8 | \(32/4/(1,2)\) |
| \((3,1,3)\) | \(1\) | \(2,3,5,3,5,5\) | 5 | \(7/2/(0,1)\) |
| \((3,2,3)\) | \(\Theta\) | \(7,9,9\) | 11 | \(46/8/(0,1)\) |
| \((4,1,3)\) | \(\Theta-1\) | \(4,7,4,7,7\) | 8 | \(16/3/(0,2)\) |

In the last two rows, \(\gamma\) divides \(D_{\cal B}\) exactly. In every
row the normalized family has gcd one. More strongly, at least one pair
already has gcd one. Extended Euclid for that pair gives

\[
U(\Theta)\widetilde G_i(\Theta)
+W(\Theta)\widetilde G_j(\Theta)=d,
\qquad
U,W\in\mathbf Z[\sqrt2][\Theta],\quad d\in\mathbf Z_{>0},
\tag{2.2}
\]

with the sizes in the final column. Bit height counts numerators and
denominators in the fixed power basis \(1,\sqrt2\), and certificate height
also counts \(d\).

Every displayed identity is exact. The table is nevertheless only a
finite experiment; it does not prove that two residuals remain coprime as
\(S,T,r\) grow.

## 3. Translation content is completely explained

Translate all centres by one. Column \((i,j)\) in (1.1) is then multiplied
by

\[
\mu_{ij}=b^i\Theta^j.
\tag{3.1}
\]

Multilinearity proves

\[
G^{[+1]}_e
=\left(\prod_{c\in{\cal B}}\mu_c\right)\mu_eG_e.
\tag{3.2}
\]

For \((S,T,r)=(2,2,3)\), the first four real-ordered columns are

\[
(0,0),(1,0),(0,1),(2,0).
\tag{3.3}
\]

The base product in (3.2) contains \(\Theta\), and every unused column
contains at least one further \(\Theta\). The shifted residual family
therefore has gcd \(\Theta^2\). The checker verifies (3.2) term by term and
obtains primitive degrees

\[
2,4,2,4,4.
\tag{3.4}
\]

Thus this \(\Theta^2\) is exactly visible column content, not evidence for a
new unexplained Fitting factor. It supports removing only factors justified
simultaneously in numerator and chart denominator.

## 4. A coefficient-height slice

Keep \((S,T,r)=(2,2,3)\) and vary \(b\). Exact primitive input and
best-pair certificate bit heights are

| \(b\) | input | certificate |
|---:|---:|---:|
| 2 | 5 | 8 |
| 3 | 7 | 8 |
| 5 | 11 | 17 |
| 11 | 15 | 29 |

At this fixed degree the observed certificate height is at most
\(2B_{\rm bit}+2\). Across all six rows of the first table it lies within
the tested additive envelope

\[
B_{\rm bit}+q^2\lceil\log_2(q+2)\rceil.
\tag{4.1}
\]

This is consistent with Note 1689's target, but it does not asymptotically
distinguish \(B+q^2\log q\) from \(qB\): the degrees are small and the
parameters are not independently variable over a large range.

For \(S=2,T=3\), raw pair resultants have very large norms even though the
extended-gcd certificate remains within (4.1). A short integral certificate
may use a proper divisor of the resultant after fraction-field Euclid and
denominator clearing. The raw Sylvester resultant is therefore not the
right experimental height invariant.

## 5. What the three elimination mechanisms do not yet prove

Bareiss elimination proves (1.3) without fake powers of earlier pivots.
Subresultant Euclid finds (2.2) and often exposes the common factors
\(\Theta\) or \(\Theta-1\). These are algorithmic advantages, not a height
theorem. For arbitrary degree-\(q\), height-\(B\) inputs, the same
subresultant matrices still have \(O(q)\) rows of height \(B\), recovering
the generic \(O(qB+q\log q)\) bound.

Neville positivity controls signs and ratios only after specializing
\(\Theta\) at the selected real place. A Bezout identity is a polynomial
coefficient identity before specialization; its Euclidean combinations have
alternating signs and need not form a positive planar network. Positivity
of evaluated minors does not bound the coefficient height of \(U,W\).

The tables suggest two possible mechanisms:

1. a pair of low-edge residuals may already generate the normalized ideal;
2. all common subresultant factors may come from visible base-column content
   and cancel before the last Euclidean step.

Neither statement is established beyond the finite cases. A different
economical base or a nonrectangular Ferrers edge could destroy both.

## 6. Precise remaining theorem

The useful uniform target is:

> For every economical base and first surviving Ferrers edge, the legal
> normalization (1.5) satisfies (1.7), and there are
> \(A_e\in K_0[\Theta]\), not necessarily supported on two residuals, with
> \[
> \sum_e A_e\widetilde G_e=d\ne0
> \tag{6.1}
> \]
> and
> \[
> \max_e h(A_e)+\max_e\deg A_e+h(d)
> \leq C\{B+q^2\log(q+2)\},
> \tag{6.2}
> \]
> where the leading constant is independent of \(S,T\).

A proof would need a genuine displacement-rank recurrence, a telescoping
subresultant formula, or a polynomial-network factorization controlling
coefficient height. The finite pair certificates identify plausible pivots
but do not provide that proof.

The existential selection mechanism of Note 1689 therefore remains
conditional. The generic factor \(q\) multiplying \(B\) has been avoided
in the tested cases, not uniformly. Neither the anchored Gel'fond statement
nor Schanuel's conjecture is proved.

tools/check-hermite-residual-short-bezout.py constructs the actual bordered
Hermite determinants over \(\mathbf Q(\sqrt2)\), verifies their gcds and
legal chart content, produces and checks the two-term integral Bezout
identities, proves (3.2) in the test packet, and records the finite height
slice.
