# The Bessel--Toeplitz spectral kernel

## 1. Exact generating series of the coefficient matrix

For a source basis vector `(i,j,a,b)`, the rational matrix generator used in
notes 80 and 96 is

```text
F_(i,j,a,b)(t,z)
 =z^(i-j)(1+t)^(i+j)(exp(tz)-1)^a(exp(t/z)-1)^b.   (1.1)
```

Indeed, the coefficient of `t^q z^n` in (1.1) is

```text
sum binom(i+j,r)
    a! S(p,a)/p! * b! S(s,b)/s!,                 (1.2)
```

over `r+p+s=q` and `n=i-j+p-s`, exactly the entry formula implemented in
`tools/analyze-logproduct-anchor-base-locus.py`.

Apply the invertible finite binomial transforms

```text
(exp(tz)-1)^a=sum_(k=0)^a (-1)^(a-k) binom(a,k) exp(ktz),
(exp(t/z)-1)^b=sum_(l=0)^b (-1)^(b-l) binom(b,l) exp(lt/z).
                                                               (1.3)
```

Thus the spectral core of the whole matrix consists of

```text
exp(t(kz+l/z)),       0<=k,l<=2L.                 (1.4)
```

The remaining factor is the finite confluence operator
`z^(i-j)(1+t)^(i+j)`.

## 2. Bessel and random-walk form

For `k,l>0`, the classical Bessel generating identity gives

```text
[z^n] exp(t(kz+l/z))
 =(k/l)^(n/2) I_n(2t sqrt(kl)).                  (2.1)
```

For `l=0` or `k=0`, (2.1) degenerates to the one-sided Poisson kernels
`(kt)^n/n!` or `(lt)^(-n)/(-n)!`.  Hence (1.4) is the heat kernel of a
continuous-time nearest-neighbor walk on `Z`, with right and left jump rates
`k` and `l`.  The angular operator `H=z partial_z` is the position spectral
operator.

The factor `(1+t)^(i+j)` adds at most `2L` marked holding steps, while
`z^(i-j)` translates the initial or final position.  Therefore the entire
finite source is a confluent, translated family of Bessel heat kernels.

### THEOREM 2.1 -- MOTZKIN COEFFICIENT FORMULA

Put `d=i+j` and `m=n-i+j`.  The coefficient of `t^q z^n` in

```text
z^(i-j)(1+t)^d exp(t(kz+l/z))                     (2.2)
```

is

```text
sum_(0<=h<=min(d,q)) binom(d,h) k^r l^s/(r!s!),  (2.3)
r=(q-h+m)/2,       s=(q-h-m)/2,                  (2.4)
```

where a summand is omitted unless `r,s` are nonnegative integers.
For `k,l>=0` every surviving summand is nonnegative.

### Proof

Choose `h` powers of `t` from `(1+t)^d`, `r` right jumps from
`exp(ktz)`, and `s` left jumps from `exp(lt/z)`.  The radial and angular
conditions are `h+r+s=q` and `i-j+r-s=n`; solving them gives (2.4).

This formula also explains why neither `n` nor `q+n` parity grades all old
layers: changing the number of marked holding steps changes walk parity.
The parity split observed in note 96 is a terminal associated-graded effect.

## 3. Imported total positivity

Schoenberg--Edrei theory implies that the two-sided Toeplitz sequence with
Laurent generating function

```text
exp(alpha z+beta/z),       alpha,beta>=0,          (3.1)
```

is totally nonnegative.  Buchstaber--Glutsyuk prove strict total positivity
for matrices `(I_(n_j)(x_i))` with increasing positive arguments and
increasing nonnegative integer indices.  These results place (2.1) inside
classical oscillation and variation-diminishing spectral theory.

They do not directly prove note 96.  The terminal map is a Taylor confluence
at `t=0`, its columns also contain holding-step derivatives, and it is first
restricted to the kernel of all lower Taylor layers.  Positivity at fixed
`t>0` alone does not identify that Schur complement.

## 4. Exact remaining interface

### TARGET CONFLUENT-BESSEL-NETWORK

Construct a planar-network or Cauchy--Binet factorization of the transformed
coefficient matrix such that:

1. its path weights are the right, left, and holding weights in Section 2;
2. the Veronese parity and Koszul boundary-depth filtration label its sources
   and sinks;
3. the last nonsaturated minor is the first nonzero Taylor coefficient of a
   Lindstrom--Gessel--Viennot determinant;
4. an admissible nonintersecting path family exists for the Krawtchouk quota
   comb of note 99 for every `L`.

Then that leading coefficient is a sum of positive monomials and cannot
vanish.  It proves `PARITY-SPLIT-TERMINAL-WRONSKIAN`, hence finite-source
saturation, without requiring a closed formula for the huge rational
determinants observed in note 96.  Note 100 proves that the pointed anchor
requires an additional signed Krylov-covariance argument; it does not follow
from the unsigned path sum alone.

Concretely, let `S_<` contain, at every `q<T_L`, all central-interval rows
from note 94.  Its cardinality is `G_L(T_L)`.  At order `T_L`, append the
parity-adapted comb from note 99, whose even and odd cardinalities are
computed by the Krawtchouk trace formula.  The network target is precisely
to show that the corresponding `M^2` by `M^2` minor is the positive path sum
in item 3.  Consecutive windows happen to suffice for `1<=L<=4`, but note 99
proves that none can suffice for `L=6`.

## 5. Relation to Mahler perfectness

Over `Q(z)`, the frequencies `kz+l/z` in (1.4) are distinct except for
identical pairs `(k,l)`.  Mahler's perfectness of distinct exponentials thus
controls ordinary one-variable Hermite--Pade dependence in `t`.  It is too
coarse by itself because treating `z` as a scalar discards the angular
coefficient equations that yield the sharp quadratic terminal order.

The Bessel--Toeplitz reformulation retains those angular equations.  It is
therefore the appropriate two-sided refinement of the Mahler route, not a
separate analogy.
