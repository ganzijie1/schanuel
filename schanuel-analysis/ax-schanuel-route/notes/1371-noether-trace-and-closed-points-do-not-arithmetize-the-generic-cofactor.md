# Noether trace and closed points do not arithmetize the generic cofactor

## 1. Setup at the minimal locus

Let `K` be a number field, let `V/K` be the integral minimal algebraic locus,
and let `p` be its `Qbar`-generic point.  On a nonempty open subset, the
logarithmic Jacobian cokernel of Notes 1367 and 1370 is a line bundle `Q`,
whose dual `Q^vee` has a nonzero rational cofactor section `c`.

Choose a Noether normalization

\[
 \pi:V\longrightarrow\mathbf A_K^d,
 \qquad F=K(t_1,\ldots,t_d)\subset L=K(V).               \tag{1}
\]

After shrinking, `pi` is finite etale and `L/F` is finite separable.  A
rational trivialization of `Q^vee` writes `c=alpha e` with `alpha in L^*`.
This is the most favorable setting for field trace and norm.

## 2. The generic-value obstruction

The tuple `(t_1(p),...,t_d(p))` is algebraically independent over `Qbar`.
Consequently, for every nonconstant `h in K(t_1,...,t_d)`,

\[
                         h(t(p))\notin\overline{\mathbf Q}. \tag{2}
\]

Indeed, if `h(t(p))=a` were algebraic, clearing the denominator of `h-a`
would give a nonzero `Qbar`-polynomial vanishing at the generic point.

Now

\[
 \operatorname {Tr}_{L/F}(\alpha),\quad
 \operatorname {N}_{L/F}(\alpha)\in F.                  \tag{3}
\]

The trace can vanish even when `alpha` is nonzero.  The norm is nonzero, but
unless it is constant, (2) says that its value at `p` is still
transcendental.  Thus Noether normalization followed by trace or norm does
not generally produce an algebraic number associated with the value of the
cofactor at `p`.

There is also an invariance problem: replacing the rational frame `e` by
`u e` replaces `alpha` by `alpha/u` and changes its norm by `N(u)^{-1}`.
Intrinsically one obtains a section of the norm line `N_{L/F}(Q^vee)`, not a
scalar, until an additional arithmetic trivialization or functional is
chosen.

## 3. A minimal exact counterexample

Take

\[
 F=\mathbf Q(x),\qquad L=F[z]/(z^2-x),\qquad \alpha=z.   \tag{4}
\]

In the basis `(1,z)`, multiplication by `z` is

\[
 M_z=\begin{pmatrix}0&x\\1&0\end{pmatrix}.              \tag{5}
\]

Hence

\[
 \operatorname {Tr}_{L/F}(z)=0,
 \qquad \operatorname {N}_{L/F}(z)=-x.                  \tag{6}
\]

This realizes both failures at once: trace kills a nonzero cofactor, while
the nonzero norm remains a nonconstant function and takes a transcendental
value at a generic `x`.  Multiplying by a trace-dual element can repair
vanishing--for example `Tr(z^2)=2x`--but the repaired trace is still
nonconstant.  Choosing `z^{-1}` instead makes `Tr(z^{-1}z)=2`, but this
tautological choice uses the inverse of the class being detected and gives
no controlled primitive lattice or archimedean smallness.

## 4. What closed-point specialization can do

Closed points are dense in every nonempty open of `V`.  Therefore one can
choose a closed point `q` away from the discriminant, the poles of `c`, and
the zero locus of a chosen coordinate or norm.  Then

\[
                         c(q)\ne0                         \tag{7}
\]

has algebraic coordinates.  In (4), specializing `x=2` gives
`z^2=2` and the nonzero algebraic values `+-sqrt(2)`.

This is a strictly valid finite-stage construction.  If equations, degrees,
and coefficient heights are explicit, effective avoidance can also bound
the height of some specialization in terms of those data.  It does **not**,
however, retain the value at the generic point: `x=2` may be replaced by
any algebraic number outside a finite exceptional set, and none is
distinguished by the transcendental generic `x(p)`.

More seriously, an algebraic closed point of `V` does not generally remain
on the analytic exponential graph.  Already for one coordinate, if
`a,b` are algebraic and `b=e^a`, Hermite--Lindemann forces `a=0` and `b=1`.
Thus specializing the algebraic locus does not specialize the germ
`(a,e^a)` except at exceptional trivial points.  The algebraic distribution
and its cofactor can be evaluated at `q`, but the resulting number is no
longer the derived excess class of the original exponential intersection.

## 5. Exact feasibility boundary

The three proposed operations yield the following sharp ledger.

| operation | guaranteed nonzero? | algebraic at `p`? | retains `p`? |
|---|---:|---:|---:|
| trace of a chosen coordinate | no | only if constant | yes |
| norm of a nonzero coordinate | yes in `F` | only if constant | yes |
| closed-point evaluation | after avoidance | yes | no |

Accordingly, these operations alone cannot produce a number which is
simultaneously nonzero, algebraic, height-controlled, and tied to the
generic exponential point.

There are two genuinely feasible ways forward, but each is an additional
theorem rather than a formal specialization:

1. construct from the cofactor/exit class a **constant** number-field
   invariant, with a canonical norm-line trivialization and prove it is
   nonzero;
2. prove a specialization theorem carrying a uniform analytic estimate and
   primitive lattice normalization from `p` to explicitly bounded closed
   points, strong enough that the specialized product-formula contradiction
   reflects back to the generic class.

The first is an arithmetic regulator or determinant construction.  The
second is much stronger than Zariski-density of closed points.  Neither is
provided by Noether normalization, trace/norm, or singularity theory alone.

## 6. Verification

Run

```text
python tools/check-arithmetic-cofactor-specialization-obstruction.py
```

The checker constructs (5), verifies the trace and norm identities (6),
checks the trace-pairing repair `Tr(z^2)=2x`, and exhibits the nonzero closed
specialization `x=2`.  The generic-point lemma (2) and the exponential-graph
obstruction use the exact algebraic arguments above; the checker is only a
finite symbolic certificate for the small model.
