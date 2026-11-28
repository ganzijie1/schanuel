# T4 finite-window logarithmic staircase annihilator audit

## 0. Outcome

The one-lcm scale has an exact finite operator owner:

```text
D=log(1+Delta)=sum_(1<=k<=T)(-1)^(k-1) Delta^k/k.     (0.1)
```

On a finite Hasse window, however, the powers `Delta^k` do not act on one
fixed lattice.  They form a staircase from the `B`-node lattice to the
`B-k`-node lattice.  The missing theorem is precisely that, after the Newton
factorial levels are removed, all staircase escape classes descend to the
same terminal cyclic residual.  If this descent holds, `lcm(1,...,T)` kills
the residual.

This audit proves the operator and staircase identities and gives an
unconditional, but much weaker, confluent-minor bound.  It does not prove the
staircase descent.

## 1. Exact finite logarithm

Let `tau f(x)=f(x+1)` and `Delta=tau-1`.  On polynomials of degree at most
`T`, `Delta^(T+1)=0`.  Therefore

```text
D=d/dx=log(tau)=log(1+Delta)
 =sum_(k=1)^T (-1)^(k-1) Delta^k/k.                  (1.1)
```

Put `L_T=lcm(1,...,T)`.  Then

```text
L_T D=sum_(k=1)^T (-1)^(k-1)(L_T/k) Delta^k          (1.2)
```

is an integral polynomial in the integral operator `Delta`, and

```text
v_p(L_T)=floor(log_p T).                              (1.3)
```

Thus one-lcm is the optimal operator-scale candidate.  The remaining issue is
descent to the finite saturated endpoint quotient.

## 2. The finite-window staircase

Let

```text
I_B^q(T)={f in Q_p[x], deg f<=T:
          f^[i](a) in Z_p for 0<=a<B, 0<=i<q}.        (2.1)
```

For every `k<B`, Hasse jets commute with differences and give

```text
(Delta^k f)^[i](a)
 =sum_(j=0)^k (-1)^(k-j) binom(k,j) f^[i](a+j).       (2.2)
```

Consequently

```text
Delta^k:I_B^q(T) -> I_(B-k)^q(T-k).                  (2.3)
```

This is an integral map, but its target loses `k` right-boundary nodes.  In
matrix form, if `E_(B,q,T)` is Hasse evaluation and `F_(B,k)` is the block
finite-difference incidence matrix, then

```text
E_(B-k,q,T-k) Delta^k = F_(B,k) E_(B,q,T).           (2.4)
```

All entries of `F_(B,k)` are integers.  Equations (2.3)-(2.4) are the exact
finite-window replacement for global translation stability.

## 3. Why the logarithm does not yet descend

Formula (1.2) is a sum of maps with different targets:

```text
I_B^q(T) -> I_(B-1)^q(T-1),
I_B^q(T) -> I_(B-2)^q(T-2), ... .                    (3.1)
```

There is no formal map back to `I_B^q` without restoring the lost boundary
conditions.  Those restorations are exactly where the Pascal-tail saturation
and the degreewise Bocksteins occur.  Therefore integrality of (1.2) on raw
coefficient space does not imply that `L_T` kills the endpoint quotient.

The required new interface can now be stated without reference to arbitrary
minors.

### Half-rank finite-window log-staircase descent lemma

For `q>=2 ceil(T/B)`, quotient the staircase (3.1) by the strict complete
Newton levels contributing

```text
v_p(floor(T/B)!/floor(T/(B+1))!).                    (3.2)
```

Then all boundary-restoration maps induced by (2.4) factor through the actual
terminal cyclic group

```text
C_T=(J_(B+1)(T)/J_B(T))/N_T,                         (3.3)
```

and the combination (1.2) induces zero on `C_T`.

If this lemma holds, `L_T C_T=0`, hence

```text
length(C_T)<=v_p(L_T)=floor(log_p T),                 (3.4)
```

which proves the stronger one-lcm form of the endpoint estimate.

The substantive assertions are the common factorization through (3.3) and
compatibility with saturation.  The coefficients `L_T/k` are already
integral and need no further estimate.

## 4. A proved weaker bound from one confluent minor

Although it is far too large for the application, there is an unconditional
structural bound.  Put `n=T+1` and choose integers

```text
m_0+...+m_(B-1)=n,  0<=m_a<=q.                       (4.1)
```

Take the first `m_a` Hasse columns at node `a`.  The confluent Vandermonde
formula gives

```text
det V_m=product_(0<=a<b<B)(b-a)^(m_a m_b).           (4.2)
```

Hence

```text
g_B(T)<=alpha_B(T)<=D_B(T+1)
 <=sum_(a<b)m_a m_b v_p(b-a).                        (4.3)
```

Under half rank one may take balanced multiplicities

```text
m_a in {floor(n/B),ceil(n/B)}<=q.                    (4.4)
```

This proves finiteness from a Hasse-specific minor, but the right side is
typically much larger than logarithmic.  It cannot replace the staircase
descent lemma.

## 5. Relation to the multi-Bockstein correction

There can be several nonzero degreewise residual groups `C_t`.  The descent
lemma is applied degree by degree; it does not assert that the whole degree
filtration has one connecting map.  For a cutoff, the total residual module is

```text
direct_sum_(t<=T) C_t,                                (5.1)
```

and one-lcm annihilation follows if the degree-`t` staircase descends with
`L_t` for every `t`.  Since `L_t` divides `L_T`, the direct sum is then also
killed by `L_T`.  This reconciles the logarithmic operator with the proven
failure of a unique global Bockstein.

## 6. Status

Proved:

```text
- truncated logarithm and exact one-lcm clearing;
- finite-window difference staircase (2.2)-(2.4);
- the unconditional balanced confluent-minor bound (4.3);
- degreewise descent would imply total one-lcm annihilation.
```

Open:

```text
- factorization of the staircase escape through the saturated cyclic group;
- compatibility of that factorization with the Newton-paid subgroup;
- the general one-lcm endpoint annihilator;
- Schanuel's conjecture.
```

## 7. Reproduction

Run:

```powershell
python computations/check_t4_finite_window_log_staircase_annihilator.py
```

