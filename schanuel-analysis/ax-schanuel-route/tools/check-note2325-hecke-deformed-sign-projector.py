#!/usr/bin/env python3
"""Check the Hecke deformation and determinant of the target operator."""

import sympy as sp

q = sp.symbols("q")
identity = sp.eye(2)

# Reduced Burau model of H_q(S_3), with eigenvalues 1 and -q.
generator_s = sp.Matrix([[-q, 1], [0, 1]])
generator_t = sp.Matrix([[1, 0], [q, -q]])

assert sp.simplify((generator_s-identity)*(generator_s+q*identity)) == sp.zeros(2)
assert sp.simplify((generator_t-identity)*(generator_t+q*identity)) == sp.zeros(2)
assert sp.simplify(generator_s*generator_t*generator_s
                   -generator_t*generator_s*generator_t) == sp.zeros(2)

standard_target = identity-generator_s+2*generator_t
assert sp.factor(standard_target.det()) == -2*q*(q+2)

# Target eigenvalues/determinants on the three irreducibles.
trivial_target = sp.Integer(2)
sign_target = 1-q
assert trivial_target.subs(q, 1) == 2
assert sign_target.subs(q, 1) == 0
assert standard_target.det().subs(q, 1) == -6


def multiplicities(degree):
    reflection_character = 1 if degree % 2 == 0 else 0
    cycle_character = (1, -1, 0)[degree % 3]
    trivial = (degree+1+3*reflection_character+2*cycle_character)//6
    sign = (degree+1-3*reflection_character+2*cycle_character)//6
    standard = (degree+1-cycle_character)//3
    assert trivial+sign+2*standard == degree+1
    return trivial, sign, standard


for degree in range(50):
    trivial, sign, standard = multiplicities(degree)
    determinant = (trivial_target**trivial*sign_target**sign
                   *(-2*q*(q+2))**standard)
    quotient = sp.cancel(determinant/(1-q)**sign)
    assert quotient.subs(q, 1) != 0
    assert determinant.subs(q, 1) == (0 if sign else quotient.subs(q, 1))

print("note2325 Hecke-deformed target determinant and sign multiplicity verified")
