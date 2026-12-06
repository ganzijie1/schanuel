# Ordinary line zero-counting has the wrong scale for the positive quotient degree

## Status

- **THEOREM (scale audit):** an ordinary degree-versus-vanishing theorem does
  not close the current quotient-line route with the available Padé bounds.
- **BARRIER:** forcing an exact residual zero by line degree requires
  (L\gtrsim T), while the arithmetic metric margin requires
  (T\gg L\log L).
- **TARGET:** obtain an exponential small-value/exceptional-intersection
  theorem that uses the Padé norm, rather than only the algebraic degree.

## 1. Two competing inequalities

Let (L) be the Padé/Hermite contact scale and (T) the companion depth.
The positive quotient-line degree after the finite/complex comparison is

  `delta_T = T/6 log q - O(L log L)`.

To make this positive, the current construction chooses

  `T >> L log L`.                                         (1.1)

An ordinary line-bundle zero theorem on the residual curve can force a
section to vanish identically only when its exact contact order dominates its
degree. The available contact order is (O(L)), whereas the quotient line
has degree (O(T)). Thus that theorem would require

  `L >> T`,                                               (1.2)

which is incompatible with (1.1).

## 2. Why exponential smallness is different

The Padé packet is not merely a section with (L) exact zeros. Its selected
complex norm is

  `exp(-(2-theta)L log L + O(L))`.

A valid Ax--Schanuel/Arakelov exceptional-intersection theorem could compare
this exponential smallness against the positive quotient-line degree without
requiring exact order (L>T). Such a theorem would have to retain:

1. the filtered quotient metric rather than a scalar generator;
2. the algebraic cross-Fitting support (I_L); and
3. the residual-arc conclusion from unbounded small sections.

No ordinary Hilbert--Samuel or divisor-degree estimate supplies all three.

## 3. Consequence

The current arithmetic matrix construction is compatible with the desired
margin, but the final exit cannot be a routine zero count. The next genuine
target is an exponential small-value theorem for a metrized filtered line,
strong enough to produce an exceptional intersection or residual arc while
allowing (T\gg L\log L).

