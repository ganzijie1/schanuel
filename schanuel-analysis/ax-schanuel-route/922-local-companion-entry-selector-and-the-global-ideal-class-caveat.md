# The companion entry is a local quotient selector, but not automatically a global one

## Status

THEOREM for the local ordinary-place selector; BARRIER for the naive global
scalarization; TARGET for an ideal-valued global section.

## 1. Companion recurrence

For

    C = [ 0  1 ; -delta  tau ],

define \(u_0=0,u_1=1\) and

    u_(n+1) = tau u_n - delta u_(n-1).

Then

    C^T =
      [ -delta u_(T-1)   u_T
        -delta u_T       u_(T+1) ].                       (1.1)

This is checked exactly by the recurrence checker
tools/check_companion_entry_selector.py.

## 2. Local finite and archimedean behavior

Let \(\alpha,\beta\) be the two roots of

    X^2 - tau X + delta,

with ordinary slopes \(v_p(\alpha)=1/3\) and \(v_p(\beta)=2/3\).
Then

    u_T = (alpha^T-beta^T)/(alpha-beta).                  (2.1)

At the selected p-adic place, \(v_p(\beta/\alpha)>0\), so
\(1-(\beta/\alpha)^T\) is a unit. Hence

    v_p(u_T)=T/3+O(1),                                    (2.2)

and the local element \(\det(C)^T/u_T\) has valuation \(2T/3+O(1)\), the
desired second Smith layer.

At every complex embedding, purity gives
\(|alpha|=|beta|=q^{1/2}\). The closure of the sequence
\((beta/alpha)^T\) on the unit circle has infinitely many indices avoiding
the point 1 simultaneously at all embeddings, unless the roots coincide;
in the repeated-root case \(u_T=T alpha^{T-1}\) is even larger. Along such a
subsequence,

    |u_T| = q^(T/2) exp(O(1))                             (2.3)

at all embeddings. Thus the local selector has exactly the intrinsic
quotient-metric scale.

## 3. The global ideal-class caveat

Globally, however, \(Q_T=\det(C)^T\,\operatorname{Fitt}_1(C^T)^{-1}\) is an
ideal-valued quotient. The element \(\det(C)^T/u_T\) need not belong to
\(Q_T\) at every finite prime: \(u_T\) may fail to generate the global ideal
of all four entries even when it generates it at the selected prime.

Replacing \(Q_T\) by a scalar generator requires Bezout coefficients for all
entries and can introduce height at other finite places. The product formula
does not permit this cost to be ignored. This is exactly why the intrinsic
metric and the ideal-valued packet of Notes 848 and 921 are necessary.

The correct global target is therefore one of:

1. construct an element of the ideal-valued product
   \(Q_T\otimes I_L^{\mathrm{sat}}\) with the local selector behavior and
   \(o(T)\) global archimedean cost; or
2. prove an ideal-valued Arakelov section inequality directly, without
   choosing a scalar generator.

The local recurrence closes the slope/phase part of this target, but it does
not by itself solve the global ideal-class/Bezout problem.
