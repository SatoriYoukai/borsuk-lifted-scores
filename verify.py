"""A rational 32-point blocker for the 100 + 10 four-contact frames.

Run python -IBS -X utf8 verify.py. Tested with Python 3.10.11.
All input is below. Only exact integer and rational arithmetic is used.
sample() returns (contacts, barycentric weights, 14 pairs, score offsets).
Labels 0..3 are contacts, 4..8 the positive lifts, 9..13 the negative
lifts. Within each lift block the bases are the origin, p0, p1, p2, p3.

The weighted mean squared distance from the contacts to a centre c is
3249/10000 + |c|^2, certifying the unique minimum ball. In each frame,
label i strictly wins edge i at both endpoints for the supplied offsets.
For any replacement offsets, choose a label of largest offset increase
within that frame. It still wins its whole edge strictly, even with free
tie-breaking. This only rules out these affine scores. The diameter graph
itself is a matching and four isolated vertices, hence two-colourable.
"""
from fractions import Fraction as F
from itertools import combinations, product


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def mul(k, x):
    return tuple(k * a for a in x)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def sub(x, y):
    return add(x, mul(-1, y))


def sq(x):
    return dot(x, x)


def contacts(h):
    R, t = F(57, 100), F(1, 64)
    d = 1 + t*t + h*h
    lower = [mul(R/65, (s*56, -33, 0, 0)) for s in (1, -1)]
    upper = [mul(R/d, (s*2*t, 2-d, s*2*h, 0)) for s in (1, -1)]
    return lower + upper


def normals(p):
    return p + [add(q, (0, 0, 0, s*F(3, 5)))
                for s in (1, -1) for q in [(0, 0, 0, 0)] + p]


def sample():
    # Sections 2 and 3 of the paper with epsilon = 1/2. First use h = 0.
    A, e = mul(F(1, 9), (1, 8, 0, 4)), (0, 0, 1, 0)
    theta, lam = F(1, 4000), F(1, 2000)
    D = [(2, 1, 0, 0), (-2, 1, 0, 0), (0, 1, 0, 0), (0, 1, 0, 0)]
    dirs = D + [(0, 1, 0, 1)] + D + [(0, 1, 0, -1)] + D
    edges, w = [], []
    for n, direction in zip(normals(contacts(0)), dirs):
        a = dot(A, n)
        w.append(lam*(a - a*a/2))
        u = mul(a - 1, A)
        v = mul(1 - a, sub(mul(1/dot(A, direction), direction), A))
        P = (1 + theta)*(sq(u) + theta*sq(v))
        x = add(mul(lam, sub(u, mul(theta, v))), mul((1-lam*lam*P)/2, e))
        b = mul(lam*(1 + theta)/2, sub(u, v))
        # b is perpendicular to e. Stereographic projection gives a unit chord.
        chord = mul(1/(1 + sq(b)), add(mul(2, b), mul(1 - sq(b), e)))
        edges.append((x, sub(x, chord)))
    # Change only the contacts. The verification uses the new normals.
    p = contacts(F(1, 10**10))
    lo, hi = p[0][1], p[2][1]
    weights = [c/(2*(hi - lo)) for c in (hi, hi, -lo, -lo)]
    return p, weights, edges, w


def check(ok, what):
    if not ok:
        raise ValueError(what)


def verify(p, weights, edges, w):
    points = p + [z for edge in edges for z in edge]
    check(len(p) == len(weights) == 4 and len(edges) == len(w) == 14, "count")
    check(all(len(edge) == 2 for edge in edges), "edge length")
    check(all(len(z) == 4 for z in points), "dimension")
    check(all(type(c) in (int, F) for row in points + [weights, w] for c in row), "type")
    r = F(3249, 10000)
    check(all(sq(z) == r and z[3] == 0 for z in p), "contacts")
    check(max(map(sq, points[4:])) < r, "interior")
    check(min(weights) > 0 and sum(weights) == 1, "barycentric weights")
    check(all(dot(weights, column) == 0 for column in zip(*p)), "balance")
    x, y, z = [sub(q, p[0]) for q in p[1:]]
    det = sum(x[i]*(y[(i+1)%3]*z[(i+2)%3] - y[(i+2)%3]*z[(i+1)%3])
              for i in range(3))
    check(det != 0, "contact span")
    distances = {(i, j): sq(sub(points[i], points[j]))
                 for i, j in combinations(range(len(points)), 2)}
    check(len(distances) == 496 and min(distances.values()) > 0, "distinct")
    check(max(distances.values()) == 1, "diameter")
    unit = {ij for ij, d in distances.items() if d == 1}
    check(unit == {(i, i+1) for i in range(4, 32, 2)}, "unit matching")
    N = normals(p)
    check(len(set(N)) == 14, "normals")
    four, plus, minus = tuple(range(4)), range(4, 9), range(9, 14)
    new = [c + (a, b) for c in combinations(four, 3) for a, b in product(plus, minus)]
    old = [four + (i,) for i in range(4, 14)]
    check(len(new) == 100 and len(old) == 10 and len(set(new + old)) == 110, "frames")
    gaps = [dot(sub(N[i], N[j]), t) + w[i] - w[j]
            for frame in new + old for i in frame for j in frame if i != j
            for t in edges[i]]
    check(len(gaps) == 4400 and min(gaps) > F(3, 10**9), "strict winners")
    slack = min(1-d for d in distances.values() if d < 1)
    check(slack > F(1, 10**15), "nonedge slack")
    print("radius^2 =", r, "| 4 balanced contacts spanning H, 28 interior points")
    print("496 pairs | 14 disjoint unit edges | 100 + 10 frames | 4400 strict comparisons")
    print("score gaps > 3/10^9 | nonedge squared distances < 1 - 1/10^15")


if __name__ == "__main__":
    verify(*sample())
