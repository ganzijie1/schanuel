# T4 log-staircase common-projection audit

## 0. Outcome

The two most direct constructions of a common terminal projection do not
work.  Translation cannot restore the number of lost nodes, while multiplying
by a Hermite vanishing factor necessarily violates the degree cutoff as soon
as `q>1`.

This is a counterexample to the proposed *construction*, not to the
half-rank endpoint estimate.  The remaining possible map must be built
directly on saturated escape quotients; it cannot be represented by the
obvious cutoff-preserving polynomial restoration.

An expanded exact finite search also found no counterexample to the one-lcm
inequality in the new range `13<=q<=17, 2<=B<=10`.  It checked 6525
prime/degree instances.  This is finite evidence only.

## 1. Exact escape modules

Write

```text
I_B^q(d)={f in Q_p[x]: deg f<=d and
          f^[i](a) in Z_p for 0<=a<B, 0<=i<q}.
```

Because the first `B-k` nodes are a subset of the first `B` nodes,

```text
I_B^q(T-k) subset I_(B-k)^q(T-k).
```

Thus the boundary loss of the `k`-th difference has an exact finite owner

```text
E_k(T)=I_(B-k)^q(T-k)/I_B^q(T-k),                  (1.1)
epsilon_k(f)=[Delta^k f] in E_k(T).                (1.2)
```

The map (1.2) is defined because

```text
Delta^k:I_B^q(T) -> I_(B-k)^q(T-k).
```

The sought common descent is therefore not a map between raw polynomial
spaces.  It requires homomorphisms on the saturated quotients

```text
pi_k:E_k(T) -> C_T,                                (1.3)
```

compatible with the endpoint leading-coordinate quotient and satisfying the
cleared logarithmic relation

```text
sum_(k=1)^T (-1)^(k-1)(L_T/k) pi_k epsilon_k = 0. (1.4)
```

Here terms with `k>=B` require a further choice of left window (or zero-node
target), so even (1.3) is only the local staircase interface for `k<B`.
Equation (1.4), together with the endpoint comparison, is the precise part
that remains unproved.  Merely writing `L_T D` as an integral polynomial in
`Delta` does not construct the maps `pi_k`.

## 2. Translation cannot restore the window

Translating an element of `I_(B-k)^q` by an integer `r` moves its guaranteed
integrality interval to

```text
{r,r+1,...,r+B-k-1}.                               (2.1)
```

This interval has `B-k` nodes.  For every `k>0` it cannot contain all `B`
nodes of `{0,...,B-1}`.  Linear combinations of translations can create
cancellation for particular polynomials, but no single translation gives a
functorial restoration of all missing Hasse conditions.

Thus translation stability of the global integer-valued polynomial ring does
not restrict to the finite window.

## 3. Vanish-and-restore necessarily exceeds the cutoff

The canonical way to restore the missing right nodes is multiplication by

```text
V_(B,k)(x)=product_(a=B-k)^(B-1) (x-a)^q.          (3.1)
```

It has zero Hasse jets of orders `0,...,q-1` at every missing node.  Since it
has integral coefficients, the Hasse product rule shows that

```text
h in I_(B-k)^q(T-k)
 => V_(B,k) h in I_B^q(T-k+kq).                    (3.2)
```

The degree increase in (3.2) is minimal.  Any nonzero polynomial vanishing to
order at least `q` at `k` distinct nodes is divisible by (3.1), hence has
degree at least `kq`.  But `Delta^k` lowers degree by only `k`.  Therefore a
generic restored term has degree

```text
(T-k)+kq = T+k(q-1)>T                              (3.3)
```

for every `q>1` and `k>0`.  No multiplier with the required universal zeros
can preserve the cutoff.

The smallest explicit failure is `B=2,q=2,T=1,k=1`.  For `f=x`,
`Delta f=1`; restoring the lost node by `(x-1)^2` produces degree two, above
the degree-one cutoff.  This example already satisfies the half-rank equality
`q=2 ceil(T/B)`.

## 4. What this rules out

The preceding argument proves:

```text
- no single translation restores a shortened finite window;
- no universal polynomial multiplier restores k missing q-jet nodes while
  preserving degree T when q>1;
- consequently the natural raw-polynomial construction of pi_k fails.
```

It does **not** prove that maps (1.3) on saturated quotients do not exist.
Saturation permits lower-degree corrections and identifications that have no
representative as multiplication by one universal polynomial.  A proof must
construct `pi_k` from Smith/Hermite data, last-coordinate residual ideals, or
an equivalent filtered complex.

It also does not prove that (1.4) alone gives the endpoint annihilator.  The
maps must identify the derivative boundary class with the cyclic residual
`C_T`; otherwise a zero logarithmic combination can be unrelated to the
desired last-coordinate quotient.

## 5. Expanded counterexample search

For every

```text
13<=q<=17, 2<=B<=10, p prime with p<=B,
2<=T<=B floor(q/2),                                (5.1)
```

the checker computed the two adjacent saturated characteristic sequences by
exact finite-precision DVR elimination and tested

```text
eta_T=max(0,alpha_B(T)-alpha_(B+1)(T)
             -v_p(floor(T/B)!/floor(T/(B+1))!))
      <=floor(log_p T).                             (5.2)
```

There were 6525 tested instances and no negative margin.  Combined with the
previous declared scan `2<=q<=12, B<=10`, this gives evidence through `q=17`
in the same `B` range.  It is not a proof, and the trivial zero-residual cases
attain margin zero.

## 6. Corrected remaining lemma

### Saturated common-projection lemma

In the half-rank range, construct maps (1.3) directly from the inclusions of
the saturated Hasse lattices such that:

1. they are compatible with truncation and the last-coordinate residual
   ideal `J_(B+1)(T)/J_B(T)`;
2. they kill exactly the Newton-paid subgroup `N_T`;
3. the cleared logarithmic combination (1.4) is zero;
4. the induced endpoint comparison identifies this zero with multiplication
   by `L_T` on `C_T`.

Only after item 4 does one obtain `L_T C_T=0`.  None of these four assertions
follows from translation or vanish-and-restore multiplication.

## 7. Status

Proved:

```text
TRANSLATION_ONLY_COMMON_RESTORATION: IMPOSSIBLE
UNIVERSAL_MULTIPLIER_CUTOFF_RESTORATION_FOR_Q_GT_1: IMPOSSIBLE
MINIMAL_HALFRANK_CONSTRUCTION_COUNTEREXAMPLE: (B,q,T,k)=(2,2,1,1)
EXPANDED_Q_13_TO_17_SCAN: NO_COUNTEREXAMPLE_IN_6525_INSTANCES
```

Open:

```text
SATURATED_COMMON_PROJECTION: OPEN
L_T_D_ZERO_ON_TERMINAL_CYCLIC_RESIDUAL: OPEN
GENERAL_ONE_LCM_ANNIHILATOR: OPEN
SCHANUEL_PROVED: FALSE
```

## 8. Reproduction

Run:

```powershell
python computations/check_t4_log_staircase_common_projection.py
```

