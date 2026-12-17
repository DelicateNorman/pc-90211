"""Recover collinear configurations from segment unions with rational arithmetic."""
from fractions import Fraction as F
from itertools import combinations, product

def recover(alpha,beta,active):
    inside = [x for x in active if alpha <= x <= beta]
    assert len(inside) <= 1
    left = max((x for x in active if x < alpha), default=None)
    right = min((x for x in active if x > beta), default=None)
    if inside:
        a, = inside
    elif left is None:
        a = alpha
    elif right is None:
        a = beta
    else:
        # Equating the two square radii cancels the quadratic terms.
        a = (beta*right-alpha*left)/(beta+right-alpha-left)
    squares = set()
    if left is None:
        assert alpha == a
    else:
        squares.add((a-left)*(a-alpha))
    if right is None:
        assert beta == a
    else:
        squares.add((right-a)*(beta-a))
    assert len(squares) == 1
    return a, squares.pop()

def run(centers,radii,active):
    # Forward calculation uses every directed segment, not nearest neighbors.
    intervals = []
    expected = []
    for a,r in zip(centers,radii):
        if set(active) - {a}:
            expected.append((a,r*r))
        for b in active:
            if b != a:
                intervals.append(sorted((a,a+r*r/(b-a))))
    union = []
    for lo,hi in sorted(intervals):
        if union and lo <= union[-1][1]:
            union[-1][1] = max(union[-1][1],hi)
        else:
            union.append([lo,hi])
    assert [recover(lo,hi,active) for lo,hi in union] == expected
    return len(expected)

points = tuple(map(F,[-12,-6,-2,0,3,9]))
n = components = 0
for size in range(1,len(points)+1):
    for active in combinations(points,size):
        for radii in product([F(1,4),F(7,8)], repeat=len(points)):
            components += run(points,radii,active)
            n += 1
print(n,"collinear configurations;",components,"visible components recovered")
# Opposite segments on different lists may overlap even though the
# two balls in each list are disjoint. Exact equality need not suffice.
for a,b,overlap in [(F(4,5),F(4,5),True),(F(3,5),F(4,5),False),
                    (F(1,2),F(4,5),False)]:
    assert a+F(3,20)<1 and b+F(3,20)<1
    assert (min(a*a,1)-max(0,1-b*b)>0) == overlap
print("strict overlap, point contact and gap distinguished")
