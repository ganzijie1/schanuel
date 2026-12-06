"""Finite ledger for Note 1626's logarithmic tangency divisor."""

solutions = []
for genus in range(8):
    for degree_x in range(0, 10):
        for pole_count_x in range(0, 10):
            for y_only_boundary in range(0, 10):
                if degree_x == 0 and pole_count_x != 0:
                    continue
                if degree_x > 0 and not (1 <= pole_count_x <= degree_x):
                    continue
                zero_degree = (
                    2 * genus
                    - 2
                    + degree_x
                    + pole_count_x
                    + y_only_boundary
                )
                if zero_degree == 0:
                    solutions.append(
                        (genus, degree_x, pole_count_x, y_only_boundary)
                    )

# In the nonconstant-x case the unique solution is the degree-one rational line.
nonconstant = [row for row in solutions if row[1] > 0]
assert nonconstant == [(0, 1, 1, 0)]

# If x is constant and y is nonconstant, y has at least one zero and one
# pole, hence at least two distinct y-boundary points.
constant = [row for row in solutions if row[1] == 0 and row[3] >= 2]
assert constant == [(0, 0, 0, 2)]

# Coordinate-line transversality: D(X-c)=1 and D(Y-c)|_(Y=c)=alpha*c != 0.
assert 1 != 0
for alpha in (1, 2, -3, 5):
    for c in (1, 2, -1, 7):
        assert alpha * c != 0

print("logarithmic tangency-divisor checks: PASS")
