# T4 actual same-label filtered matroid-intersection audit

## 0. Verdict

This audit does **not** prove the Schanuel endpoint.  It isolates an exact
positive lemma on the actual Roy-short source and proves that the presently
available rank theorems do not imply its hypotheses.

Write

```text
S = S_short subset Lambda_T,
r = N^(3/5+o(1)),
K_r = S intersect Lambda_(T+r),
beta_i = L_i + R_i.
```

For labels at one derivative depth `h=r`, the clean part `L_i` factors
through the next-jet quotient `S/K_r`, while `L_i|K_r=0`.  Therefore the
following is a sufficient same-label pairing theorem.

> **Filtered common-label lemma.**  If one label set `I`, `|I|=r`, satisfies
>
> ```text
> rank(L_I on S/K_r)=r,
> rank(R_I|K_r)=r,
> ```
>
> then `rank([L_I;R_I]|S)=2r`, hence
> `Omega_N(z)^r != 0`.

For the actual same-depth clean rows, Vandermonde structure makes the first
condition automatic for every `r` distinct selected primes once the next-jet
map `S -> Q^r` is onto.  Thus a concrete sufficient endpoint is

```text
rank(next jets b_T,...,b_(T+r-1) on S)=r,             (NJ_r)
rank((p^r E_r(-;p))_p on K_r)>=r.                    (BT_r)
```

Neither `(NJ_r)` nor `(BT_r)` is currently proved on `S_short`.  In
particular, full ambient `Gamma_N` rank, adaptive `Gamma_N|S_short` rank,
complete-return survival, fixed-row survival, separate high rank of `L` and
`R`, and even `rank([L;R])>=2r` do not imply same-label pairing.  A single
exact countermodel below has all those abstract rank properties and maximum
paired size one.  Consequently the actual statement

```text
Omega_N(z)^r != 0
```

remains **OPEN** for `r>=2`; the missing work is now localized to the two
filtered restrictions above (or to a genuinely different direct parity
argument).

## 1. Object trace: what is already proved

The relevant objects must not be merged.

| object | actual source/labels | proved information | what it does not give |
|---|---|---|---|
| `S_short` | rational span of simultaneous Roy-small integral points, contained in `Lambda_T` | codimension control used in restriction estimates | distribution across the next-jet flag |
| `Gamma_N` | selected prime levels and derivative depths `(p,h)` | ambient full rank `(A+1)(B+1)` and adaptive rank `N^(9/5+o(1))` on `S_short` | two independent covectors with the same label |
| `beta_(p,h)` | `L_(p,h)+R_(p,h)` on the same `S_short` | `Gamma_(p,h)=p^(T-h) beta_(p,h)` | separate ownership of `L_(p,h)` and `R_(p,h)` |
| full returns | coefficient packets `P(Z,c)` at several levels | stacked survival on `S_short` for sufficiently many levels | rank of the boundary tail `p^r E_r` on `K_r` |
| fixed rows | a predeclared row packet | survival iff its own restricted rank is large enough | joint independence of `r` boundary rows |
| `Omega_N` | `sum_i z_i(L_i|S wedge R_i|S)` | nonzero `r`-th wedge iff an `r`-label paired frame exists | not controlled by ordinary one-layer rank |

Thus three rank notions remain distinct:

1. **ambient rank:** rank before restriction to `S_short`;
2. **single-theta rank:** rank of rows `L_i+theta R_i` for one theta (the
   adaptive `Gamma_N` theorem is of this type after row scaling);
3. **same-label linear matroid parity:** existence of `I`, `|I|=r`, for
   which all `2r` rows `{L_i,R_i:i in I}` are independent.

Only the third notion proves `Omega_N(z)^r != 0`.

## 2. Exact filtered lemma

Let `S` be a finite-dimensional vector space, `K subset S`, and let
`l_i,r_i in S^*`.  Assume

```text
l_i|K=0 for every candidate label i.                  (2.1)
```

For `I` of size `r`, suppose the covectors induced by `l_i` on `S/K` are
independent and the restrictions `r_i|K` are independent.  If

```text
sum_(i in I) a_i l_i + sum_(i in I) b_i r_i = 0,
```

restriction to `K` gives `sum b_i r_i|K=0`, hence `b_i=0`.  Independence
of the induced `l_i` then gives `a_i=0`.  Therefore

```text
rank([L_I;R_I]|S)=2r.                                 (2.2)
```

This proof is over the actual restricted source; it uses neither an ambient
minor nor a dimension-only restriction bound.

There is also an exact selection formulation.  Put two linear matroids on
the common label set `J`:

```text
M_L: independence of (l_i on S/K),
M_R: independence of (r_i|K).
```

A common independent set of size `r` suffices for (2.2).  By the linear
matroid-intersection min-max theorem, such a set exists exactly when

```text
min_(X subset J) (rank_ML(X)+rank_MR(J\X)) >= r.       (2.3)
```

This is a useful strict reduction of the parity gate once the filtration
identity (2.1) is available.  It is sufficient, not claimed necessary for
all possible paired frames.

## 3. Specialization to the actual Roy split

At derivative depth `h=r`, the literal split has the form

```text
Q_(p,r,T)(P)=L_p(P)+R_p(P),
L_p(P)=J_(<r)(p) A_r(P),
R_p(P)=p^r E_r(P;p).
```

The clean row is a linear combination of the next jets

```text
b_T(P),...,b_(T+r-1)(P),
```

with coefficient row of Vandermonde type

```text
(1,p,...,p^(r-1))
```

up to fixed nonzero triangular factors.  On

`K_r=S_short intersect Lambda_(T+r)` all those jets vanish, so (2.1) is
literal.  If `(NJ_r)` holds, then any `r` distinct admissible primes give
independent clean rows on `S/K_r`.  If `(BT_r)` also holds over the same
prime packet, choose `r` pivot boundary labels.  Their clean rows remain
independent by Vandermonde, and the filtered lemma proves the paired frame.

This removes a possible ambiguity in the next target.  One does not need a
second global theta layer if `(NJ_r)` and `(BT_r)` can be proved.  Conversely,
the existing full-rank theorem for the sums `L+R` does not prove either
condition separately.

## 4. Strong countermodel to all rank-only upgrades

Let `d>=2r`, `r>=2`, and let

```text
S^* = span(e_0,e_1,...,e_d).
```

For labels `i=1,...,d`, define

```text
l_i=e_i,
r_i=e_i+e_0,
q_i(theta)=l_i+theta r_i=(1+theta)e_i+theta e_0.
```

Then:

```text
rank(l_1,...,l_d)=d,
rank(r_1,...,r_d)=d,
rank(q_1(theta),...,q_d(theta))=d    if theta!=-1,
rank([L;R])=d+1>=2r,
rank(l_i,r_i)=2                       for every i.
```

Thus ambient rank, every generic single-theta rank, both separate packet
ranks, total stacked rank, and every individual fixed-label pair all look
favorable.  Full-return packets may even be taken to be `L` and `R`, each
of rank `d`.

Nevertheless

```text
l_i wedge r_i=e_i wedge e_0,
Omega(z)=(sum_i z_i e_i) wedge e_0,
Omega(z)^2=0.
```

For every `I` with `|I|=s>=1`,

```text
rank([L_I;R_I])=s+1,
```

so the maximum same-label paired size is one.  This countermodel is on the
restricted source itself (`S_short=S`, codimension zero), so no improvement
of a generic codimension estimate can repair the logical implication.

It also explains the defect geometrically: all labelwise second directions
share the same one-dimensional hub `e_0`.  Ordinary rank sees many
independent sums, while exterior parity sees the shared direction and kills
the second wedge power.

## 5. Why the existing auxiliary theorems do not fill `(NJ_r)` or `(BT_r)`

### 5.1 Adaptive `Gamma_N`

The adaptive theorem selects independent rows of
`Gamma_(p,h)=p^(T-h)(L_(p,h)+R_(p,h))`.  It neither fixes one common depth
`h=r` nor separates the next-jet and boundary components after restriction
to `S_short`.  The countermodel has maximum possible one-theta rank and
still zero second wedge.

### 5.2 Complete returns

The complete-return map reads the full coefficient packet of `P(Z,c)`.
The boundary row in `(BT_r)` is the particular tail functional
`p^r E_r(P;p)` after imposing the deeper jet kernel.  High rank of the full
return packet does not force high rank of this quotient functional.  This is
an object mismatch, not a loss in the exponent arithmetic.

### 5.3 Fixed-row survival

Survival of every individual boundary row only says that no `R_p|K_r` is
zero.  Condition `(BT_r)` requires `r` of them to be jointly independent.
In the countermodel every pair `(l_i,r_i)` has rank two, yet all new
directions modulo the clean packet lie in one common line.

### 5.4 Ambient truncated-tail tests

Computations on the literal full kernel `Lambda_(T+r)` support a
truncated-log tail surjectivity conjecture, but the consumer is its
restriction to `K_r=S_short intersect Lambda_(T+r)`.  Ambient surjectivity
does not survive an arbitrary restricted subspace.  A theorem must use the
arithmetic construction of `S_short`, not only its codimension.

## 6. Minimal next theorem package

The most economical currently visible route is:

1. prove `(NJ_r)`, i.e. that the actual Roy-short span is transverse to the
   next `r` jet coordinates;
2. prove `(BT_r)`, i.e. rank at least `r` for the same-depth boundary tail
   packet on the deeper short kernel;
3. retain the same admissible prime labels in both statements;
4. apply the filtered common-label lemma and then the established exterior
   equivalence.

If uniform Vandermonde independence is unavailable, replace steps 1--3 by
the exact matroid-intersection inequality (2.3).  Any proposed theorem that
only increases ambient rank, one-theta rank, the number of complete-return
levels, or the number of individually surviving rows leaves the common-hub
countermodel untouched.

## 7. Reproducibility

Run

```powershell
python schanuel-analysis/computations/check_t4_actual_same_label_filtered_matroid_intersection.py
```

The checker uses exact rational/integer arithmetic, stores only small
matrices, verifies the common-hub countermodel exhaustively for its test
size, checks the filtered Vandermonde block lemma for `r=1,...,5`, and checks
the small matroid-intersection min-max identity.

## 8. Status ledger

```text
ambient Gamma_N full rank:                         PROVED ELSEWHERE
adaptive Gamma_N rank on S_short:                  PROVED ELSEWHERE
complete-return survival on S_short:               PROVED ELSEWHERE
filtered common-label lemma:                       PROVED HERE
Vandermonde reduction (NJ_r)+(BT_r) => parity:      PROVED HERE
rank-only implication to same-label parity:         FALSE (countermodel)
(NJ_r) on the actual S_short:                       OPEN
(BT_r) on the actual deeper short kernel:           OPEN
Omega_N(z)^r != 0 for r=N^(3/5+o(1)):              OPEN
Schanuel endpoint:                                  OPEN
```
