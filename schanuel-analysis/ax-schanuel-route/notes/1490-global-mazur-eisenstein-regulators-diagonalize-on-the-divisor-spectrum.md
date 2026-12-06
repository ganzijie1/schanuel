# Global Mazur--Eisenstein regulators diagonalize on the divisor spectrum

## 1. Outcome

Notes 1484 and 1486 show that primewise Cartier channels either lose contact
or require `p` or `p^2` output channels.  The natural genuinely global
alternative is a Mazur regularization of an Eisenstein series.  One fixed
operator regularizes the Bernoulli constant term at every prime away from
its level, so it does not pay a separate channel for each prime.

This note gives an all-size exact audit.  The operator is indeed globally
integral, but its positive `q`-jet matrix diagonalizes on the elementary
divisor spectrum.  The regulator contributes only

\[
             (c-1)^{\lfloor m/c\rfloor}                 \tag{1.1}
\]

to an `m` by `m` determinant.  Everything else is the universal
Vandermonde interpolation determinant already present without the
regulator.  Appending the Bernoulli constant row can only decrease the
primitive maximal determinantal divisor.  Hence the simultaneous-prime
integrality of the constant term creates no new saturated Smith volume.

The same conclusion holds for any finite collection of pairwise coprime
Mazur regulators.  This is a new obstruction specific to global
Eisenstein regularization; it is neither the pure-weight telescoping of
Notes 378--379 nor the residue-channel density obstruction of Note 1486.

## 2. One global all-prime operator

For even `k>=2`, use the Hecke-normalized Eisenstein series

\[
 {\mathbb G}_k(q)=-{B_k\over2k}
             +\sum_{n\ge1}\sigma_{k-1}(n)q^n.           \tag{2.1}
\]

Fix an integer `c>=2` and put

\[
 {\cal R}_{c,k}{\mathbb G}_k
 = {\mathbb G}_k(q)-c^k{\mathbb G}_k(q^c).              \tag{2.2}
\]

This is a same-weight oldform operator at level `c`.  Its constant term is

\[
 r_{c,k}=-{(1-c^k)B_k\over2k}.                          \tag{2.3}
\]

The classical Mazur-measure integrality, equivalently the Kummer
congruences together with von Staudt--Clausen, gives

\[
                     r_{c,k}\in\mathbf Z[1/c].          \tag{2.4}
\]

Thus (2.2) simultaneously removes the Bernoulli denominator at every
prime `p` not dividing `c`.  There is one global algebraic operator, not a
family of `p`-dependent coordinates.

## 3. The exact `q`-jet matrix

Take weights `k=2,4,...,2m` and positive Fourier rows `q,...,q^m`.  Write

\[
 A^{(c)}_{n,j}=[q^n]{\cal R}_{c,2j}{\mathbb G}_{2j}.
                                                               \tag{3.1}
\]

Directly,

\[
 A^{(c)}_{n,j}=\sigma_{2j-1}(n)
 -\mathbf1_{c\mid n}c^{2j}\sigma_{2j-1}(n/c).           \tag{3.2}
\]

For `1<=d,n<=m`, define

\[
 Z_{n,d}=\mathbf1_{d\mid n},\qquad
 W_{d,d}=\begin{cases}1-c,&c\mid d,\\1,&c\nmid d,
 \end{cases}
 \qquad V_{d,j}=d^{2j-1}.                               \tag{3.3}
\]

Reindexing the second divisor sum in (3.2) gives the integral
factorization

\[
                       \boxed{A^{(c)}=ZWV}.             \tag{3.4}
\]

The divisor-incidence matrix `Z` is lower triangular with diagonal one.
The last matrix is the odd-power Vandermonde

\[
 \det V=\left(\prod_{d=1}^m d\right)
          \prod_{1\le a<b\le m}(b^2-a^2).              \tag{3.5}
\]

Consequently, for every `m,c`,

\[
 \boxed{
 |\det A^{(c)}|
 =|c-1|^{\lfloor m/c\rfloor}
   m!\prod_{a<b}(b^2-a^2).}                             \tag{3.6}
\]

This proves nonvanishing and the complete determinant ledger in all
weights.  In particular the first `m` positive `q` coefficients give full
rank, so a nonzero combination of the `m` weight columns can vanish through
at most `q^(m-1)`.  The exact contact ceiling is `m`.

## 4. Several simultaneous regulators

Let `C` be a finite set of pairwise coprime integers and apply

\[
            \prod_{c\in C}(1-c^kV_c).                  \tag{4.1}
\]

On the divisor spectral point `d`, (4.1) is diagonal with eigenvalue

\[
                  w_d=\prod_{\substack{c\in C\\c\mid d}}(1-c).   \tag{4.2}
\]

The same proof gives

\[
 |\det A^{(C)}|
 =m!\prod_{a<b}(b^2-a^2)
   \prod_{c\in C}|c-1|^{\lfloor m/c\rfloor}.           \tag{4.3}
\]

Hence even a genuinely multi-level, simultaneous-prime regulator remains
one diagonal operator on the divisor lattice.  Its finite factor is its
own determinant; after putting the archimedean and finite norms on that
same determinant line, it is product-formula neutral.

If every `2<=c<=m` is used once, the largest possible new logarithmic
factor allowed by (4.3) is

\[
 \sum_{c=2}^m\left\lfloor{m\over c}\right\rfloor\log(c-1)
             =O\bigl(m(\log m)^2\bigr).                 \tag{4.4}
\]

This is already smaller than the universal interpolation volume below.
Repeating regulators can enlarge (4.3), but repeats exactly repeat the
same diagonal determinant and its archimedean norm; they do not create a
new primitive quotient.

## 5. The Bernoulli row cannot add primitive Smith content

Append the constant row

\[
                 (r_{c,2},r_{c,4},\ldots,r_{c,2m})      \tag{5.1}
\]

to `A^(c)`.  By (2.4), multiplying this row by a power supported on the
primes dividing `c` makes the augmented matrix integral and changes
nothing over `Z[1/c]`.

Let `Delta_m` be the maximal determinantal divisor of this `(m+1)` by `m`
matrix.  One of its maximal minors is exactly `det A^(c)`.  Therefore

\[
                         \boxed{\Delta_m\mid\det A^{(c)}}           \tag{5.2}
\]

over `Z[1/c]`.  Adding the globally regularized Bernoulli row can reduce
the Fitting content, but can never increase it.  Any large Bernoulli
numerator seen in a selected minor is consequently not a primitive lattice
cofactor: saturation takes the gcd with the positive-jet minor (3.6).

This is the strict no-go.  It applies to every determinant construction
which retains the full first `m` positive `q`-jet block and then adds
Eisenstein constant/regulator rows.  Omitting positive rows can expose a
Bernoulli minor, but then it changes the contact problem and loses the
saturated certificate (5.2); its numerator height must be paid separately.

## 6. Smith, height, and contact ledgers

### Smith ledger

The regulator-dependent part of the full positive-jet determinant is only
the fixed-support factor (1.1), or its product (4.3).  All remaining primes
come from the universal nodes `1^2,...,m^2`.  They are present even when
`c>m`, where the regulator acts trivially on the displayed jet window.
The Bernoulli row supplies no additional maximal Fitting divisor by (5.2).

### Height ledger

Equation (3.5) gives

\[
 \log|\det V|
 =\sum_d\log d+\sum_{a<b}\log(b-a)+\sum_{a<b}\log(b+a)
 =m^2\log m+O(m^2).                                    \tag{6.1}
\]

For fixed `c`, (3.2) gives

\[
 \log\max_{n,j}|A^{(c)}_{n,j}|=O(m\log m),             \tag{6.2}
\]

so the `m`-column Hadamard height is also `O(m^2 log m)`.
The apparent many-prime determinant is therefore exactly the ordinary
interpolation-scale volume, not an adelic surplus beyond coefficient
height.  The new regulator term has only `O(m)` logarithmic size for fixed
`c`.

### Contact ledger

Invertibility of (3.6) gives exactly one `q`-jet condition per weight.
There is no hidden multiplicity amplification: `m` weights buy contact
`m`, while their coefficient/determinant height is already of order
`m^2 log m`.  Reaching a quadratic restricted-jet window would require
`m~D^2`, at which point the Eisenstein interpolation height is far above
the `O(D^2)` gate of Note 1478.

## 7. Consequence for the Ax--Schanuel route

Mazur regularization is the right kind of globality: it handles every
prime away from one finite level without separate Cartier channels.  The
failure occurs later and is now exact.  On positive jets it is diagonally
spectral, its determinant is already charged by its own metric, and its
Bernoulli constant row disappears from the primitive maximal Fitting
content.

Thus a viable global arithmetic operator cannot be a finite product of
ordinary Eisenstein oldform regulators.  It must mix divisor spectral
points non-diagonally and place the ordered Kummer exterior seed in a new
successive quotient.  Rankin--Selberg convolution or a trace-dual
Eisenstein extension could in principle do this; a scalar Euler depletion
or Mazur measure cannot.

## 8. Reproducibility

Run

```text
python tools/check-global-mazur-eisenstein-regulator.py
```

The checker verifies (3.4)--(3.6), exact Smith forms and augmented maximal
determinantal divisors through `m=8` for `c=2,3,6`, simultaneous regulator
factorizations for three regulator sets, Mazur denominator support, and the
closed determinant identities through `m=40`.
