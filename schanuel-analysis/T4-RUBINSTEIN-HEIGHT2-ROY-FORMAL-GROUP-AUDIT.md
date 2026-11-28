# Rubinstein height-two formal-group versus the Roy orbit

Date: 2026-11-28

## 0. Verdict

Rubinstein's height-two mechanism is genuine, but it does not attach
integrally to the present Roy object

```text
P(Z,W),
S_u P(Z,W)=P(Z+u,2W),
L_infinity=partial_Z+(log_R 2) W partial_W.
```

At a prime `p`, the honest local group behind a nonzero `W`-coordinate is
the formal multiplicative group.  It has height one.  After killing the
Teichmuller part of `2`, an iterate of `S_u` is a translation on an additive
torsor times an automorphism of this height-one group.  Height one cancels
the linear part of the factorial valuation and gives no Rubinstein linear
surplus.

There is a precise height-two *rational coordinate analogy*.  For the Honda
logarithm

```text
ell_2(T)=sum_(e>=0) T^(p^(2e))/p^e,
g_2=ell_2^(-1),
h_c(W)=g_2(cW),
```

one has over `Q_p`

```text
h_c(2W)=[2]_(H_2)(h_c(W)).                         (0.1)
```

But if `c` is a unit, the coefficient of `W^(p^2)` in `h_c` is
`-c^(p^2)/p`, so `h_c` is not an integral change of coordinate.  In fact it
is the unique possible rational conjugacy with tangent `c`.  At `p=2` there
is the sharper reduction obstruction

```text
h(2W) mod 2 = 0,
[2]_(H_2)(h(W)) mod 2 = unit * h(W)^4 != 0.         (0.2)
```

Thus no strict integral coordinate can turn Roy dilation into a height-two
`[2]` map.  A display, prism, or divided-power envelope can record the
denominators, but cannot remove them: on the `N`-jet it must enlarge the
lattice by at least the Honda denominator filtration.  That is a changed
lattice, not a free same-object gain.

The distinction between the two logarithms is also essential.  `log_R 2`
in `L_infinity` is a real transcendental number.  For odd `p`, the local
quantity is

```text
lambda_p=log_p(2/omega_p(2)) in p Z_p,
```

and at `p=2`, `2` is not a unit in the domain of the usual formal
logarithm.  No step below identifies `log_R 2` with `lambda_p`.

Consequently the height-two construction does not close the current
`18/5` inverse-height gap.  Its safe output is a finite-jet denominator
filtration and, at best, a finite-quotient congruence language.  It does not
prove that a Roy-selected short polynomial hits the required congruence
class, and it supplies no integral map to the analytic `U=log_R 2`
determinant line.

```text
RUBINSTEIN_HEIGHT2_LOGARITHM_MECHANISM:              VERIFIED
ROY_TRUE_LOCAL_FORMAL_GROUP:                         G_a_TORSOR_X_G_m
ROY_MULTIPLICATIVE_HEIGHT_AT_ODD_P:                  ONE
RATIONAL_HONDA_HEIGHT2_CONJUGACY:                    CONSTRUCTED
INTEGRAL_HONDA_HEIGHT2_CONJUGACY:                    IMPOSSIBLE
P2_REDUCTION_OBSTRUCTION:                            PROVED
Z_TRANSLATION_IS_FORMAL_ENDOMORPHISM:                FALSE
REAL_LOG2_EQUALS_PADIC_LOG2:                         FALSE
HEIGHT2_ORDINARY_DERIVATIVE_GAIN:                    n*p/(p^2-1)+O(log_p n)
HEIGHT1_ORDINARY_DERIVATIVE_LINEAR_GAIN:             ZERO
DIVIDED_DERIVATIVE_RETAINS_FACTORIAL_GAIN:            FALSE
PD_DISPLAY_REMOVES_HONDA_DENOMINATOR_COST:            FALSE
SAME_OBJECT_HEIGHT2_ROY_REALIZATION:                  FALSE
FINITE_QUOTIENT_COORDINATE_FILTER:                   AVAILABLE
FINITE_QUOTIENT_ROY_SHORT_BODY_SURJECTIVITY:          OPEN
CURRENT_18_OVER_5_GAP_CLOSED:                         FALSE
SCHANUEL_PROVED:                                      FALSE
```

## 1. What Rubinstein's local lemma actually gives

Section III.5 of Rubinstein v2 uses the height-two logarithm

```text
L_y(X)=sum_(e>=0) p^(-e) X_(pi^e(y))^(p^(2e)).       (1.1)
```

Its inverse `g` satisfies the coefficient bound

```text
v_p([X^nu]g_y) >= -(|nu|-1)/(p^2-1).                (1.2)
```

For one variable, if `U(T)` is integral and has zero constant term, the
same weight estimate gives

```text
v_p(n! [X^n] U(g_2(X)))
 >= v_p(n!)-(n-1)/(p^2-1)                            (1.3)
 = (n-s_p(n))/(p-1)-(n-1)/(p^2-1).
```

The linear part is therefore

```text
n*(1/(p-1)-1/(p^2-1)) = n*p/(p^2-1).                (1.4)
```

At the first Honda degree `n=p^2`, the coefficient of `g_2` is `-1/p`,
and (1.3) is exact for `U(T)=T`:

```text
v_p((p^2)!/p)=p.                                     (1.5)
```

This is the Hurwitz divisibility mechanism: an ordinary derivative supplies
`n!`, while height two charges only about `n/(p^2-1)` in formal-coordinate
denominators.  It depends on integrality in the height-two coordinate.  The
Rubinstein guide itself labels this integrality as hypothesis (B) for the
general theta kernels; it proves it for the lemniscate example, not for an
arbitrary analytic function.

For a height-`h` Honda logarithm, the analogous cost is
`(n-1)/(p^h-1)`.  At height one this has the same linear coefficient as
`v_p(n!)`:

```text
v_p(n!)-(n-1)/(p-1)=O(log_p n).                      (1.6)
```

At `n=p`, the model coefficient `-1/p` gives valuation zero after applying
the ordinary derivative.  This is the exact minimal height-one warning.

If one uses the divided derivative `D^n/n!`, the factorial in (1.3) is
removed and the estimate is instead a denominator loss
`-(n-1)/(p^2-1)`.  Hence the Honda surplus cannot be counted in addition to
the already-owned factorial endpoint.

## 2. The honest local realization of the Roy orbit

Fix an odd prime `p`.  Write

```text
2=omega_p(2) <2>,       <2> in 1+p Z_p,
d=ord(omega_p(2)),      lambda_p=log_p(<2>).
```

On a completion at a nonzero point of the torus, the `W` direction is
`G_m-hat`.  The `d`th orbit step multiplies by

```text
2^d=exp_p(d lambda_p).
```

If `u` is independently supplied as an element of `Q_p`, then `S_u^d` is
the time-`d` map of

```text
delta_(u,p)=u partial_Z+lambda_p W partial_W.         (2.1)
```

This is an exact local statement.  It does not apply with `u=log_R 2`
unless an additional, noncanonical specialization is introduced.  For the
production analytic operator, the exact commutation identity is merely

```text
S_u L_infinity = L_infinity S_u,                     (2.2)
```

which follows because translation commutes with `partial_Z` and dilation
commutes with `W partial_W`.

The additive move `Z -> Z+u` is a torsor translation.  A formal-group
endomorphism must fix the identity, so it is not an endomorphism of the
completion at `Z=0` unless `u=0`.  It can be regarded as an isomorphism
between completions at different base points; in their centered coordinates
it is the identity and creates no formal height.

The product `G_a-torsor x G_m-hat` is therefore the genuine local object.
Its only finite-height factor is height one.

## 3. The unique rational height-two conjugacy and its obstruction

Let `H_2` be the one-dimensional Honda height-two formal group over `Z_p`,
with logarithm `ell_2` over `Q_p`.  Suppose a rational series `h(W)` with
`h(0)=0`, `h'(0)=c != 0` satisfies

```text
h(2W)=[2]_(H_2)(h(W)).                               (3.1)
```

Apply `ell_2` and put `k=ell_2 o h`.  Then

```text
k(2W)=2k(W).
```

For every `n>1`, the coefficient equation is
`(2^n-2)k_n=0`; hence `k=cW` and

```text
h(W)=g_2(cW).                                        (3.2)
```

Since

```text
g_2(T)=T-T^(p^2)/p+O(T^(2p^2-1),T^(p^4)),           (3.3)
```

an integral strict coordinate (`c` a unit) is impossible.  This is not a
failure of one guessed coordinate: (3.2) proves uniqueness.

At `p=2`, reduction gives an even shorter contradiction.  Dilation by two
reduces to the zero series, whereas the height-two 2-series starts with a
unit times `T^4`.  Integral coordinate conjugacy preserves the first
nonzero degree of the reduction, so the two maps cannot be conjugate.

For odd `p`, the same obstruction is visible in (3.3).  Taking `c` divisible
by `p` makes the first bad coefficient integral, but `h'(0)` is then a
nonunit: this is an isogeny-like finite-index embedding, not a change of
formal coordinate.

## 4. Displays, prisms, and divided powers

A display or a prismatic/Nygaard filtration can package the Honda Frobenius
and the denominators of `ell_2`.  A divided-power basis can similarly make
ordinary derivatives integral.  These are useful bookkeeping devices, but
they do not change the obstruction above.

On truncated degree `N`, the coefficient bound (1.2) leads to the explicit
Honda denominator lattice

```text
J_N^(H2)=direct_sum_(n=1)^N
         p^(-ceil((n-1)/(p^2-1))) Z_p * W^n.         (4.1)
```

It contains the image of the integral Honda coordinate with the guaranteed
weight bound.  Relative to the ordinary jet lattice, its index exponent is

```text
C_p(N)=sum_(n=1)^N ceil((n-1)/(p^2-1)).              (4.2)
```

Any integral realization obtained by enlarging the target lattice must
record such index terms (or prove a sharper function-specific lattice).
Calling (4.1) a display or a PD envelope does not make its index disappear.
The coefficient `-1/p` at degree `p^2` already forces `C_p(p^2)>=1`.

For the actual Roy polynomial, substitution into a Honda coordinate also
changes the function:

```text
P(Z,W)  ->  P(Z,ell_2(T))    or    P(Z,g_2(T)).       (4.3)
```

Roy smallness is proved at complex orbit points of the left-hand object.
There is presently no same-object comparison transferring it to (4.3), no
archimedean norm identity, and no map from (4.1) to the full GESD determinant
line.  Thus the local valuation in (1.3) cannot be subtracted from the
`18/5` global inverse exponent.

## 5. Finite quotients: what survives

The valid residue-level tool is modest.  One may retain the ordinary
coefficient jet lattice, its Hasse/PD filtration, and the exact action

```text
Z^i W^j |-> (Z+u)^i 2^j W^j                         (5.1)
```

modulo `p^r`.  At odd `p` this combines with the height-one torus coordinate
and the finite Teichmuller orbit.  At `p=2`, (5.1) supplies a descending
valuation filtration in `j`; it is not an automorphism and not a height-two
Frobenius.

Such finite quotients may be used to *state* a desired Smith-mark residue
class and to test a proposed packet.  They do not imply that the Roy short
body maps onto that quotient.  Proving the required affine-coset hit remains
the separate inhomogeneous selection problem identified in the selected
`P_N` audit.

## 6. Decision for the Schanuel assembly

The Rubinstein paradigm contributes two rigorous design rules:

1. A derivative gain is meaningful only after an integral-coordinate
   theorem for the same arithmetic function.
2. The factorial gain and the formal-logarithm denominator must be entered
   in one ledger; ordinary versus divided derivatives cannot own the same
   factorial twice.

For the present Roy object, the required height-two integral-coordinate
theorem is false.  The correct local group has height one, while the
height-two Honda replacement changes both the lattice and the function.
Therefore this route currently offers a finite congruence/filtering tool,
not a closure of the analytic height gap.

## Sources

- Michael Rubinstein (commissioned exposition), [The Alpoege-Claude proof
  of the Riemann hypothesis explained for the Riemann zeta function, v2](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf),
  especially Part I section I.3 and Part III section III.5, Lemma 1,
  Proposition 5, and section III.12.  The guide explicitly marks the general
  theta-kernel integrality input as conditional.
- J. Lubin and J. Tate, *Formal complex multiplication in local fields*
  (1965), and T. Honda, *On the theory of commutative formal groups* (1970),
  as cited in Rubinstein v2 for the height-two logarithm.
