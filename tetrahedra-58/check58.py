#!/usr/bin/env python3
"""Exact checker for a kissing configuration of regular tetrahedra. Fractions only, no floating point.

T has vertices (1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1), squared edge 8. Input: one neighbour per line, 12 numbers
(4 vertices), each an integer or p/q. A token with a decimal point or exponent is refused.

Accepts only if, exactly:
  1. every neighbour has all six squared edges equal to 8 (so it is a regular tetrahedron congruent to T);
  2. every neighbour meets T: no candidate direction separates it strictly from T (for two convex polytopes the
     face normals and edge-edge cross products contain a strictly separating direction whenever they are
     disjoint). The number of neighbours that have a vertex equal to a vertex of T is printed as well: for
     those the common point needs no theorem;
  3. every neighbour's interior is disjoint from T's, and every two neighbours have disjoint interiors: some
     candidate direction n has n.a <= n.b for all vertices a of one and b of the other.
The number of neighbours must be given and is enforced.
Usage: python3 check58.py cert58.txt 58      exit 0 = accepted, 1 = rejected."""
import sys
from fractions import Fraction
from itertools import combinations

TV = [tuple(Fraction(x) for x in p) for p in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]

def minus(p, q): return (p[0] - q[0], p[1] - q[1], p[2] - q[2])
def inner(p, q): return p[0] * q[0] + p[1] * q[1] + p[2] * q[2]
def outer(p, q): return (p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0])

def load(path):
    tets = []
    for no, line in enumerate(open(path), 1):
        line = line.strip()
        if not line or line[0] == '#': continue
        tok = line.split()
        if len(tok) != 12: sys.exit('line %d: need 12 numbers' % no)
        for t in tok:
            if not all(ch in '0123456789-/' for ch in t): sys.exit('line %d: %r is not an integer or p/q' % (no, t))
        try: x = [Fraction(t) for t in tok]
        except (ValueError, ZeroDivisionError): sys.exit('line %d: bad number' % no)
        tets.append([tuple(x[3 * i:3 * i + 3]) for i in range(4)])
    return tets

def directions(A, B):
    ds = []
    for X in (A, B):
        for i, j, k in combinations(range(4), 3):
            ds.append(outer(minus(X[j], X[i]), minus(X[k], X[i])))
    for i, j in combinations(range(4), 2):
        for k, l in combinations(range(4), 2):
            ds.append(outer(minus(A[j], A[i]), minus(B[l], B[k])))
    return [d for d in ds if d != (0, 0, 0)]

def relation(A, B):
    """'apart' (strictly separated), 'touch' (weakly separated only), 'overlap' (no separating direction)."""
    weak = False
    for d in directions(A, B):
        pa = [inner(d, a) for a in A]; pb = [inner(d, b) for b in B]
        if max(pa) < min(pb) or max(pb) < min(pa): return 'apart'
        if max(pa) <= min(pb) or max(pb) <= min(pa): weak = True
    return 'touch' if weak else 'overlap'

def main():
    if len(sys.argv) != 3 or not sys.argv[2].isascii() or not sys.argv[2].isdigit():
        sys.exit('usage: check58.py <file> <expected number of neighbours>')
    N = load(sys.argv[1]); n = len(N); bad = []
    if n != int(sys.argv[2]): bad.append('file has %d neighbours, expected %s' % (n, sys.argv[2]))
    for i, P in enumerate(N):
        if any(inner(minus(P[a], P[b]), minus(P[a], P[b])) != 8 for a, b in combinations(range(4), 2)):
            bad.append('neighbour %d: not congruent to T' % i)
    withT = [relation(TV, P) for P in N]
    for i, r in enumerate(withT):
        if r != 'touch': bad.append('neighbour %d: %s' % (i, 'does not meet T' if r == 'apart' else 'overlaps T'))
    shared = sum(any(v in TV for v in P) for P in N)
    cnt = {'apart': 0, 'touch': 0, 'overlap': 0}
    for i, j in combinations(range(n), 2):
        r = relation(N[i], N[j]); cnt[r] += 1
        if r == 'overlap': bad.append('neighbours %d and %d overlap' % (i, j))
    print('neighbours: %d' % n)
    print('touching T (meet it, interiors disjoint): %d of %d; with a vertex equal to a vertex of T: %d' % (withT.count('touch'), n, shared))
    print('pairs of neighbours: %d strictly apart, %d touching, %d overlapping' % (cnt['apart'], cnt['touch'], cnt['overlap']))
    for b in bad[:30]: print('  REJECT:', b)
    if len(bad) > 30: print('  ... and %d more' % (len(bad) - 30))
    print('RESULT:', 'ACCEPTED, %d neighbours' % n if not bad else 'REJECTED')
    sys.exit(0 if not bad else 1)
main()
