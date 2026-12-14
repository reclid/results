# 58 regular tetrahedra touching one regular tetrahedron

Lagarias and Zong (Notices AMS 59 (2012), 1540-1549, Conjecture 2) conjectured that at most 56 congruent
regular tetrahedra can touch a regular tetrahedron without overlapping. This repository holds an explicit
configuration with 58, in exact rational coordinates, and a checker.

- `cert58.txt`: 58 tetrahedra, one per line, 12 rational coordinates (4 vertices). The central tetrahedron is
  (1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1).
- `check58.py`: about 80 lines of Python, standard library only, fractions only (no floating point).
- `note.txt`: the statement, how the configuration is built, and what is not claimed.

## Check it

```
python3 check58.py cert58.txt 58
```

Expected output (a few seconds):

```
neighbours: 58
touching T (meet it, interiors disjoint): 58 of 58; with a vertex equal to a vertex of T: 58
pairs of neighbours: 999 strictly apart, 654 touching, 0 overlapping
RESULT: ACCEPTED, 58 neighbours
```

Exit code 0 means accepted. Nothing is claimed about 59 or about the true maximum.

SHA-256:
```
f7ab766c7e9b881ffaf453c09d8450589c9bf4a2617364e927b4d52f2d241092  cert58.txt
c09b8ca8d2c7b1775c1455980c8e8cbd01a0c288fff4d41da9319f4fd7f1cb3e  check58.py
```
