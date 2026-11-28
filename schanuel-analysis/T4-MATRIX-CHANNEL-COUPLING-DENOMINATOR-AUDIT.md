# Matrix channel coupling versus the factorial denominator

Date: 2026-11-28

## 0. Verdict

Let

```text
delta=partial_Z+X partial_X,
E_(r-1)(Z)=sum_(j=0)^(r-1) Z^j/j!,
M_r(Z,X)=X-E_(r-1)(Z),
O_r=M_r delta^r.                                    (0.1)
```

This is a real improvement over the scalar `M(X)delta^r` no-go.

1. `M_r(z,exp z)` has exact order `r`, so

   ```text
   O_r:F_T -> F_T.                                  (0.2)
   ```

2. Its spectral degree is only one.  On a term divisible by `Z^k`, the
   `X partial_Z^r` branch produces a nonzero `Z^(k-r)X` term for `k>=r`.
   Thus it can lower `r` additive channels at once.
3. It uses additive degree `r-1`.  Consequently it is a literal finite-box
   map only after reserving `r-1` upper additive layers and one terminal
   spectral block:

   ```text
   O_r:F_T(m-r+1,W-1) -> F_T(m,W).                  (0.3)
   ```

The obstruction moves from spectral degree to arithmetic height.  The exact
common denominator of `M_r` is `(r-1)!`.  More importantly, the literal jet
kernel does not uniformly absorb this denominator.  Under

```text
W<p<r<T,  p>r/2,  (m-r+1)(W-1)>T,                  (0.4)
```

there is an integral vector `P_p` in the source kernel of (0.3) such that
`O_r(P_p)` has negative `p`-adic valuation.  Hence the denominator of the
restricted lattice homomorphism is divisible by every prime
`p in (r/2,r)` satisfying `p>W`.  For `W=o(r)` the prime number theorem gives

```text
log den(O_r | F_T integral)>=Theta(r).              (0.5)
```

At the currently possible missing-channel depth

```text
r=N^(23/20+o(1)),                                   (0.6)
```

even (0.5) is supercritical relative to the allowed `o(N)` logarithmic
loss.  Clearing the visible denominator directly costs
`log((r-1)!)=Theta(r log r)`, which is worse.

Thus `O_r` is a valid low-spectral-degree matrix-channel candidate, but it
does not give a uniformly low-height integral Toeplitz packet at the active
depth.  The lower bound applies to a uniform lattice map or to an arbitrary
short spanning packet.  It does not rule out selecting a special congruence
subpacket on which the output has exceptional factorial content; proving
that such a subpacket still has full truncated Toeplitz rank is a new open
condition.

```text
TRUNCATED_EXPONENTIAL_MULTIPLIER_ORDER_R:            PROVED
O_R_PRESERVES_LITERAL_F_T:                          PROVED
O_R_SPECTRAL_DEGREE:                                1
O_R_LOWERS_R_ADDITIVE_CHANNELS:                     PROVED
O_R_FINITE_BOX_SOURCE:                              F_T(m-r+1,W-1)
M_R_EXACT_COMMON_DENOMINATOR:                       (r-1)!
LITERAL_KERNEL_UNIFORMLY_ABSORBS_FACTORIAL:         FALSE
RESTRICTED_OPERATOR_DENOMINATOR_LOG_LOWER_BOUND:    Theta(r)
SPECTRAL_MONOMIAL_CONTACT_DENOMINATOR_TRADEOFF:     PROVED
SUBCRITICAL_DENOMINATOR_WITH_Q_LE_GLOBAL_WIDTH:     FALSE
ACTIVE_R_EQUALS_N_23_OVER_20_IS_SUBCRITICAL:        FALSE
SPECIAL_CONGRUENCE_SHORT_PACKET_TOEPLITZ_RANK:      OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Exact analytic action

For a coefficient polynomial `P`, put `f(z)=P(z,exp z)`.  The total
derivation satisfies

```text
(delta P)(z,exp z)=f'(z).                            (1.1)
```

Taylor's formula gives

```text
M_r(z,exp z)
 =exp z-sum_(j<r)z^j/j!
 =z^r/r!+O(z^(r+1)).                                (1.2)
```

If `ord_0 f>=T`, then `ord_0 f^(r)>=T-r`; multiplying by (1.2) proves
(0.2).  No asymptotic estimate or change of lattice is used here.

For a monomial `Z^k X^b`, the all-`partial_Z` branch of `delta^r` is

```text
(k)_r Z^(k-r)X^b.                                   (1.3)
```

The `X` term of `M_r` moves it to spectral degree `b+1`; none of the
truncated-exponential terms has that spectral degree.  Therefore (1.3)
cannot cancel, proving the `r`-channel lowering assertion whenever `k>=r`.

The operator `delta` does not increase either polynomial degree.  Multiplying
by `M_r` increases additive degree by at most `r-1` and spectral degree by
at most one.  This proves the finite-box typing (0.3).  Applying `O_r` to the
whole box `F_T(m,W)` and silently dropping overflow would not preserve
origin order and is invalid.

## 2. The visible factorial denominator

The rational coefficients of `M_r` are

```text
1, -1/0!, -1/1!, ..., -1/(r-1)!.
```

Their exact common denominator is `(r-1)!`, because the last coefficient
already has that reduced denominator.  Thus

```text
(r-1)! M_r
 =(r-1)!X-sum_(j<r)(r-1)!/j! Z^j                 (2.1)
```

is integral.  The derivation `delta^r` has an integral coefficient matrix on
ordinary monomials, so (2.1) gives a uniform integral realization.  Stirling
gives its raw logarithmic price `Theta(r log r)`.

The only possible escape is content: perhaps every vector in the literal
integral kernel is sent by (2.1) to a vector divisible by most of `(r-1)!`.
The next section excludes such a uniform cancellation prime by prime.

## 3. A finite-window denominator witness for every middle prime

Fix a prime satisfying (0.4), and work in the source rectangle

```text
0<=i<m-r+1, 0<=b<W-1.                               (3.1)
```

Choose a full-rank `T`-column basis of its literal jet matrix whose
determinant has minimum `p`-adic valuation.  There are fewer than `T`
columns at spectral node zero, while the rectangle has positive kernel rank.
Hence one may choose a positive-node nonbasis column `e=(a,b)`, `1<=b<W-1`.
Its primitive fundamental circuit `P_p` satisfies

```text
P_p[e] not congruent to 0 mod p.                    (3.2)
```

This is the standard minimum-valuation fundamental-circuit lemma; importantly,
`P_p` is an actual integral vector of the characteristic-zero kernel, not a
possibly spurious mod-`p` kernel vector.

Put `D_r=(r-1)!`.  Since `p in (r/2,r)`, `v_p(D_r)=1`.  Modulo `p`, the
integral numerator `D_r M_r` is a nonzero polynomial supported in additive
degrees `p,...,r-1`; its leading coefficient at `Z^(r-1)` is

```text
-D_r/(r-1)!=-1.                                    (3.3)
```

Also, in characteristic `p`, the commuting derivations give

```text
delta^p=(partial_Z)^p+(X partial_X)^p=X partial_X,  (3.4)
```

on ordinary polynomials: `(partial_Z)^p=0` and `b^p=b`.  Therefore
`delta^r=delta^(r-p)X partial_X`.  On the highest additive slice of the
positive-node part of `P_p`, the all-`X partial_X` branch is diagonal with
eigenvalue `b^(r-p+1)`, which is nonzero because `0<b<W<p`.  Thus

```text
delta^r P_p !=0 mod p.                              (3.5)
```

Multiplication by the nonzero polynomial `D_rM_r mod p` cannot kill (3.5)
in the untruncated target polynomial ring.  The reserved additive and
spectral layers in (0.3) ensure that this is exactly the finite target box,
not an appeal to an infinite overflow term.  Hence

```text
D_r O_r(P_p) !=0 mod p.                             (3.6)
```

Because `v_p(D_r)=1`, equation (3.6) says precisely that `O_r(P_p)` is not
`p`-integral.  Every such `p` divides the common denominator of the
restricted operator.

When `W=o(r)`, all sufficiently large primes in `(r/2,r)` satisfy `p>W`.
The prime number theorem in dyadic intervals gives

```text
sum_(r/2<p<r) log p=Theta(r),                       (3.7)
```

which proves (0.5).  This argument only claims a common-denominator lower
bound: the witness `P_p` may depend on `p`.

## 4. Why projective scaling does not yet rescue the packet

For one rational vector, clearing a denominator and then dividing by its
integer content can sometimes be cheap.  The theorem above does not deny
that possibility.  It proves that there is no single integral normalization
of `O_r` on the whole literal source lattice with logarithmic cost `o(r)`.

To use `O_r` in the short-packet Toeplitz argument one would therefore need
all of the following additional statements:

1. select a rationally sufficient short subspace on which the exceptional
   factorial content is simultaneous rather than prime-dependent;
2. retain full truncated Toeplitz rank after restricting to that congruence
   subspace;
3. cover both finite boundaries in (0.3);
4. show that primitive normalization of every selected output costs `o(N)`.

Ordinary kernel saturation proves none of these.  Minimum-valuation circuits
instead show that every middle prime has a literal direction on which the
desired cancellation fails.

## 5. Trading the denominator for spectral degree is exponentially costly

One may try to replace `X` by `X^q`.  Taylor uniqueness shows that the only
additive polynomial of degree `<r` for which

```text
X^q-Q(Z)
```

has order at least `r` on `(Z,X)=(z,exp z)` is

```text
Q_(r,q)(Z)=sum_(j=0)^(r-1) (qZ)^j/j!.              (5.1)
```

For a prime `p in (r/2,r)`, the last coefficient has valuation

```text
v_p(q^(r-1)/(r-1)!)=-1  if p does not divide q.     (5.2)
```

Hence the common denominator of this unique contact multiplier contains
every middle prime not dividing `q`, and

```text
log den >=sum_(r/2<p<r,p does not divide q) log p
         >=Theta(r)-log q.                          (5.3)
```

To reduce this denominator to `exp(o(r))`, one must have `log q=Omega(r)`;
the spectral degree `q` is then exponential in `r`.  In the literal finite
Toeplitz rectangle one has `q<=B=N^(3/5+o(1))`, while
`r=N^(23/20+o(1))`.  Thus `log q=O(log N)=o(r)`, and (5.3) retains the full
`Theta(r)` obstruction.  Replacing one spectral step by a polynomially many
step spectral monomial cannot repair the arithmetic cost.

## 6. Consequence for the next search

The candidate (0.1) demonstrates that matrix coupling can exchange spectral
degree for additive degree: the scalar lower bound `deg_X M>=r` is not a
universal obstruction.  The new invariant to optimize is the triple

```text
(spectral degree, additive bandwidth, integral denominator/content).
```

Any successor should avoid ordinary Taylor coefficients `1/j!`.  Plausible
targets are an integral divided-power channel basis with a proved
same-lattice Euclidean comparison, or a matrix polynomial whose determinant
content cancels factorials on a Toeplitz-controllable submodule.  Merely
renaming ordinary channels as Hasse channels pays the already known
`(m-1)!` lattice index and does not solve the problem.

## 7. Reproduction

Run

```powershell
python computations/check_t4_matrix_channel_coupling_denominator.py
```

The checker verifies the order-`r` multiplier, exact denominator, finite-box
jet-kernel action, `r`-channel lowering, the middle-prime numerator witness
on small literal rectangles, the spectral-degree/denominator tradeoff, and
the active exponent comparisons.
