# Primitive adelic Ext systems do not have uniform residual support

## Status

`THEOREM / NO-GO`. The primitive Yoneda module of Notes 508--509 has a
perfectly valid adic deformation at one fixed prime, but its vertical Hasse
component prevents every uniform exponential-residual annihilation. Different
primes cannot be transition levels of one local adic coherent module. Finite
direct sums preserve the unwanted union of vertical supports, while infinite
products and adelic restricted products are not finite modules over one
Noetherian local ring. Thus the primitive extension may carry the arithmetic
Fitting slope, but its middle module cannot also be the fixed residual module
required by Note 506.

## 1. The local primitive module

Let `(A,n)` be a complete Noetherian local domain, with nonzero `p,mu`. Write

\[
 J_r=(A/(p))^r,\qquad P=A/(\mu).                             \tag{1.1}
\]

A primitive class in

\[
 \operatorname {Ext}^1_A(P,J_r)
   \simeq (A/(p,\mu))^r                                      \tag{1.2}
\]

has middle module, by Note 509,

\[
 M(p,r)=A/(p\mu)\oplus(A/(p))^{r-1}.                         \tag{1.3}
\]

It sits in the filtered exact sequence

\[
 0\longrightarrow J_r\longrightarrow M(p,r)
 \longrightarrow P\longrightarrow0.                         \tag{1.4}
\]

The filtration in (1.4), not only the abstract module, records which Hasse
comparison direction is joined to the framed residual quotient.

## 2. Exact criterion for a fixed-prime adic system

Put `A_N=A/n^(N+1)`. The middle module always gives the compatible system

\[
 M_N=M(p,r)\otimes_AA_N,\qquad
 M_{N+1}\otimes_{A_{N+1}}A_N\simeq M_N.                     \tag{2.1}
\]

Thus the universal middle module in Note 509 is adic coherent at one fixed
prime. There is, however, an important filtration qualification. Tensoring
(1.4) with `A_N` need not remain left exact. The obstruction is

\[
 \operatorname {Tor}_1^A(P,A_N).                             \tag{2.2}
\]

For the primitive cyclic summand, the injection `A/(p) -> A/(p mu)` is
multiplication by `mu`. Modulo `n` this map is zero. Therefore the naive
base-changed sequence is already nonexact at `N=0`.

The correct filtered truncation uses the image filtration

\[
 \widetilde J_N=(J_r+\mathfrak n^{N+1}M)/\mathfrak n^{N+1}M,
 \qquad P_N=P/\mathfrak n^{N+1}P.                            \tag{2.3}
\]

Then

\[
 0\longrightarrow\widetilde J_N\longrightarrow M_N
 \longrightarrow P_N\longrightarrow0                       \tag{2.4}
\]

is exact and compatible under transition. In general
`tilde J_N != J_r/n^(N+1)J_r`; equality is equivalent to

\[
 J_r\cap\mathfrak n^{N+1}M=\mathfrak n^{N+1}J_r,             \tag{2.5}
\]

or to vanishing of the corresponding boundary from (2.2). The primitive
extension fails this stronger tensor-exactness at the residue level.

The converse gives a useful cross-`Q` test.

### Proposition 2.1 (filtered transition criterion)

Let `Q_N` be a cofinal sequence of levels, and suppose a primitive filtered
module at level `Q_N` has comparison rank `r_N`. The middle modules and
their filtrations come from one finite filtered `A`-module if and only if,
after compatible changes of Hasse basis:

1. the middle modules satisfy the adic identities (2.1);
2. their induced image submodules satisfy (2.3) under transition;
3. the framed quotients are the adic reductions of one fixed `P`; and
4. before truncation, the extension classes descend from one class in
   `Ext^1_A(P,J)`.

In particular, `r_N` must be constant.

### Proof

The four conditions are necessary for reductions of a fixed filtered module,
and they are sufficient by (2.3)--(2.4). For the rank assertion, reduce the
middle module modulo `n`. The primitive middle module has

\[
 \dim_{A/n}M(p,r)/\mathfrak nM(p,r)=r.                       \tag{2.6}
\]

Adic compatibility preserves this dimension, so the ranks cannot grow with
`Q`. \(\square\)

Consequently, merely knowing that every extension vector is primitive is
not enough. Abstractly each primitive vector can be normalized to
`(1,0,...,0)`, but the normalizing bases must themselves be compatible under
truncation and with the arithmetic theta lattice. If `r_Q` tends to infinity,
no finite coherent limit exists: its residue fibre would require infinitely
many generators. Requiring a levelwise tensor-exact Ext system is not a
remedy: the primitive model itself violates it through (2.2).

## 3. Uniform residual annihilation is impossible

The local primitive module has

\[
 \operatorname {Ann}_A M(p,r)=(p\mu),qquad
 \operatorname {Fitt}_{0,A}M(p,r)=(p^r\mu).                 \tag{3.1}
\]

Hence

\[
 \operatorname {Supp}M(p,r)=V(p\mu)=V(p)\cup V(\mu).        \tag{3.2}
\]

### Theorem 3.1 (ordinary regular-base vertical-support no-go)

Assume that the image of `mu` in `A/(p)` is nonnilpotent, as it is when
`p,mu` is a regular sequence. Let `I_exp subset A` contain `mu`. Then no
exponent `a>=1` satisfies

\[
 I_{\exp}^aM(p,r)=0.                                         \tag{3.3}
\]

In particular, even `(mu)^a M(p,r)=0` is impossible.

### Proof

If (3.3) held, then `mu^a` would belong to the annihilator `(p mu)`.
Cancelling the nonzerodivisor `mu` would give `mu^(a-1) in (p)`. This is
impossible because the image of `mu` is a nonzerodivisor, hence nonnilpotent,
in `A/(p)`. \(\square\)

The obstruction is already present for one `Q`; changing `Q` or passing to
an adic limit cannot produce a uniform exponent. In the exact sequence
(1.4), multiplication by `mu` sends `M` into `J_r`, but `mu` acts
nonnilpotently on `J_r=(A/(p))^r`. Repeated multiplication therefore never
kills the vertical comparison part.

On an ordinary regular base this is a direct conflict with Note 506. That
note needs one finite module whose support lies inside `V(I_exp)`. The
primitive module deliberately has
the additional component `V(p)`. When the actual local residual ideal is the
full ideal from Note 430 rather than the single scalar `(mu)`, annihilation
by `mu` would in any case be insufficient: one must confine support to the
common zero locus of all residuals.

There is a sharp saturation dichotomy. The `p`-power-torsion submodule of
the cyclic summand `A/(p mu)` is `(mu)/(p mu)`, isomorphic to `A/(p)`, and

\[
 (A/(p\mu))/((\mu)/(p\mu))\simeq A/(\mu)=P.                 \tag{3.4}
\]

Removing all vertical torsion therefore recovers the residual quotient and
its residual annihilation, but removes exactly the Hasse class whose
primitive gluing produced the `p*mu` Fitting factor.

### Theorem 3.2 (PD correction and cross-prime no-go)

Theorem 3.1 does not apply to the free integral PD ring of Note 510. Let
`D_Z` and `mu_PD` be its universal PD coordinate, and let

\[
 M_p=D_{\mathbf Z}/(p\mu_{\rm PD})
 \oplus(D_{\mathbf Z}/(p))^{r_p-1}.                          \tag{3.5}
\]

Then

\[
 \mu_{\rm PD}^{p+1}M_p=0.                                   \tag{3.6}
\]

Thus fixed-prime residual annihilation is possible. However, for every
fixed `a` there are arbitrarily large primes `p` for which

\[
 \mu_{\rm PD}^{a}M_p\ne0.                                   \tag{3.7}
\]

Hence no exponent independent of an unbounded set of primes satisfies the
uniform condition in Note 506.

### Proof

The PD automorphism `F <-> H` gives `H_i^p=0 mod p`; in characteristic `p`,
the freshman's-power identity gives `mu_PD^p=0 mod p`. Therefore
`mu_PD^p in pD_Z`, and multiplication once more by `mu_PD` proves (3.6) on
the cyclic summand; exponent `p` already kills every `D_Z/(p)` summand.

Conversely, `mu_PD^a` kills the cyclic summand exactly when
`mu_PD^(a-1) in (p)`, since `D_Z` is a domain and `mu_PD` can be cancelled.
For `p>a`, specialize `C_1=1` and the other `C_i` to zero. Then
`mu_PD^(a-1)` specializes modulo `p` to
`H_1^(a-1)=(a-1)! gamma_(a-1)(H_1)`, which is nonzero because
`(a-1)!` is a unit modulo `p`. This proves (3.7). \(\square\)

More generally, put

\[
 e_p=\min\{e:\mu^e\in(p)\}.                                 \tag{3.8}
\]

Whenever this number is finite in a torsion-free domain, the primitive
cyclic line is killed by `mu^(e_p+1)`, and by no smaller power. A uniform
cross-prime exponent exists exactly when the `e_p` are uniformly bounded.
The universal free PD structure has `e_p=p`, so its nilpotence helps at one
prime and fails precisely in the unbounded-prime limit.

Moreover, fixed-prime nilpotence alone does not prove the other hypotheses
of Note 506: one still needs a Noetherian/coherent realized base, exact adic
effectivity, unbounded lengths for one fixed Fitting ideal, and annihilation
by the full residual ideal rather than only the scalar `mu_PD`.

## 4. Different primes are not adic transition levels

A local adic tower has one residue characteristic. If `A` is `p`-adic and
`q != p` is another rational prime, then `q` is a unit in `A`. Consequently

\[
 A/(q)=0,qquad A/(q\mu)\simeq A/(\mu).                       \tag{4.1}
\]

The `q`-Hasse submodule and its `q*mu` extension class disappear after base
change to the `p`-adic ring. Thus a `p`-primitive module cannot reduce to a
`q`-primitive module through maps of one local adic system.

Over a global integral base, the modules at different primes do coexist,
but there is no transition map from the `p`-adic truncations to the `q`-adic
truncations. They are distinct completions of the global object, not
successive infinitesimal neighbourhoods. Calling the prime index an adic
order conflates two unrelated inverse systems.

The only legitimate compatibility across primes is descent from one global
filtered coherent object, followed by base change to every completion. Notes
508--509 construct local normal forms; they do not construct such a global
extension class.

## 5. Direct sums, products, and tensors

Let `S` be a finite set of distinct rational primes and, over a global base
such as `Z[[mu]]`, set

\[
 M_S=\bigoplus_{p\in S}M(p,r_p).                              \tag{5.1}
\]

Then

\[
 \operatorname {Fitt}_0(M_S)
   =\prod_{p\in S}(p^{r_p}\mu),                              \tag{5.2}
\]

and its support is

\[
 V(\mu)\cup\bigcup_{p\in S}V(p).                            \tag{5.3}
\]

Thus finite direct sums retain every vertical component. A finite direct
product of modules is the same as a finite direct sum. The annihilator is
the intersection of the ideals `(p mu)`; it still contains a vertical prime
factor and no power of `mu`. Neither operation gives uniform residual
annihilation.

An infinite direct sum or direct product is not a finite module over the
global base. Its residue fibres need not be finitely generated, and its
zeroth Fitting ideal is not the coherent ideal required by Note 506.

Tensor product has the opposite support behavior and must not be confused
with a product of Fitting ideals. For distinct primes `p,q`,

\[
 A/(p\mu)\otimes_AA/(q\mu)\simeq A/(\mu),                   \tag{5.4}
\]

while the other tensor summands are copies of `A/(p,mu)`, `A/(q,mu)`, or
zero. Hence `M(p,r) tensor M(q,s)` is killed by `mu`. This operation
intersects supports and erases the independent vertical components. It is
not an adic transition, does not retain the two primitive extension
filtrations, and replaces the additive local product-formula ledger by a new
Tor-sensitive construction. Moreover it still kills only the scalar `mu`,
not the full residual ideal unless that additional containment is proved.

## 6. Why an adelic restricted product does not solve effectivity

An adelic restricted product

\[
 \prod_p' M_p                                                   \tag{6.1}
\]

is useful for retaining local lattices and summing valuations. It is not a
finite module over one complete Noetherian local ring:

1. its factors use different maximal ideals and different adic topologies;
2. restrictedness is an integrality condition at almost all primes, not an
   `n`-adic truncation identity;
3. it has no single local Hilbert--Samuel function or coherent zeroth
   Fitting ideal; and
4. the local obstruction of Theorem 3.1 persists in every nonzero primitive
   factor.

Therefore a restricted product may define an adelic metric or determinant
line, but it cannot be inserted into Note 506 as the module `M=lim M_N`.
An infinite product does not turn local union supports into a common
residual support.

The natural finite-prime fibre product over the common quotient `P`,

\[
 M_{p_1}\times_P\cdots\times_PM_{p_s},                       \tag{6.2}
\]

has kernel `direct-sum J_(p_i)` and quotient `P`. It avoids multiple copies
of the generic horizontal quotient, but still has all vertical Hasse
submodules. Theorem 3.1 applies unchanged.

## 7. Perfect double complexes cannot hide the vertical support

One might try to place the vertical Hasse complex and the horizontal
residual quotient in a double complex, totalize, and ask that the total
cohomology be uniformly residual-supported while its determinant still
contains the factor `p`. The determinant-support formula rules this out.

### Theorem 7.1 (height-one determinant no-go)

Let `A` be a normal Noetherian domain, let `C` be a bounded perfect complex
which is acyclic over `Frac(A)`, and let `I subset A`. Suppose

\[
 I^aH^i(C)=0\quad\hbox{for every }i                         \tag{7.1}
\]

for one `a`. At every height-one prime `q` not containing `I`, the canonical
rational determinant section has order

\[
 \operatorname {ord}_{q}\det(C)
 =\sum_i(-1)^i\operatorname {length}_{A_q}H^i(C)_q=0.         \tag{7.2}
\]

In particular, if `mu in I` and `(p,mu)` is a transverse pair, then the
determinant divisor of `C` has no component at `(p)`.

### Proof

Localize at a height-one prime. The normal local ring `A_q` is a DVR, and
the determinant valuation of a generically exact perfect complex is the
Euler characteristic of its torsion cohomology, which is the sum in (7.2).
If `q` does not contain `I`, then `I^aA_q=A_q`; (7.1) forces every localized
cohomology module to vanish. For `q=(p)`, transversality gives
`mu notin (p)`, so this applies. \(\square\)

Thus no totalization with cohomology confined to `V(I_exp)` can retain an
intrinsic vertical determinant divisor. If a vertical `A/(p)` term remains
as cohomology, Theorem 3.1 applies. If it is made acyclic, its determinant is
a unit locally and contributes no `p`-length. Placing equal vertical torsion
in adjacent degrees cancels its Euler determinant as well.

The Koszul tensor construction illustrates the change of problem. Tensoring
the two Cartier complexes for `p` and `mu` produces cohomology on
`V(p,mu)`, so it is killed by `mu`; but a codimension-two intersection has no
height-one `p*mu` determinant divisor. This is a legitimate derived
intersection, not preservation of the primitive Yoneda slope.

There is one legal two-object workaround. Quotient (1.4) horizontally to
`P=A/(mu)` and retain the vertical determinant line separately. For a
perfect realization, determinant multiplicativity gives

\[
 \det M\simeq\det J_r\otimes\det P.                          \tag{7.3}
\]

The quotient `P` has horizontal support, while `det J_r` can retain its
adelic lattice metric. This construction avoids the support contradiction
because it does **not** claim that one module has both properties.

It is not by itself the missing proof. The split and primitive extensions
have the same determinant line and the same zeroth Fitting ideal, so (7.3)
forgets the Yoneda class. An external metrized line can record local
valuation, but determinant multiplicativity supplies no morphism forcing
that valuation to enlarge the support of `P`. A new regulator, filtered
comparison morphism, or nontrivial specialization theorem must transmit the
arithmetic line estimate to the horizontal coherent module.

This height-one argument is deliberately an ordinary-base statement. In the
free PD special fibre, `mu_PD` is nilpotent modulo `p`, so `(p,mu_PD)` is not
transverse and Theorem 7.1 does not apply. The surviving obstruction there
is Theorem 3.2: the required annihilation exponent grows with `p`.

## 8. Correct division of labor

Notes 506 and 509 therefore cannot be joined by declaring the primitive
middle modules themselves to be the residual adic system. The two objects
have different necessary supports:

1. the primitive filtered extension `M_(Q,p)` must retain `V(p)` in order to
   carry the finite Hasse--Bockstein factor and its adelic slope;
2. the coherent residual module used for the formal-arc argument must have
   support contained in `V(I_exp)` and no extra vertical component.

Extracting the rank-one primitive direction does not change this conclusion.
It replaces `M(p,r)` by the canonical cyclic line `A/(p mu)` and removes the
rank-growth obstruction of Proposition 2.1. On an ordinary base Theorem 3.1
still applies to that line; on the free PD base its least residual exponent
is `p+1`, so Theorem 3.2 still excludes a uniform cross-prime system. Its
horizontal quotient is legally `A/(mu)`, but taking that quotient discards
the primitive `p`-extension. Tensoring rank-one lines at two distinct primes
also collapses to `A/(mu)` as in (5.4), with the same loss of the separate
vertical determinant factors.

The smallest consistent target is bifurcated.

### Target 8.1 (adelic extension plus horizontal effectivity)

Construct:

1. one global filtered extension whose `p`-adic realizations are the
   primitive classes of Notes 508--509 and whose determinant filtration has
   the required adelic metric; and
2. separately, one finite adic coherent **horizontal quotient or support
   module** `H_N` satisfying the Note 506 conditions

\[
 H_{N+1}\otimes A_N\simeq H_N,qquad
 I_{\exp}^aH_N=0                                             \tag{7.1}
\]

for one uniform `a`, with unbounded fixed Fitting truncation lengths.

There must also be a comparison morphism showing that the arithmetic gain
of the filtered extensions forces the positive-dimensional support of `H`.
Simply taking `H=P=A/(mu)` is not enough on the actual circuit: it forgets
the primitive finite factor and imposes only one scalar residual rather than
the full ideal `I_exp`. Conversely, taking `H=M_(Q,p)` is ruled out by
Theorem 3.1.

At fixed `p`, transition maps are therefore possible exactly when ranks,
theta lattices, framed quotients, and Ext classes descend compatibly from a
single filtered object. Across different primes they must be realizations of
one global class, not transition maps. Uniform residual annihilation and a
primitive `A/(p mu)` middle module are mutually incompatible.
