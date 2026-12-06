# Degree-unisolvent Grassmannian escape costs at least quadratic-logarithmic height

Status: NO-GO for the degree-unisolvent option of Note 982 under an
`o(r^2)` logarithmic-height budget; THEOREM for the counting obstruction;
EXPLICIT CONSTRUCTION above that budget.

## 1. Parameters and the Evertse--Ferretti degree

Put

    Y_r = Gr(k,r),       k=floor(r/2),
    n   = dim(Y_r)=k(r-k),
    N   = binom(r,k),
    D   = deg(Y_r)

in the Pluecker embedding `Y_r subset P^(N-1)`.  Evertse--Ferretti,
Theorem 2.1 in arXiv:math/0408381, gives exceptional homogeneous
polynomials of degree at most

    B_2 = (4n+3)D/delta.                                    (1.1)

Here `delta>0` is the fixed Subspace-Theorem saving.  Formula (1.1) is
the quantity denoted `B_2` in their (2.10); their proof obtains an
integer Veronese degree `m <= (4n+3)D/delta` in (3.14).

The hook formula for a `k by (r-k)` rectangle gives

              n!
    D = ------------------------------ .                    (1.2)
        product_(a=0)^(k-1) product_(b=0)^(r-k-1) (a+b+1)

For balanced `k`,

    n=(1/4+o(1))r^2,
    sum_(a,b) log(a+b+1)=n log r+O(r^2),
    log(n!)=2n log r+O(r^2).

Consequently

    log D  = (1/4+o(1))r^2 log r,                            (1.3)
    log B_2= (1/4+o(1))r^2 log r                             (1.4)

for fixed `delta` (and the conclusion only worsens if `delta` decreases).
Thus the published degree bound is already
`exp(Theta(r^2 log r))`.

## 2. The minimum number of unisolvent points

Let `L=O_Y(1)`.  The Pluecker embedding is projectively normal, so its
degree-`B` ambient polynomials surject onto `H^0(Y_r,L^B)`.  A finite set
`P subset Y_r(Q)` avoids containment in every hypersurface of degree at
most `B` only if the evaluation map

    H^0(Y_r,L^B) --> functions(P,Q)                          (2.1)

is injective.  Hence necessarily

    |P| >= h_r(B):=dim H^0(Y_r,L^B).                         (2.2)

Borel--Weil/Weyl's dimension formula gives the exact value

    h_r(B) = product_(a=0)^(k-1) product_(b=1)^(r-k)
             (B+a+b)/(a+b).                                 (2.3)

At `B=B_2`, equations (1.3)--(2.3) imply

    log h_r(B_2)
      = n log B_2 - n log r + O(r^2)
      = (1/16+o(1))r^4 log r.                               (2.4)

So a degree-`B_2` unisolvent packet requires

    exp((1/16+o(1))r^4 log r)                               (2.5)

distinct points.  In particular the `binom(r,k)=exp(O(r))`
coordinate-plane packet of Note 979 misses the required logarithmic
cardinality by order `r^4 log r` versus order `r`.

## 3. All rational points of height `o(r^2)` are still insufficient

Use absolute logarithmic Pluecker height.  Write a rational Pluecker
point in primitive integer coordinates and let

    H(P)=max_I |p_I|,       h(P)=log H(P).

There are `N` standard Pluecker charts.  On a chart `p_I != 0`, a
`k`-plane is uniquely determined by the `n=k(r-k)` one-swap ratios that
are the entries of its graph matrix.  If `H(P)<=H`, each such ratio is
a quotient of two integers of absolute value at most `H`.  Therefore the
elementary bound

    #{P in Y_r(Q): H(P)<=H} <= N(3H^2)^n                  (3.1)

holds.  No rational-point asymptotic or Manin conjecture is being used.

If every point in a packet has logarithmic height `h_r=o(r^2)`, then

    log |P| <= log N+n log 3+2n h_r=o(r^4).                 (3.2)

This contradicts the necessary lower bound (2.4), which is
`Theta(r^4 log r)`.  Thus:

> No packet of rational flags or graph matrices whose Pluecker heights
> are uniformly `o(r^2)` can be degree-unisolvent for the published
> Evertse--Ferretti exceptional degree on `Gr(floor(r/2),r)`.

The same comparison shows, with deliberately non-sharp constants, that
mere point counting already forces some point to have height

    h(P) >= (1/2+o(1)) log B_2
         = (1/8+o(1))r^2 log r.                             (3.3)

Hence the first possible height scale is `Omega(r^2 log r)`, strictly
above the `o(r^2)` transition-height budget of Notes 978--979.

## 4. An explicit packet exists, but far above the budget

The obstruction is quantitative, not existential.  On the big cell
write a plane as the row span of

    [ I_k | A ],       A in Mat_(k,r-k).

For `B>=1`, take every matrix whose entries lie in
`{0,1,...,B}`.  A degree-`B` homogeneous polynomial in Pluecker
coordinates restricts to a polynomial in the `n` entries of `A` of
degree at most `B` in each individual entry, because every minor is
multilinear.  If it vanishes on the full `(B+1)^n` grid, repeated
one-variable interpolation says it vanishes on the whole big cell and
therefore on `Y_r`.  This grid is degree-`B` unisolvent.

For `B=B_2` it has

    log |P_grid|=n log(B_2+1)=Theta(r^4 log r),              (4.1)

and its minors satisfy

    H(P) <= k! B_2^k,
    h(P) <= log(k!)+k log B_2=Theta(r^3 log r).              (4.2)

This supplies a completely explicit escape packet, but its point height
is much larger than even the counting lower bound (3.3), and vastly
larger than `o(r^2)`.

## 5. Consequence for the route

Degree-unisolvent escape cannot be inserted into the current quadratic
Pad\'e ledger while retaining the residual `o(r^2)` height regime.  A
viable repair must instead do at least one of the following:

1. replace the general Evertse--Ferretti degree bound by a special
   low-degree description of the actual exceptional set;
2. prove that the relevant exceptional polynomial belongs to a much
   smaller representation-theoretic subspace than all of
   `H^0(Y_r,O(B_2))`;
3. produce a positive-dimensional algebraic small-point family so that
   Zariski density, rather than finite interpolation, supplies escape;
4. return to a genuinely fixed linear theorem, where linear spanning is
   sufficient.

Passing to a flag or incidence variety does not by itself cure this
count: the full-space unisolvence requirement only acquires more section
directions.  Any improvement from flags must come from extra structure
of the *particular* exceptional equations, not from their ambient degree
bound alone.

Primary source: J.-H. Evertse and R. G. Ferretti, *A generalization of
the Subspace Theorem with polynomials of higher degree*,
https://arxiv.org/abs/math/0408381.
