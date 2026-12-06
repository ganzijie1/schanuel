# Fixed-number-field specialization cannot preserve the exponential point

The literal defect-preserving algebraic specialization proposed in Note
1166 is impossible for a nonzero linearly independent exponential tuple.

## 1. Algebraic points of the exponential graph

Let

\[
 (a,b)\in\mathbf G_a^m(\overline{\mathbf Q})
 \times\mathbf G_m^m(\overline{\mathbf Q})
\]

and suppose `b_i=e^(a_i)` for every `i`.  If `a_i` is a nonzero algebraic
number, the Lindemann--Weierstrass theorem says that `e^(a_i)` is
transcendental.  Since `b_i` is algebraic, this is impossible.  Therefore

\[
                         a_i=0,\qquad b_i=1
 \quad(1\le i\le m).                              \tag{1}
\]

Hence

\[
 \boxed{
  \Gamma_{\exp}\cap
  (\mathbf G_a^m\times\mathbf G_m^m)(\overline{\mathbf Q})
  =\{(0,1)^m\}.}                                  \tag{2}
\]

In particular no algebraic specialization can preserve both the exact
exponential incidence and the `Q`-linear independence of the additive
coordinates.

## 2. Consequence for the norm gate

Specializing a transcendence basis of `K(W)` to algebraic values makes all
coordinate functions algebraic whenever the specialization is a genuine
`overline Q`-point of `W`.  If it also preserved `Y=e^X`, equation (2)
would force the trivial tuple.  Thus the specialization theorem requested
in Note 1166 cannot exist in that literal form.

One may specialize only some parameters while leaving the exponential
coordinates transcendental, but the residue field is then still a
positive-transcendence-degree function field.  The fixed-number-field norm
of Notes 1152 and 1157 remains unavailable.

## 3. Remaining arithmetic possibilities

After (2), the viable global interfaces reduce to:

1. a lower bound at the specified transcendental embedding
   `K(W)->C`, incorporating coefficient heights and the special
   exponential structure; or
2. an adelic arithmetic leaf whose centre is algebraic but whose analytic
   continuation reaches the selected generic exponential point with
   controlled capacity and monodromy.

The first is a genuine transcendence-measure problem.  The second cannot be
obtained by simply translating the standard arithmetic exponential germ at
`(0,1)`, because translation by `(c,e^c)` introduces the same transcendental
coefficients that the adelic model was meant to avoid.

Therefore the completed local RGL cannot be fed into the earlier
fixed-field specialization template.  The global theorem must retain the
chosen transcendental embedding and prove a new height/capacity inequality
there.
