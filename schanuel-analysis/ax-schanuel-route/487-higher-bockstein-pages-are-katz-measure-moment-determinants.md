# Higher Bockstein pages are Katz-measure moment determinants

## Status

`THEOREM` for the finite-difference identity of `p`-adic moments.
`IMPORTED` existence and integrality of the ordinary Eisenstein--Kronecker
measure.  `REDUCTION` of higher-Bockstein transversality to an Amice-transform
determinant.  Existing measure constructions do not prove that determinant is
a unit.

## 1. The measure-theoretic integral lattice

On the ordinary locus of the modular curve, Katz's two-variable `p`-adic
Eisenstein measure interpolates the Eisenstein--Kronecker coefficients.
Sprang constructs it from the `p`-adic theta function of the Poincare bundle;
Bannai--Kings identify the corresponding syntomic Eisenstein class and show
that the Gauss--Manin connection acts on the measure space by character
twist.

After restricting the two-variable measure to the one-dimensional weight
direction used by the step-six packet and translating by a prime-to-`p`
torsion component `v`, write the resulting integral measure as `mu_v`.  Up to
the fixed Euler and period normalizations already present in the determinant
line, its moments are

\[
 M_{k,v}=\int_{\mathbf Z_p^\times}x^k\,d\mu_v(x).                  \tag{1.1}
\]

This is the correct integral object.  Ordinary derivatives `R_m` and formal
division by `(k-1)!` are two coordinate presentations of (1.1), neither of
which alone defines the saturated lattice at weights at least `p`.

## 2. Exact finite-difference identity

Put

\[
 g_p=\gcd(6,p-1),\qquad t_p=\frac{p-1}{g_p},
 \qquad e_p=\frac6{g_p}.                                          \tag{2.1}
\]

For a fixed residue class of row indices modulo `t_p`, the forward difference
in that class satisfies the exact identity

\[
 \Delta_{t_p}^{,h}M_{k,v}
 =\int x^k\bigl(x^{6t_p}-1\bigr)^h\,d\mu_v(x)
 =\int x^k\bigl((x^{p-1})^{e_p}-1\bigr)^h\,d\mu_v(x).             \tag{2.2}
\]

Since `x^(p-1)=1 mod p` on `Z_p^times`, (2.2) is divisible by `p^h`.
Define

\[
 q_{p,e}(x)=\frac{(x^{p-1})^{e_p}-1}{p}.                           \tag{2.3}
\]

The `h`-th associated Bockstein row is therefore exactly

\[
 B^{(h)}_{k,v}
 =p^{-h}\Delta_{t_p}^{,h}M_{k,v}
 =\int x^k q_{p,e}(x)^h\,d\mu_v(x).                               \tag{2.4}
\]

No factorial or informal differentiation is involved.  Formula (2.4)
explains the first-page computation of Note 486 and defines every higher page
canonically in the measure lattice.

More explicitly, within a periodic class write `u_j=M_(k+6t_p j,v)` and
`b_h=B^(h)_(k,v)`.  Binomial expansion gives

\[
 u_j=\sum_{h=0}^j{j\choose h}p^h b_h.                              \tag{2.5}
\]

Combining all classes and columns yields the exact Katz--Mahler factorization

\[
 C=P\,\operatorname{diag}_c(1,p,\ldots,p^{L_c-1})\,B,             \tag{2.6}
\]

where `P` is block Pascal with determinant one and `B` is the matrix of the
moments (2.4).  Consequently

\[
 v_p(\det C)=\sum_c{L_c\choose2}+v_p(\det B).                      \tag{2.7}
\]

## 3. The exact graded-rank criterion

Let a periodic class have rows `k,k+6t_p,...,k+6(L-1)t_p`.  The binomial
finite-difference transform is unimodular.  Its Smith exponents are

\[
 0,1,\ldots,L-1                                                   \tag{3.1}
\]

if and only if the associated-graded rows

\[
 \left(
   \int x^k q_{p,e}(x)^h\,d\mu_v(x)
 \right)_{0\leq h<L,\ v\in V_Q}                                  \tag{3.2}
\]

have full rank modulo `p` after all periodic classes are combined.  Under
this criterion the valuation is exactly

\[
 E_p=\sum_c {L_c\choose2}.                                        \tag{3.3}
\]

Thus the residual `delta_p` of Note 486 is exactly `v_p(det B)`, equivalently
the Fitting length of the cokernel of (3.2), not an uncontrolled derivative
factorial.

## 4. Amice-transform formulation

Let

\[
 \mathcal A_v(T)=\int_{\mathbf Z_p^\times}(1+T)^{\ell(x)}d\mu_v(x) \tag{4.1}
\]

be the Amice transform on a chosen weight-space component, with `ell` the
standard analytic coordinate on `1+pZ_p`.  The rows (3.2) are, after a
triangular unit change, the initial Taylor coefficients of the vector

\[
 (\mathcal A_v(T))_{v\in V_Q}.                                    \tag{4.2}
\]

Consequently higher-Bockstein transversality is equivalent to primitivity of
the appropriate Wronskian/Fitting determinant of the primitive-component
Amice transforms.  Weierstrass preparation shows that for a fixed nonzero
determinant its exceptional weights are controlled by its Iwasawa order, but
the existing theory gives no bound uniform in both `Q` and `p`.

The construction of the measure proves:

1. integrality of (1.1) at ordinary good primes;
2. compatibility with torsion translation, Gauss--Manin, and Frobenius; and
3. the canonical meaning of every divided Bockstein row.

It does **not** prove:

1. linear independence of the component transforms (4.2);
2. unit content of their Wronskian; or
3. an aggregate bound for their Iwasawa zero orders.

Bernoulli irregularity and zeros of `p`-adic `L`-functions enter precisely
through these missing unit/Wronskian assertions.

## 5. Refined arithmetic target

### TARGET 5.1 (primitive Amice determinant bound)

For the two vertical primitive sheets and the step-six weight direction,
prove

\[
 \sum_{p\ \mathrm{good}}\operatorname{length}_p
 \operatorname{coker}(\operatorname{gr}B_{Q,p})\log p
 =o(n^2\log n),                                                    \tag{5.1}
\]

uniformly for the prime levels `Q` and weight windows used in Note 485.

This is exactly the aggregate higher-Bockstein residual.  It is stronger
than the existence of Katz's measure but narrower than a general bound on
all irregular Eisenstein values: only one primitive two-sheet Fitting
determinant and one step-six weight direction occur.

## 6. A first genuine cross-class residual

The checker `check-q5-higher-bockstein-smith.py` tests the 24-row level-five
vertical packet at `p=31,37,41,43,47` and starting weights `K=6,48`. Every
individual periodic class has profile `0,1,...,L_c-1`. Most full profiles are
their disjoint union, but `(p,K)=(41,48)` has profile `(0^20,1^3,2)` instead
of `(0^20,1^4)`. Hence `v_41(det B_41)=1`.

The other two sheet pairs have no residual at the same prime and weight, and
the vertical packet is square-free with good ordinary reduction. This is an
actual primitive-moment dependency, not a collision, supersingular factor,
or factorial-normalization artefact. The uniform target therefore cannot be
that `det B_p` is a unit at every ordinary prime; it must be the aggregate
bound of Target 5.1.
