# Note 2077. Baker excludes the constant excess-Gauss branch for algebraic logarithms

## 1. Specialization to the algebraic-logarithm problem

Assume
\[
 \beta_i\in\overline{\mathbf Q}^{\,*},\qquad
 e^{a_i}=\beta_i,
\]
and let \(a_1,\ldots,a_n\) be rationally independent.  Suppose, contrary to
the algebraic-logarithm Schanuel statement, that
\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(a_1,\ldots,a_n)=n-1              \tag{1.1}
\]
after passing to a minimal-arity counterexample.  Let
\[
 B=\operatorname {Zcl}_{\overline{\mathbf Q}}(a)
 \subset\mathbf A^n.
\]
Then \(B\) is an irreducible hypersurface and the full minimal locus is
\[
 V=B\times\{\beta\}
 \subset\mathbf G_a^n\times\mathbf G_m^n.              \tag{1.2}
\]

On \(V\), \(d\log y_i=0\), so the residual forms of Note 2076 are
\[
 \omega_i|_{T_V}=-dx_i|_{T_B}.                        \tag{1.3}
\]
Consequently the intrinsic excess cofactor map
\[
 \kappa_V:B\dashrightarrow\mathbf P^{n-1}             \tag{1.4}
\]
is exactly the ordinary projective Gauss map of the additive hypersurface
\(B\), up to a fixed sign.

## 2. Constant Gauss map forces an algebraic affine hyperplane

### Proposition 2.1

Let \(B\subset\mathbf A^n_{\overline{\mathbf Q}}\) be an irreducible
hypersurface in characteristic zero.  If its Gauss map is constant on a
dense smooth open, then
\[
 B=\{x:\alpha_1x_1+\cdots+\alpha_nx_n=c\}             \tag{2.1}
\]
for some nonzero
\(\alpha\in\overline{\mathbf Q}^n\) and
\(c\in\overline{\mathbf Q}\).

### Proof

Let the constant tangent hyperplane be \(\ker\alpha\).  Every tangent
derivation on the smooth open kills the regular function
\[
 \ell(x)=\alpha\cdot x.
\]
Hence \(d(\ell|_B)=0\) in
\(\Omega^1_{\overline{\mathbf Q}(B)/\overline{\mathbf Q}}\).
Characteristic zero makes the constant field of the function field
\(\overline{\mathbf Q}\), so \(\ell|_B=c\) for an algebraic constant.
Thus \(B\) is contained in (2.1).  Both are irreducible of dimension
\(n-1\), so they are equal.  QED.

The same conclusion follows directly from the conormal formulation:
a constant excess covector
\(\sum_i\alpha_i(d\log y_i-dx_i)\) restricts on (1.2) to
\(-d(\alpha\cdot x)\), so \(\alpha\cdot x\) is constant on \(B\).

## 3. Baker rules out that hyperplane at the selected point

At \(a\in B\), equation (2.1) gives
\[
 \alpha_1a_1+\cdots+\alpha_na_n=c.                    \tag{3.1}
\]
Baker's theorem on linear forms in logarithms of algebraic numbers has two
relevant consequences.

1. Since the chosen logarithms \(a_i\) are linearly independent over
   \(\mathbf Q\), they are linearly independent over
   \(\overline{\mathbf Q}\).  Thus the left side of (3.1) cannot be zero
   for nonzero \(\alpha\).
2. A nonzero algebraic linear combination of logarithms of algebraic
   numbers is transcendental.  It therefore cannot equal the algebraic
   number \(c\).

Both possibilities are excluded.  Therefore
\[
 \boxed{\kappa_V\text{ is nonconstant}.}              \tag{3.2}
\]

This is stronger than merely saying that no rational direction stabilizes
\(B\): it excludes every fixed algebraic normal direction.

## 4. Low-dimensional consequences

Let
\[
 q=\dim\overline{\kappa_V(B)}.
\]
Equation (3.2) gives
\[
 \boxed{q\ge1.}                                       \tag{4.1}
\]
Hence the relative-nullity rank of Note 1489 satisfies
\[
 \dim\ker(d\kappa_V)\le n-2.                          \tag{4.2}
\]

For \(n=2\), source and target of \(\kappa_V\) are curves.  Nonconstancy
therefore implies that
\[
 \boxed{\kappa_V:B\dashrightarrow\mathbf P^1
 \text{ is dominant and generically finite}.}        \tag{4.3}
\]
Equivalently, the excess-normal second fundamental form is generically
nonzero.  Thus the constant-normal, flat-excess, and positive-nullity
branches are completely absent in the first open algebraic-logarithm
arity.

For \(n\ge3\), (4.1) does not yet prove generic finiteness.  Developable
hypersurfaces can have a moving positive-dimensional Gauss fibre with no
fixed direction.  The surviving exceptional-intersection task is to turn
that moving ruling into a fixed rational subgroup, or to use the dominant
Gauss branch's log-canonical positivity with a controlled boundary metric.

## 5. Relation to the second-excess target

Note 2076 proves that the unique excess covector avoids every rational
hyperplane at the selected point.  The present note proves, in the
algebraic-logarithm case, that this covector cannot even remain projectively
constant on \(B\).  A marked correspondence producing a second independent
excess covector would still end the argument immediately.  Failing that,
it must interact with the nonconstant Gauss map; a construction that merely
repeats the same constant normal model is now rigorously excluded.

