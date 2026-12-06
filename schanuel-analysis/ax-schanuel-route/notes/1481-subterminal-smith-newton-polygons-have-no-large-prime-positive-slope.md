# Subterminal Smith--Newton polygons have no large-prime positive slope in the tested range

## 1. Question and exact scope

For the restricted logarithmic toy of Note 1472, let

\[
 K_{D,T}=\ker_{\mathbf Z}A_{D,T}
\]

be the saturated lattice of degree-\(D\) coefficient vectors whose leaf jet
vanishes in total degrees below \(T\).  Let

\[
 B_T:K_{D,T}\longrightarrow \mathbf Z^{T+1}
\]

be the homogeneous degree-\(T\) **raw** derivative jet.  This note asks
whether sacrificing up to six levels below the terminal contact

\[
 \tau_D=\left\lfloor{(D+2)^2\over4}\right\rfloor
\]

reveals a useful middle Smith quotient which was hidden by the gcd and top
determinant in Note 1472.

The answer in the exact range

\[
 4\leq D\leq8,\qquad T=\tau_D-r,qquad
 0\leq r\leq\min(D,6)                                      \tag{1.1}
\]

is negative at all primes \(p>D\).  This is a finite theorem about the 35
displayed matrices, not yet an all-\(D\) theorem.

## 2. Hasse normalization and the complete slopes

Write \(b_{u,T-u}\) for the \((u,T-u)\)-raw derivative.  The symmetric
Hasse jet is

\[
 {b_{u,T-u}\over u!(T-u)!}
 ={1\over T!}\binom Tu b_{u,T-u}.                         \tag{2.1}
\]

Consequently the integral numerator matrix is

\[
 C_T=\operatorname{diag}_{0\leq u\leq T}\binom Tu\,B_T,   \tag{2.2}
\]

and if its nonzero Smith invariants are
\(e_1\mid\cdots\mid e_q\), the normalized Smith slopes at a prime \(p\)
are exactly

\[
 \lambda_{p,i}=v_p(e_i)-v_p(T!).                           \tag{2.3}
\]

Thus the rational invariant belonging to the \(i\)-th layer is \(e_i/T!\),
and the \(k\)-th determinantal divisor is
\(\prod_{i\leq k}e_i/(T!)^k\).  This retains every middle slope; it does not
replace them by a gcd or a total determinant.

The following table records the natural logarithms
\(\log(e_i/T!)\), in Smith order.  `ker` is
\(\operatorname{rank}K_{D,T}\), `im` is
\(\operatorname{rank}B_T\), and `logH` is the maximum-entry logarithmic
height of an LLL basis of the saturated coefficient lattice.  It is a basis
bound, not the exact successive-minimum profile when the rank exceeds two.

| D | r | T | ker | im | logH | normalized log Smith slopes |
|---:|---:|---:|---:|---:|---:|:---|
|4|0|9|1|1|8.566| -4.536 |
|4|1|8|5|4|6.957| -8.525, -6.040, -3.401, +0.693 |
|4|2|7|10|5|3.401| -7.832, -4.787, -3.401, 0, +0.693 |
|4|3|6|15|5|3.401| -5.886, -4.094, -2.485, 0, +0.693 |
|4|4|5|20|5|1.792| -4.094, -2.485, -1.792, -0.693, +0.693 |
|5|0|12|2|2|11.375| -11.434, -4.248 |
|5|1|11|6|4|8.237| -13.631, -9.441, -6.733, -3.843 |
|5|2|10|11|5|5.781| -11.926, -8.931, -6.733, -6.040, 0 |
|5|3|9|17|6|5.347| -9.624, -8.525, -6.040, -4.094, 0, +0.693 |
|5|4|8|23|6|5.347| -8.525, -7.832, -4.787, -3.401, 0, +0.693 |
|5|5|7|29|6|3.401| -7.832, -5.886, -4.094, -2.485, 0, +0.693 |
|6|0|16|1|1|15.863| -13.460 |
|6|1|15|5|4|17.158| -20.039, -15.252, -11.919, +0.156 |
|6|2|14|10|5|12.182| -20.627, -15.791, -12.532, -7.745, -4.654 |
|6|3|13|15|5|8.426| -17.988, -14.324, -13.631, -8.525, -6.040 |
|6|4|12|21|6|7.745| -16.116, -13.631, -11.233, -7.832, -6.040, +0.693 |
|6|5|11|28|7|5.375| -14.324, -11.926, -8.931, -6.733, -6.040, 0, +0.693 |
|6|6|10|35|7|5.347| -11.926, -9.624, -8.525, -6.040, -4.094, 0, +0.693 |
|7|0|20|2|2|25.293| -24.025, -6.965 |
|7|1|19|6|4|20.630| -28.302, -21.081, -18.778, -9.548 |
|7|2|18|11|5|20.313| -25.357, -22.872, -18.430, -14.558, -5.299 |
|7|3|17|17|6|16.398| -26.861, -21.138, -17.043, -16.350, -12.102, -3.833 |
|7|4|16|23|6|11.308| -24.028, -22.236, -19.528, -15.097, -9.537, -7.745 |
|7|5|15|29|6|10.310| -23.335, -20.627, -16.889, -14.324, -10.923, -6.040 |
|7|6|14|36|7|10.310| -21.320, -17.988, -14.324, -13.631, -8.525, -6.040, 0 |
|8|0|25|1|1|34.714| -19.586 |
|8|1|24|5|4|29.604| -33.114, -30.811, -18.753, -11.637 |
|8|2|23|10|5|26.405| -37.678, -29.467, -26.376, -19.602, -12.800 |
|8|3|22|15|5|19.804| -35.641, -29.554, -26.915, -22.821, -15.965 |
|8|4|21|21|6|27.607| -33.649, -29.400, -26.222, -21.668, -15.559, -4.809 |
|8|5|20|28|7|19.695| -33.900, -29.400, -25.763, -22.361, -17.043, -13.711, -7.091 |
|8|6|19|35|7|15.515| -31.597, -27.554, -24.664, -19.528, -17.737, -12.795, -7.784 |

Every complete adjacent Fitting determinant, i.e. the sum of every row of
slopes in the table, is negative.  Some small cases have one positive
middle slope, but its size is at most \(\log2\) except for the smaller
\(\log(7/6)\) example.  It is supported entirely at primes at most \(D\),
does not grow in the data, and has disappeared altogether by \(D=8\).

## 3. The stronger finite finding: raw layers are D-smooth

The checker factors **every** raw Smith invariant, not merely its product.
For every case in (1.1),

\[
 p\mid d_i(B_T)\quad\Longrightarrow\quad p\leq D.          \tag{3.1}
\]

Examples showing the middle layers are:

\[
\begin{array}{c|c|l}
(D,T)&q&\text{raw Smith invariants}\\ \hline
(4,8)&4&(8,24,24,576)\\
(5,9)&6&(8,24,24,72,2880,5760)\\
(6,15)&4&(864,20736,248832,1119744000)\\
(7,18)&5&(20736,124416,1244160,2488320,3732480000)\\
(8,20)&7&(2304,41472,82944,414720,9953280,348364800,52254720000).
\end{array}                                                       \tag{3.2}
\]

All determinantal divisors are the cumulative products in (3.2), so (3.1)
also holds for every exterior/Fitting layer.

The binomial row weights in (2.2) may introduce primes larger than \(D\).
Nevertheless their normalized valuations satisfy the sharper observed law

\[
 v_p(e_i)-v_p(T!)\leq0\qquad(p>D)                           \tag{3.3}
\]

for every individual Smith layer in all 35 cases.  Thus there is no hidden
large-prime positive middle slope.  At these primes, Hasse normalization
only leaves a denominator or exactly cancels it.

## 4. Exact local criterion for an all-degree theorem

Here is the algebraic statement which would promote (3.1) from data to a
theorem.  Let \(R=\mathbf Z_{(p)}\), let \(C\) be finite free, and let

\[
 F_{t-1}\subset F_t\subset A
\]

be filtered submodules of a finite free \(R\)-module.  Suppose:

1. \(C\simeq A^\vee\) through a perfect \(R\)-pairing;
2. both \(F_{t-1}\) and \(F_t\) are direct summands of \(A\);
3. the raw boundary map on
   \(K_t=\operatorname{Ann}(F_{t-1})\) differs from the induced pairing
   with \(F_t/F_{t-1}\) only by matrices in \(\operatorname{GL}(R)\).

Then

\[
 K_t/K_{t+1}\simeq(F_t/F_{t-1})^\vee                    \tag{4.1}
\]

is free and the nonzero Smith invariants of the boundary map are \(p\)-adic
units.  Indeed, split both filtered inclusions over the DVR; the perfect
pairing identifies successive annihilator quotients with the dual successive
filtered quotient.  This proves (4.1), and the Smith assertion follows.

Equivalently, if \(E_t\) is an integral matrix presenting \(F_t\), the
direct-summand condition is

\[
 \operatorname{rank}_{\mathbf F_p}(E_t\bmod p)
 =\operatorname{rank}_{\mathbf Q}E_t.                         \tag{4.2}
\]

Applying (4.2) at both \(t-1\) and \(t\) says that the modular rank increment
equals the characteristic-zero rank increment.  A drop is exactly a
positive \(p\)-Smith slope in the adjacent quotient.

For the dual Ferrers algebra of Note 1480,

\[
 A_D=\bigoplus_{s=0}^D
 \mathbf Z_{(p)}[K]/\prod_{k=0}^s(K-k)^{D-s+1},             \tag{4.3}
\]

all node and line differences are units when \(p>D\).  The source changes
of basis use only binomial/factorial factors of order at most \(D\), hence
are also units there.  Therefore an integral Ferrers Gröbner basis whose
leading coefficients are products of these differences would verify all
three hypotheses and prove (3.1) for every \(D,T\).

Note 1483 now proves exactly this integral statement.  Its central Newton
recursion constructs monic degree-nonincreasing border relations over
\(\mathbf Z[1/D!]\), so every filtered image \(F_t\) is a free direct
summand.  Consequently (4.2), hence (3.1), holds for every \(D,T\) and
every \(p>D\).  This conclusion uses more than Note 1480's full square
determinant.

## 5. Verdict for the Ax--Schanuel route

Sacrificing \(O(D)\) contact does create higher-rank adjacent quotients and,
in small degrees, isolated positive normalized middle slopes.  The complete
Newton polygons show that these do **not** supply the required mechanism:

1. every tested raw middle Smith invariant is \(D\)-smooth;
2. every normalized \(p>D\) slope is nonpositive;
3. every top exterior normalized degree is negative;
4. the positive small-prime slopes are bounded in the sample and vanish in
   all seven tested \(D=8\) cutoffs;
5. the LLL coefficient-lattice heights remain compatible with a quadratic
   scale, but that alone cannot compensate for the missing large-prime
   divided-jet content.

Thus the unmodified restricted toy has no rank-\(k\) subterminal quotient
with a positive large-prime slope: Note 1483 promotes the finite pattern to
an all-degree theorem.  The live route therefore needs an additional
arithmetic coupling or lift which genuinely changes the localized filtered
module, rather than merely selecting a different Smith layer of the same
one.

## 6. Reproducibility

Run

```text
python tools/check-subterminal-smith-slopes.py --full
```

The checker constructs exact rational jets, takes saturated integer kernels
by transformed Hermite normal form, computes full raw and Hasse-numerator
Smith normal forms, forms every determinantal divisor, factors every slope
prime by prime, separates \(p>D\), and checks the assertions (3.1)--(3.3).
No floating-point rank or determinant is used; decimal logarithms in the
table are presentation only.  The default command omits the expensive
\(D=8\) block for a quicker regression; `--degrees 8` checks that block by
itself, while `--full` reproduces all 35 rows.
