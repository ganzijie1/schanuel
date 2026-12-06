# Target nonvanishing is a third-order moment inequality

## 1. Removing the theta normalization

Put (q=-t), where (0<t<1), and define

\[
 M_r(t)=\sum_{n\ge1,\ n\text{ odd}}\sigma_r(n)t^n
       =\sum_{d\ge1,\ d\text{ odd}}
         \frac{d^rt^d}{1-t^{2d}}.                       \tag{1.1}
\]

The odd Eisenstein series satisfies (G_{r+1}(-t)=-M_r(t)), up to the
fixed nonzero period normalization.  The two columns in the weight-(k)
balanced Wronskian have the same modular weight.  Hence their common theta
period cancels in their ratio.  The exact identity

\[
 G_4=(2-\lambda)G_2
\]

then gives

\[
 \frac{G_k}{(2-\lambda)G_{k-2}}
 =C_k\frac{M_{k-1}(t)M_1(t)}{M_{k-3}(t)M_3(t)},          \tag{1.2}
\]

where (C_k\ne0) is independent of (t).

Since the theta uniformization is unramified at the target
(\lambda=-1/2), and since the second column is nonzero there, the primitive
carrier (w_k(-1/2)) is nonzero if and only if

\[
 \frac d{dt}
 \log\frac{M_{k-1}(t)M_1(t)}{M_{k-3}(t)M_3(t)}\ne0       \tag{1.3}
\]

at the corresponding (t=t_b=0.02531991336\ldots).

## 2. The exact positive-measure inequality

Let

\[
 a_d(t)=\frac{t^d}{1-t^{2d}},
 \qquad
 \psi_t(d)=t\frac d{dt}\log a_d(t)
 =d\frac{1+t^{2d}}{1-t^{2d}},                           \tag{2.1}
\]

and let (\mathbb E_r) denote expectation on the positive odd integers with
probability proportional to (d^ra_d(t)).  Then

\[
 \Phi_r(t):=t\frac d{dt}\log M_r(t)
 =\mathbb E_r[\psi_t(d)].                                \tag{2.2}
\]

Consequently the desired strict sign is exactly

\[
 \boxed{
 \Phi_{k-1}(t_b)-\Phi_{k-3}(t_b)
 >\Phi_3(t_b)-\Phi_1(t_b).}                             \tag{2.3}
\]

The direction (>) agrees with the exact positive values of the primitive
Wronskians through weight 78 after accounting for the orientation of the
(q\)-to-(\lambda) coordinate.

## 3. Why ordinary moment positivity is insufficient

The function (d\mapsto\psi_t(d)) is strictly increasing.  Exponential
tilting by (d^2) therefore gives

\[
 \Phi_{r+2}(t)>\Phi_r(t).                                \tag{3.1}
\]

Equivalently, every individual ratio (M_{r+2}/M_r) is strictly increasing
in (t).  This is a TP2 or monotone-likelihood-ratio consequence.

But (2.3) compares **two increments** of the increasing sequence
(r\mapsto\Phi_r).  Monotonicity alone does not imply that its increments
increase.  Thus Stieltjes positivity, log-convexity of (M_r), and the
positive (2\times2) Hankel minors do not prove target nonvanishing.

### REDUCTION 3.1

Target 5.1 of Note 414 follows from strict discrete convexity

\[
 \Phi_{r+2}-2\Phi_r+\Phi_{r-2}>0
 \quad(r\ge3)                                           \tag{3.2}
\]

at (t_b).  More economically, it is enough to prove that the increments
(\Phi_{r+2}-\Phi_r) have their strict minimum at (r=1).

This is a third-order total-positivity statement for the kernel

\[
 (r,t)\longmapsto
 \sum_{d\text{ odd}}d^r\frac{t^d}{1-t^{2d}},             \tag{3.3}
\]

not the second-order positivity already used for the Hankel determinants in
Note 402.

However, strict discrete convexity is only a sufficient condition, and it is
too strong.  An 80-digit positive-measure computation through (r=299)
finds that

\[
 \Phi_{r+2}-\Phi_r
\]

first decreases at (r=7) and has many later small oscillations.  It tends
numerically to (0.5440453537\ldots), while the baseline increment is only

\[
 \Phi_3-\Phi_1=0.03034511236\ldots .                    \tag{3.4}
\]

Thus a blanket TP3/discrete-convexity theorem cannot be the proof.  The exact
diagnostic is reproduced by `check-target-moment-increments.py`; it is finite
evidence, not a proof of the all-weight lower bound.

## 4. Resolution

Note 416 proves (2.3) without the false discrete-convexity strengthening.
The exact certificate through weight 78 handles the bounded range.  For every
larger weight, the Lipschitz dual spectrum has one dominant mode; explicit
fourth-power tail sums give

\[
 \Phi_{r+2}-\Phi_r>0.4807>0.071>\Phi_3-\Phi_1.
\]

Thus the all-weight target nonvanishing is closed.  The integral low-height
realization remains the separate arithmetic Target 4.1 of Note 414.
