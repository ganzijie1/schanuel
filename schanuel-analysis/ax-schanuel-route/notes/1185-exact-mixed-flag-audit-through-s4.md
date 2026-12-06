# Exact mixed cokernel flags through page four

The exact rational audit
`tools/check-d2-cokernel-flag-connection.py` now passes for `s=1,2,3,4`.
The prescribed left/right flags have sizes

`2, 6, 12, 20 = s(s+1)`,

their local block pairing has full rank and determinant
`-1,-1,+1,+1`, and the directly computed mixed quotient dimensions are

`4, 36, 144, 400 = s^2(s+1)^2`.

The entry formula used by the checker is exact over `Q`:

`v! S(v+e,v)/(v+e)!`

for the Hermite excess, combined with the negative-binomial coefficient.
Thus this is stronger than a modular rank check.

It still does not prove that the formal flags induce an isomorphism onto the
actual mixed quotient for arbitrary `s`: that requires the coupled shifted-
Popov/Ferrers lift and exclusion of positive-excess backflow. Nevertheless,
the exact flag pairing and the dimension identity are now stable through the
fourth page, supporting the route in which finite-wall saturation is proved
by a filtered flag rather than by a single determinant.
